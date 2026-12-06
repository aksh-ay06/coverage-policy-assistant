"""Check the faithfulness judge against hand labels. Calls the Claude API, so it costs money.

    uv run python evals/run_judge_eval.py --estimate     # token and cost estimate, no API calls
    uv run python evals/run_judge_eval.py                # judge all items in evals/judge/items.jsonl

The hand labels (evals/judge/labels.jsonl, "faithful": true/false) are the ground truth. The judge
is only trusted if it agrees with them; the main number is how many unfaithful answers it catches
(recall on "unfaithful"), since a missed unfaithful answer is the costly error.

Reported: agreement, Cohen's kappa, unfaithful recall and precision, the disagreements, and, as a
second check, how many of the deliberately edited items (evals/judge/key.jsonl) it flagged.
"""

from __future__ import annotations

import argparse
import json
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from coverage_assistant.answer import PRICES, format_context  # noqa: E402
from coverage_assistant.chunking import read_chunks  # noqa: E402
from coverage_assistant.judge import (  # noqa: E402
    DEFAULT_JUDGE_EFFORT, DEFAULT_JUDGE_MODEL, JUDGE_PROMPT, JUDGE_PROMPT_VERSION, format_answer, judge_answer)
from coverage_assistant.retrieval import Hit  # noqa: E402
from coverage_assistant.schemas import Answer  # noqa: E402

JUDGE_DIR = ROOT / "evals" / "judge"


def load_jsonl(path: Path) -> list[dict]:
    return [json.loads(l) for l in path.read_text(encoding="utf-8").splitlines() if l.strip()]


def agreement(pairs: list[tuple[bool, bool]]) -> dict:
    """pairs of (hand label, judge verdict), True = faithful. 'Positive' = unfaithful (what we want caught)."""
    n = len(pairs)
    if not n:
        return {"n": 0}
    tp = sum(1 for h, j in pairs if not h and not j)  # both say unfaithful
    fp = sum(1 for h, j in pairs if h and not j)  # judge flags a faithful answer
    fn = sum(1 for h, j in pairs if not h and j)  # judge misses an unfaithful answer
    tn = n - tp - fp - fn
    po = (tp + tn) / n
    pe = ((tp + fn) * (tp + fp) + (tn + fp) * (tn + fn)) / (n * n)
    return {
        "n": n,
        "hand_unfaithful": tp + fn,
        "agreement": round(po, 3),
        "kappa": round((po - pe) / (1 - pe), 3) if pe < 1 else None,
        "unfaithful_recall": round(tp / (tp + fn), 3) if tp + fn else None,
        "unfaithful_precision": round(tp / (tp + fp), 3) if tp + fp else None,
        "missed_unfaithful": fn,
        "false_alarms": fp,
    }


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("--model", default=DEFAULT_JUDGE_MODEL)
    p.add_argument("--effort", default=DEFAULT_JUDGE_EFFORT)
    p.add_argument("--ids", default=None, help="comma-separated item ids, e.g. j01,j02")
    p.add_argument("--estimate", action="store_true", help="print a token/cost estimate and exit (no API calls)")
    args = p.parse_args()

    items = load_jsonl(JUDGE_DIR / "items.jsonl")
    if args.ids:
        wanted = set(args.ids.split(","))
        items = [it for it in items if it["item_id"] in wanted]
    labels = {r["item_id"]: r for r in load_jsonl(JUDGE_DIR / "labels.jsonl")}
    key = {r["item_id"]: r for r in load_jsonl(JUDGE_DIR / "key.jsonl")}
    chunks = {c.chunk_id: c for c in read_chunks(ROOT / "data" / "processed" / "chunks.jsonl")}

    def prepared(it: dict):
        hits = [Hit(chunks[cid], 0.0) for cid in it["context_chunks"]]
        ans = Answer(supported=True, answer=it["answer"], conditions=it["conditions"], citations=it["citations"])
        return hits, ans

    if args.estimate:
        chars = sum(len(JUDGE_PROMPT) + len(format_context(h)) + len(format_answer(a)) + len(it["question"])
                    for it in items for h, a in [prepared(it)])
        tin, tout = chars / 4, 2500 * len(items)  # output includes thinking; 2,500 is a guess
        pin, pout = PRICES.get(args.model, (0, 0))
        print(f"{len(items)} items, ~{tin:,.0f} input + ~{tout:,.0f} output tokens => ~${(tin * pin + tout * pout) / 1e6:.2f} on {args.model}")
        return

    rows = []
    for it in items:
        hits, ans = prepared(it)
        r = judge_answer(it["question"], ans, hits, model=args.model, effort=args.effort)
        hand = labels.get(it["item_id"], {}).get("faithful")
        row = {
            "item_id": it["item_id"], "question_id": it["question_id"], "hand_faithful": hand,
            "judge_faithful": r.faithful, "edited": key[it["item_id"]]["edited"], "error": r.error,
            "claims": [c.model_dump() for c in r.judgment.claims] if r.judgment else [],
            "latency_ms": r.latency_ms, "cost_usd": r.cost_usd, "served_by": r.served_by,
        }
        rows.append(row)
        bad = [c for c in row["claims"] if c["verdict"] != "supported"]
        flag = "  " if hand is None else ("ok" if hand == r.faithful else "XX")
        print(f"{flag} {it['item_id']} hand={hand} judge={r.faithful} edited={row['edited']} "
              f"claims={len(row['claims'])} flagged={len(bad)} {r.latency_ms}ms ${r.cost_usd:.4f}{' ' + r.error if r.error else ''}")
        for c in bad:
            print(f"     [{c['verdict']}] {c['claim']}")

    judged = [r for r in rows if r["judge_faithful"] is not None]
    summary = {
        "n_items": len(rows),
        "judge_errors": sum(1 for r in rows if r["error"]),
        "vs_hand_labels": agreement([(r["hand_faithful"], r["judge_faithful"]) for r in judged if r["hand_faithful"] is not None]),
        "edited_flagged": f"{sum(1 for r in judged if r['edited'] and not r['judge_faithful'])}/{sum(1 for r in judged if r['edited'])}",
        "unedited_flagged": f"{sum(1 for r in judged if not r['edited'] and not r['judge_faithful'])}/{sum(1 for r in judged if not r['edited'])}",
        "disagreements": [r["item_id"] for r in judged if r["hand_faithful"] is not None and r["hand_faithful"] != r["judge_faithful"]],
        "total_cost_usd": round(sum(r["cost_usd"] for r in rows), 4),
        "config": {"model": args.model, "effort": args.effort, "prompt_version": JUDGE_PROMPT_VERSION, "ids": args.ids},
    }
    if not summary["vs_hand_labels"].get("n"):
        print("no hand labels yet: fill evals/judge/labels.jsonl to measure agreement")
    print(json.dumps({k: v for k, v in summary.items() if k != "config"}, indent=2))
    out = ROOT / "evals" / "results" / f"{date.today()}-judge-{JUDGE_PROMPT_VERSION}-{args.model}-{args.effort}-n{len(rows)}{'-subset' if args.ids else ''}.json"
    out.write_text(json.dumps({**summary, "per_item": rows}, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"saved {out.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
