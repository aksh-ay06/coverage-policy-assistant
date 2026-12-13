"""Answering step: retrieved chunks -> Claude (structured output) -> citation validation -> logged result.

Flow:
  1. Format the top-k chunks as <chunk> blocks and ask the model for an `Answer` (Pydantic schema).
  2. If the model refuses (stop_reason == "refusal"), return a refusal; nothing to validate.
  3. Validate every citation: the quote must appear verbatim in a retrieved chunk.
  4. If validation fails, retry once, telling the model which citations failed.
  5. If it still fails, downgrade to supported=False. An unverifiable answer is never shown as supported.
  6. Append one JSON line per request to logs/requests.jsonl.
"""

from __future__ import annotations

import json
import os
import re
import time
import uuid
from dataclasses import asdict, dataclass, field
from datetime import datetime, timezone
from pathlib import Path

from .retrieval import Hit
from .schemas import Answer

ROOT = Path(__file__).resolve().parents[2]
PROMPT_VERSION = "answer-v2"  # v2 adds the passing-mention rule (q037, hearing aids); v1 kept for comparison
SYSTEM_PROMPT = (ROOT / "prompts" / f"{PROMPT_VERSION.replace('-', '_')}.md").read_text(encoding="utf-8")
DEFAULT_MODEL = "claude-opus-5-5"
DEFAULT_EFFORT = "medium"
LOG_PATH = ROOT / "logs" / "requests.jsonl"

# USD per 1M tokens (input, output). Update when prices or models change.
PRICES = {
    "claude-opus-5-5": (4.00, 20.00),
    "claude-sonnet-5-5": (2.00, 10.00),
    "claude-haiku-5-5": (0.10, 0.50),
}

UNVERIFIABLE = (
    "I couldn't produce an answer whose citations match the policy text, so I'm not giving one. "
    "Please check the retrieved NCDs directly."
)


def _norm(s: str) -> str:
    return re.sub(r"\s+", " ", s).strip().lower()


def validate_citations(answer: Answer, hits: list[Hit]) -> list[str]:
    """Return a list of problems. Empty means every citation quotes text that exists in a retrieved chunk."""
    by_id = {h.chunk.chunk_id: _norm(h.chunk.text) for h in hits}
    problems: list[str] = []
    if answer.supported and not answer.citations:
        problems.append("supported answer has no citations")
    for c in answer.citations:
        if c.chunk_id not in by_id:
            problems.append(f"cites chunk not in retrieved context: {c.chunk_id}")
        elif _norm(c.quote) not in by_id[c.chunk_id]:
            problems.append(f"quote not found verbatim in {c.chunk_id}")
    return problems


def format_context(hits: list[Hit]) -> str:
    blocks = []
    for h in hits:
        c = h.chunk
        blocks.append(
            f'<chunk id="{c.chunk_id}" ncd="{c.ncd_id}" title="{c.title}" section="{c.section}" '
            f'effective="{c.effective_date or "unknown"}">\n{c.text}\n</chunk>'
        )
    return "\n\n".join(blocks)


@dataclass
class AnswerResult:
    answer: Answer
    request_id: str
    model: str
    served_by: str | None
    prompt_version: str
    chunk_ids: list[str]
    attempts: int
    problems: list[str]  # citation problems on the final attempt (empty when it passed)
    refused: bool  # the model declined (stop_reason == "refusal"), distinct from supported=False
    downgraded: bool  # we forced supported=False because citations never validated
    latency_ms: int
    input_tokens: int = 0
    output_tokens: int = 0
    cost_usd: float = 0.0
    api_request_ids: list[str] = field(default_factory=list)
    cost_source: str = "usage"  # "gateway": the LLM gateway's billed cost (a cache hit costs $0)
    gateway_cache: list[str] = field(default_factory=list)  # per attempt: exact | semantic | miss | off ...


def parse_with_headers(messages_api, **kwargs):
    """`messages_api.parse(**kwargs)` plus the response headers ({} when the client can't give them).

    Through the LLM gateway, `x-gateway-cost-usd` is what the call actually cost: a cached answer
    is free, though its `usage` still shows the original call's tokens."""
    raw_api = getattr(messages_api, "with_raw_response", None)
    if raw_api is None:
        return messages_api.parse(**kwargs), {}
    raw = raw_api.parse(**kwargs)
    return raw.parse(), raw.headers


def gateway_cost(headers) -> float | None:
    try:
        return float(headers.get("x-gateway-cost-usd"))
    except (TypeError, ValueError):
        return None


def _make_client():
    import anthropic

    return anthropic.Anthropic()


def answer_question(
    question: str,
    hits: list[Hit],
    client=None,
    model: str | None = None,
    effort: str | None = None,
    log_path: Path | None = LOG_PATH,
    max_attempts: int = 2,
) -> AnswerResult:
    client = client or _make_client()
    model = model or os.environ.get("ANSWER_MODEL") or DEFAULT_MODEL
    effort = effort or os.environ.get("ANSWER_EFFORT") or DEFAULT_EFFORT
    request_id = uuid.uuid4().hex[:12]
    t0 = time.perf_counter()

    messages = [{"role": "user", "content": f"{format_context(hits)}\n\nQuestion: {question}"}]
    tokens_in = tokens_out = 0
    api_ids: list[str] = []
    gw_costs: list[float | None] = []
    gw_cache: list[str] = []
    served_by: str | None = None
    answer: Answer | None = None
    problems: list[str] = []
    refused = False
    attempts = 0

    for attempts in range(1, max_attempts + 1):
        resp, headers = parse_with_headers(
            client.beta.messages,
            model=model,
            max_tokens=16000,
            system=SYSTEM_PROMPT,
            messages=messages,
            output_format=Answer,
            output_config={"effort": effort},
            # Server-side refusal fallback: if the model declines, the API retries on a fallback model.
            betas=["server-side-fallback-2026-07-01"],
            fallbacks="default",
        )
        tokens_in += resp.usage.input_tokens
        tokens_out += resp.usage.output_tokens
        api_ids.append(getattr(resp, "_request_id", None) or "")
        gw_costs.append(gateway_cost(headers))
        if headers.get("x-gateway-cache"):
            gw_cache.append(headers["x-gateway-cache"])
        served_by = getattr(resp, "model", None)

        if resp.stop_reason == "refusal":
            refused = True
            answer = Answer(supported=False, answer="The model declined to answer this question.")
            problems = []
            break
        if resp.stop_reason == "max_tokens" or resp.parsed_output is None:
            problems = [f"no parsed output (stop_reason={resp.stop_reason})"]
            answer = None
        else:
            answer = resp.parsed_output
            problems = validate_citations(answer, hits)
            if not problems:
                break
        if attempts < max_attempts:
            # Show the model its own output and what failed, then ask again.
            prior = answer.model_dump_json() if answer else "(no valid output)"
            messages = messages + [
                {"role": "assistant", "content": prior},
                {
                    "role": "user",
                    "content": "Citation check failed:\n- "
                    + "\n- ".join(problems)
                    + "\nAnswer again. Copy every quote character for character from the cited chunk, "
                    "or set supported to false if the excerpts don't support an answer.",
                },
            ]

    downgraded = False
    if answer is None or (problems and not refused):
        downgraded = True
        answer = Answer(supported=False, answer=UNVERIFIABLE)

    price_in, price_out = PRICES.get(model, (0.0, 0.0))
    cost = round((tokens_in * price_in + tokens_out * price_out) / 1_000_000, 6)
    cost_source = "usage"
    if gw_costs and all(c is not None for c in gw_costs):
        cost, cost_source = round(sum(gw_costs), 6), "gateway"
    result = AnswerResult(
        answer=answer,
        request_id=request_id,
        model=model,
        served_by=served_by,
        prompt_version=PROMPT_VERSION,
        chunk_ids=[h.chunk.chunk_id for h in hits],
        attempts=attempts,
        problems=problems,
        refused=refused,
        downgraded=downgraded,
        latency_ms=int((time.perf_counter() - t0) * 1000),
        input_tokens=tokens_in,
        output_tokens=tokens_out,
        cost_usd=cost,
        api_request_ids=api_ids,
        cost_source=cost_source,
        gateway_cache=gw_cache,
    )
    if log_path is not None:
        log_request(result, question, effort, log_path)
    return result


def log_request(result: AnswerResult, question: str, effort: str, path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    record = {
        "ts": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "question": question,
        "effort": effort,
        **{k: v for k, v in asdict(result).items() if k != "answer"},
        "supported": result.answer.supported,
        "n_citations": len(result.answer.citations),
        "answer": result.answer.answer,
    }
    with path.open("a", encoding="utf-8") as f:
        f.write(json.dumps(record, ensure_ascii=False) + "\n")
