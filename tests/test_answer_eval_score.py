"""Answer eval scoring, including the faithfulness judge's fields (no API calls)."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "evals"))
from run_answer_eval import score  # noqa: E402


def row(qid, category, supported, **extra):
    return {"id": qid, "category": category, "supported": supported, "gold": ["1.1"], "cited_ncds": ["1.1"] if supported else [],
            "problems": [], "attempts": 1, "downgraded": False, "refused": False, "latency_ms": 100, "cost_usd": 0.03, **extra}


def test_faithfulness_is_scored_over_judged_supported_answers():
    rows = [
        row("q1", "answerable", True, judge_faithful=True, judge_error=None, judge_cost_usd=0.02),
        row("q2", "conditions", True, judge_faithful=False, judge_error=None, judge_cost_usd=0.02),
        row("q3", "answerable", True, judge_faithful=None, judge_error="judge refused", judge_cost_usd=0.01),
        row("q4", "unanswerable", False),  # refusals aren't judged
    ]
    s = score(rows)
    assert s["faithful_supported"] == 0.5  # q1 of q1, q2 (q3 has no verdict)
    assert s["judge_flagged"] == ["q2"] and s["judge_errors"] == ["q3"]
    assert s["judge_cost_usd"] == 0.05


def test_no_judge_fields_when_the_judge_was_skipped():
    s = score([row("q1", "answerable", True)])
    assert "faithful_supported" not in s
