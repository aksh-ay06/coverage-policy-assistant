"""Answer step control flow, tested with a scripted fake client (no API calls, no credentials)."""

import json
from types import SimpleNamespace

from coverage_assistant.answer import UNVERIFIABLE, answer_question, format_context
from coverage_assistant.retrieval import Hit
from coverage_assistant.schemas import Answer, Chunk, Citation

CHUNK = Chunk(
    chunk_id="NCD-30.3.3#indications_limitations-0",
    ncd_id="30.3.3",
    document_id=373,
    document_version=1,
    title="Acupuncture for Chronic Lower Back Pain (cLBP)",
    section="indications_limitations",
    effective_date="01/21/2020",
    text="Up to 12 visits in 90 days are covered for Medicare beneficiaries.",
)
HITS = [Hit(CHUNK, 1.0)]
GOOD = Answer(
    supported=True,
    answer="Up to 12 visits in 90 days.",
    citations=[Citation(chunk_id=CHUNK.chunk_id, quote="Up to 12 visits in 90 days are covered")],
)
BAD = Answer(
    supported=True,
    answer="Unlimited visits.",
    citations=[Citation(chunk_id=CHUNK.chunk_id, quote="unlimited visits are covered")],
)


class FakeClient:
    """Mimics client.beta.messages.parse; returns scripted responses in order and records each call."""

    def __init__(self, *responses):
        self.responses = list(responses)
        self.calls = []
        self.beta = SimpleNamespace(messages=SimpleNamespace(parse=self._parse))

    def _parse(self, **kwargs):
        self.calls.append(kwargs)
        parsed, stop = self.responses.pop(0)
        return SimpleNamespace(
            parsed_output=parsed,
            stop_reason=stop,
            usage=SimpleNamespace(input_tokens=1000, output_tokens=200),
            model=kwargs["model"],
            _request_id="req_test",
        )


def test_valid_answer_passes_first_try(tmp_path):
    client = FakeClient((GOOD, "end_turn"))
    r = answer_question("acupuncture visits?", HITS, client=client, model="claude-opus-5-5", log_path=tmp_path / "log.jsonl")
    assert r.answer.supported and r.attempts == 1 and r.problems == [] and not r.downgraded
    assert r.cost_usd == round((1000 * 4 + 200 * 20) / 1e6, 6)
    call = client.calls[0]
    assert call["output_format"] is Answer
    assert call["fallbacks"] == "default" and "server-side-fallback-2026-07-01" in call["betas"]
    assert "thinking" not in call  # thinking can't be disabled on Opus 5.5; effort is the control


def test_bad_quote_triggers_one_retry_with_feedback(tmp_path):
    client = FakeClient((BAD, "end_turn"), (GOOD, "end_turn"))
    r = answer_question("q", HITS, client=client, log_path=None)
    assert r.attempts == 2 and r.answer.supported and not r.downgraded
    retry_msgs = client.calls[1]["messages"]
    assert retry_msgs[-2]["role"] == "assistant"
    assert "quote not found verbatim" in retry_msgs[-1]["content"]


def test_still_bad_after_retry_is_downgraded_not_shown(tmp_path):
    client = FakeClient((BAD, "end_turn"), (BAD, "end_turn"))
    r = answer_question("q", HITS, client=client, log_path=None)
    assert r.downgraded and not r.answer.supported and r.answer.answer == UNVERIFIABLE
    assert r.problems  # what failed is kept for the log


def test_model_refusal_is_reported_without_retry():
    client = FakeClient((None, "refusal"))
    r = answer_question("q", HITS, client=client, log_path=None)
    assert r.refused and not r.answer.supported and r.attempts == 1 and len(client.calls) == 1


def test_unsupported_answer_needs_no_citations():
    client = FakeClient((Answer(supported=False, answer="NCDs don't address premiums."), "end_turn"))
    r = answer_question("premium?", HITS, client=client, log_path=None)
    assert not r.answer.supported and not r.downgraded and r.attempts == 1


def test_truncated_output_is_retried_then_downgraded():
    client = FakeClient((None, "max_tokens"), (None, "max_tokens"))
    r = answer_question("q", HITS, client=client, log_path=None)
    assert r.downgraded and r.attempts == 2


def test_log_line_has_observability_fields(tmp_path):
    log = tmp_path / "log.jsonl"
    answer_question("q", HITS, client=FakeClient((GOOD, "end_turn")), model="claude-opus-5-5", log_path=log)
    rec = json.loads(log.read_text(encoding="utf-8").splitlines()[0])
    for key in ("request_id", "model", "prompt_version", "chunk_ids", "latency_ms", "input_tokens", "output_tokens", "cost_usd", "supported"):
        assert key in rec
    assert rec["chunk_ids"] == [CHUNK.chunk_id]


def test_context_carries_ids_and_metadata():
    ctx = format_context(HITS)
    assert f'id="{CHUNK.chunk_id}"' in ctx and 'ncd="30.3.3"' in ctx and CHUNK.text in ctx
