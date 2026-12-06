"""Faithfulness judge control flow and the agreement metrics, with a scripted fake client (no API calls)."""

import sys
from pathlib import Path

from coverage_assistant.judge import ClaimVerdict, Judgment, is_faithful, judge_answer
from test_answer import GOOD, HITS, FakeClient

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "evals"))
from run_judge_eval import agreement  # noqa: E402


def claim(v):
    return ClaimVerdict(claim="x", verdict=v, reason="r")


def test_faithful_only_when_every_claim_is_supported():
    assert is_faithful(Judgment(claims=[claim("supported"), claim("supported")]))
    assert not is_faithful(Judgment(claims=[claim("supported"), claim("unsupported")]))
    assert not is_faithful(Judgment(claims=[claim("contradicted")]))
    assert not is_faithful(Judgment(claims=[]))  # no claims extracted is not a pass


def test_judge_sends_excerpts_and_answer_and_computes_verdict():
    client = FakeClient((Judgment(claims=[claim("supported"), claim("contradicted")]), "end_turn"))
    r = judge_answer("acupuncture visits?", GOOD, HITS, client=client, model="claude-sonnet-5-5")
    sent = client.calls[0]["messages"][0]["content"]
    assert HITS[0].chunk.chunk_id in sent and GOOD.answer in sent
    assert r.faithful is False and r.error is None
    assert r.cost_usd == round((1000 * 2.0 + 200 * 10.0) / 1e6, 6)


def test_judge_refusal_gives_no_verdict():
    r = judge_answer("q", GOOD, HITS, client=FakeClient((None, "refusal")), model="claude-sonnet-5-5")
    assert r.faithful is None and r.error == "judge refused"


def test_agreement_counts_unfaithful_as_the_positive_class():
    # (hand, judge): one caught, one missed, one false alarm, one agreed faithful
    m = agreement([(False, False), (False, True), (True, False), (True, True)])
    assert m["unfaithful_recall"] == 0.5 and m["unfaithful_precision"] == 0.5
    assert m["missed_unfaithful"] == 1 and m["false_alarms"] == 1 and m["agreement"] == 0.5
