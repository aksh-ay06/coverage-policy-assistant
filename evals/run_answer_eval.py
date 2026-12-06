"""End-to-end answer eval: retrieve -> answer -> score. Calls the Claude API, so it costs money.

    uv run python evals/run_answer_eval.py --estimate        # token and cost estimate, no API calls
    uv run python evals/run_answer_eval.py --limit 5         # small paid smoke run
    uv run python evals/run_answer_eval.py                   # all 60 training questions (hybrid by default)

Deterministic metrics (no LLM judge yet):
  - refusal behaviour: unanswerable questions must come back supported=False; all others supported=True
  - citation validity: share of supported answers whose quotes all appear verbatim (after one retry)
  - grounding: share of supported, answerable answers that cite at least one gold NCD
  - retries, downgrades, latency p50/p95, tokens and cost
  - faithfulness (on by default, --no-judge to skip): a second model (judge.py, Sonnet 5.5) splits each
    supported answer into claims and checks each against the excerpts; the answer is faithful only if
    every claim is supported. Checked against 30 hand labels: caught 10/10 unfaithful, 2/20 false
    alarms on hedges (DECISIONS.md), so read flagged answers before trusting the count.
"""

from __future__ import annotations

import argparse
import json
import math
import statistics
from datetime import date
from pathlib import Path

from coverage_assistant.answer import DEFAULT_MODEL, PRICES, PROMPT_VERSION, SYSTEM_PROMPT, answer_question, format_context
from coverage_assistant.chunking import read_chunks
from coverage_assistant.context import DEFAULT_MAX_ENTRIES, MODES, build_context, rules_index
from coverage_assistant.judge import DEFAULT_JUDGE_EFFORT, DEFAULT_JUDGE_MODEL, JUDGE_PROMPT, JUDGE_PROMPT_VERSION, format_answer, judge_answer
from coverage_assistant.retrieval import RETRIEVERS, build_retriever

ROOT = Path(__file__).resolve().parents[1]


def load_questions(path: Path):
    with path.open(encoding="utf-8") as f:
        return [json.loads(line) for line in f if line.strip()]


def score(rows: list[dict]) -> dict:
    answerable = [r for r in rows if r["category"] != "unanswerable"]
    unanswerable = [r for r in rows if r["category"] == "unanswerable"]
    supported = [r for r in rows if r["supported"]]
    lat = sorted(r["latency_ms"] for r in rows)

    def share(xs, pred):
        return round(sum(1 for x in xs if pred(x)) / len(xs), 3) if xs else None

    judged = [r for r in supported if r.get("judge_faithful") is not None]
    out = {
        "n": len(rows),
        "answered_when_answerable": share(answerable, lambda r: r["supported"]),
        "refused_when_unanswerable": share(unanswerable, lambda r: not r["supported"]),
        "wrongly_answered_unanswerable": [r["id"] for r in unanswerable if r["supported"]],
        "wrongly_refused_answerable": [r["id"] for r in answerable if not r["supported"]],
        "citation_valid_supported": share(supported, lambda r: not r["problems"]),
        "cites_gold_ncd": share([r for r in answerable if r["supported"]], lambda r: bool(set(r["cited_ncds"]) & set(r["gold"]))),
        "retry_rate": share(rows, lambda r: r["attempts"] > 1),
        "downgrade_rate": share(rows, lambda r: r["downgraded"]),
        "model_refusals": sum(r["refused"] for r in rows),
        "latency_ms_p50": statistics.median(lat) if lat else None,
        "latency_ms_p95": lat[min(len(lat) - 1, math.ceil(0.95 * len(lat)) - 1)] if lat else None,  # nearest-rank
        "total_cost_usd": round(sum(r["cost_usd"] for r in rows), 4),
        "cost_per_question_usd": round(sum(r["cost_usd"] for r in rows) / len(rows), 4) if rows else None,
    }
    if any("judge_faithful" in r for r in rows):
        out["faithful_supported"] = share(judged, lambda r: r["judge_faithful"])
        out["judge_flagged"] = [r["id"] for r in judged if not r["judge_faithful"]]
        out["judge_errors"] = [r["id"] for r in supported if r.get("judge_error")]
        out["judge_cost_usd"] = round(sum(r.get("judge_cost_usd", 0.0) for r in rows), 4)
    return out


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("--retriever", choices=RETRIEVERS, default="hybrid")
    p.add_argument("-k", type=int, default=5)
    p.add_argument("--model", default=DEFAULT_MODEL)
    p.add_argument("--effort", default="medium")
    p.add_argument("--context", choices=MODES, default="rules", help="top-k chunks only, or add each NCD's rules section")
    p.add_argument("--max-entries", default=str(DEFAULT_MAX_ENTRIES), help="list-row chunks per NCD in the top k; 'none' = no cap")
    p.add_argument("--limit", type=int, default=None)
    p.add_argument("--questions", default="questions.jsonl", help="question file in evals/ (heldout.jsonl = held-out set)")
    p.add_argument("--ids", default=None, help="comma-separated question ids to run, e.g. q018,q021")
    p.add_argument("--estimate", action="store_true", help="print a token/cost estimate and exit (no API calls)")
    p.add_argument("--no-judge", action="store_true", help="skip the faithfulness judge (saves about 30%% of the cost)")
    p.add_argument("--judge-model", default=DEFAULT_JUDGE_MODEL)
    args = p.parse_args()

    questions = load_questions(ROOT / "evals" / args.questions)
    qset = "" if args.questions == "questions.jsonl" else Path(args.questions).stem + "-"
    if args.ids:
        wanted = set(args.ids.split(","))
        questions = [q for q in questions if q["id"] in wanted]
    questions = questions[: args.limit]
    chunks = read_chunks(ROOT / "data" / "processed" / "chunks.jsonl")
    retriever = build_retriever(args.retriever, chunks, cache_dir=ROOT / "data" / "processed")
    rules = rules_index(chunks)
    max_entries = None if args.max_entries == "none" else int(args.max_entries)

    def context(question: str):
        return build_context(retriever, question, args.k, args.context, rules, max_entries_per_ncd=max_entries)

    if args.estimate:
        # ~4 characters per token for English. Output includes adaptive thinking, which varies a lot; 1,500 is a guess.
        chars = sum(len(SYSTEM_PROMPT) + len(format_context(context(q["question"]))) + len(q["question"]) for q in questions)
        tin, tout = chars / 4, 1500 * len(questions)
        pin, pout = PRICES.get(args.model, (0, 0))
        print(f"{len(questions)} questions, ~{tin:,.0f} input + ~{tout:,.0f} output tokens "
              f"=> ~${(tin * pin + tout * pout) / 1e6:.2f} on {args.model} (before retries)")
        if not args.no_judge:
            # Upper bound: assumes every answer is supported and judged. ~600 characters of answer; ~1,200 output tokens (measured: the first judge run averaged about that).
            jin = sum(len(JUDGE_PROMPT) + len(format_context(context(q["question"]))) + len(q["question"]) + 600 for q in questions) / 4
            jout = 1200 * len(questions)
            jpin, jpout = PRICES.get(args.judge_model, (0, 0))
            print(f"judge: up to ~${(jin * jpin + jout * jpout) / 1e6:.2f} on {args.judge_model}")
        return

    rows = []
    for q in questions:
        hits = context(q["question"])
        r = answer_question(q["question"], hits, model=args.model, effort=args.effort)
        chunk_ncd = {h.chunk.chunk_id: h.chunk.ncd_id for h in hits}
        row = {
            "id": q["id"], "category": q["category"], "phrasing": q.get("phrasing", "policy"), "gold": q["gold_ncd_ids"],
            "supported": r.answer.supported, "answer": r.answer.answer, "conditions": r.answer.conditions,
            "citations": [c.model_dump() for c in r.answer.citations],
            "context_chunks": [h.chunk.chunk_id for h in hits],
            "cited_ncds": sorted({chunk_ncd.get(c.chunk_id) for c in r.answer.citations} - {None}),
            "attempts": r.attempts, "problems": r.problems, "refused": r.refused, "downgraded": r.downgraded,
            "latency_ms": r.latency_ms, "cost_usd": r.cost_usd, "served_by": r.served_by, "request_id": r.request_id,
        }
        if not args.no_judge and r.answer.supported:
            j = judge_answer(q["question"], r.answer, hits, model=args.judge_model)
            row.update({
                "judge_faithful": j.faithful, "judge_error": j.error, "judge_cost_usd": j.cost_usd,
                "judge_flagged_claims": [c.model_dump() for c in j.judgment.claims if c.verdict != "supported"] if j.judgment else [],
            })
        rows.append(row)
        flag = "ok " if (row["supported"] == (q["category"] != "unanswerable")) else "XX "
        print(f"{flag}{q['id']} [{q['category']}] supported={row['supported']} cites={row['cited_ncds']} "
              f"attempts={r.attempts} {r.latency_ms}ms ${r.cost_usd:.4f}"
              + ("" if "judge_faithful" not in row else f" faithful={row['judge_faithful']}"))
        for c in row.get("judge_flagged_claims", []):
            print(f"     [{c['verdict']}] {c['claim']}")

    summary = score(rows)
    summary["config"] = {"judge": None if args.no_judge else {"model": args.judge_model, "effort": DEFAULT_JUDGE_EFFORT, "prompt_version": JUDGE_PROMPT_VERSION}, "retriever": args.retriever, "k": args.k, "context": args.context, "model": args.model, "effort": args.effort, "prompt_version": PROMPT_VERSION, "ids": args.ids, "questions": args.questions, "max_entries": max_entries, "n_chunks": len(chunks)}
    print(json.dumps({k: v for k, v in summary.items() if k != "config"}, indent=2))
    out = ROOT / "evals" / "results" / f"{date.today()}-{qset}answer-{PROMPT_VERSION}-{'' if args.retriever == 'hybrid' else args.retriever + '-'}{args.context}-{args.model}-{args.effort}-n{len(rows)}{'' if args.no_judge else '-judged'}{'-subset' if args.ids else ''}.json"
    out.write_text(json.dumps({**summary, "per_question": rows}, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"saved {out.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
