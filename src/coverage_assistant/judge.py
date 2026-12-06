"""Faithfulness judge: does an answer say only what its policy excerpts say?

The citation check (answer.validate_citations) proves each quote exists. It can't tell whether the
answer *means* what the quotes say: a wrong visit count, a dropped "only if", or a condition that
isn't in the text all pass it. This module asks a second model to split the answer into claims and
grade each claim against the excerpts the answering model was given.

The verdict per answer is computed here, not taken from the judge: an answer is faithful only if
every claim is `supported`. The judge itself is checked against hand labels
(evals/run_judge_eval.py) before its numbers are trusted.
"""

from __future__ import annotations

import time
from dataclasses import dataclass, field
from pathlib import Path
from typing import Literal

from pydantic import BaseModel, Field

from .answer import PRICES, format_context
from .retrieval import Hit
from .schemas import Answer

ROOT = Path(__file__).resolve().parents[2]
JUDGE_PROMPT_VERSION = "judge-v1"
JUDGE_PROMPT = (ROOT / "prompts" / f"{JUDGE_PROMPT_VERSION.replace('-', '_')}.md").read_text(encoding="utf-8")
# A different model from the answering one (Opus 5.5), so the judge isn't grading its own output.
DEFAULT_JUDGE_MODEL = "claude-sonnet-5-5"
DEFAULT_JUDGE_EFFORT = "medium"

Verdict = Literal["supported", "unsupported", "contradicted"]


class ClaimVerdict(BaseModel):
    claim: str = Field(description="One factual claim from the answer or its conditions.")
    verdict: Verdict
    chunk_id: str | None = Field(default=None, description="Chunk that supports or contradicts the claim, if any.")
    quote: str | None = Field(default=None, description="Short quote from that chunk.")
    reason: str = Field(description="One sentence.")


class Judgment(BaseModel):
    claims: list[ClaimVerdict]


@dataclass
class JudgeResult:
    judgment: Judgment | None  # None when the judge refused or returned nothing parseable
    faithful: bool | None  # None when there is no judgment
    error: str | None
    model: str
    served_by: str | None
    prompt_version: str
    latency_ms: int
    input_tokens: int = 0
    output_tokens: int = 0
    cost_usd: float = 0.0
    request_ids: list[str] = field(default_factory=list)


def is_faithful(j: Judgment) -> bool:
    """Faithful only if there is at least one claim and every claim is supported."""
    return bool(j.claims) and all(c.verdict == "supported" for c in j.claims)


def format_answer(a: Answer) -> str:
    conditions = "\n".join(f"- {c}" for c in a.conditions) or "(none)"
    return f"<answer>\n{a.answer}\n</answer>\n<conditions>\n{conditions}\n</conditions>"


def _make_client():
    import anthropic

    return anthropic.Anthropic()


def judge_answer(question: str, answer: Answer, hits: list[Hit], client=None, model: str | None = None,
                 effort: str | None = None) -> JudgeResult:
    client = client or _make_client()
    model = model or DEFAULT_JUDGE_MODEL
    effort = effort or DEFAULT_JUDGE_EFFORT
    t0 = time.perf_counter()
    content = f"Question: {question}\n\n<excerpts>\n{format_context(hits)}\n</excerpts>\n\n{format_answer(answer)}"
    resp = client.beta.messages.parse(
        model=model,
        max_tokens=16000,
        system=JUDGE_PROMPT,
        messages=[{"role": "user", "content": content}],
        output_format=Judgment,
        output_config={"effort": effort},
    )
    tin, tout = resp.usage.input_tokens, resp.usage.output_tokens
    error = None
    judgment = None
    if resp.stop_reason == "refusal":
        error = "judge refused"
    elif resp.stop_reason == "max_tokens" or resp.parsed_output is None:
        error = f"no parsed output (stop_reason={resp.stop_reason})"
    else:
        judgment = resp.parsed_output
    price_in, price_out = PRICES.get(model, (0.0, 0.0))
    return JudgeResult(
        judgment=judgment,
        faithful=is_faithful(judgment) if judgment else None,
        error=error,
        model=model,
        served_by=getattr(resp, "model", None),
        prompt_version=JUDGE_PROMPT_VERSION,
        latency_ms=int((time.perf_counter() - t0) * 1000),
        input_tokens=tin,
        output_tokens=tout,
        cost_usd=round((tin * price_in + tout * price_out) / 1_000_000, 6),
        request_ids=[getattr(resp, "_request_id", None) or ""],
    )
