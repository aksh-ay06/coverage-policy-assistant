"""Retrieval eval: Recall@k and MRR at the NCD (document) level.

Usage:
    uv run python evals/run_retrieval_eval.py                       # full corpus, saves a result file
    uv run python evals/run_retrieval_eval.py --fixture --no-save   # CI: tiny committed corpus, no network

Unanswerable questions (empty gold_ncd_ids) are skipped here; they are scored by the refusal eval.
"""

from __future__ import annotations

import argparse
import json
import sys
from datetime import date
from pathlib import Path

from coverage_assistant.chunking import chunk_all, read_chunks
from coverage_assistant.ingest import load_raw
from coverage_assistant.retrieval import BM25Retriever
from coverage_assistant.schemas import EvalQuestion

ROOT = Path(__file__).resolve().parents[1]


def load_questions(path: Path) -> list[EvalQuestion]:
    with path.open(encoding="utf-8") as f:
        return [EvalQuestion(**json.loads(line)) for line in f if line.strip()]


def ranked_ncds(retriever, question: str, k: int, pool: int = 50) -> list[str]:
    """Collapse chunk hits to a de-duplicated NCD ranking, keeping the first k distinct NCDs."""
    seen: list[str] = []
    for h in retriever.search(question, k=pool):
        if h.chunk.ncd_id not in seen:
            seen.append(h.chunk.ncd_id)
        if len(seen) == k:
            break
    return seen


def evaluate(retriever, questions: list[EvalQuestion], k: int) -> dict:
    rows = []
    for q in questions:
        if not q.gold_ncd_ids:
            continue
        ranked = ranked_ncds(retriever, q.question, k)
        gold = set(q.gold_ncd_ids)
        recall = len(gold & set(ranked)) / len(gold)
        rr = next((1 / (i + 1) for i, n in enumerate(ranked) if n in gold), 0.0)
        rows.append({"id": q.id, "category": q.category, "recall": recall, "rr": rr, "ranked": ranked, "gold": sorted(gold)})
    n = max(len(rows), 1)
    return {
        f"recall@{k}": round(sum(r["recall"] for r in rows) / n, 3),
        "mrr": round(sum(r["rr"] for r in rows) / n, 3),
        "n_questions": len(rows),
        "per_question": rows,
    }


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("-k", type=int, default=5)
    p.add_argument("--fixture", action="store_true", help="use tests/fixtures/ncd instead of the full corpus")
    p.add_argument("--max-chars", type=int, default=1500)
    p.add_argument("--min-recall", type=float, default=0.0, help="exit non-zero if recall@k falls below this")
    p.add_argument("--no-save", action="store_true")
    args = p.parse_args()

    if args.fixture:
        chunks = chunk_all(load_raw(ROOT / "tests" / "fixtures" / "ncd"), args.max_chars)
        corpus = "fixture"
    else:
        chunks = read_chunks(ROOT / "data" / "processed" / "chunks.jsonl")
        corpus = "full"

    questions = load_questions(ROOT / "evals" / "questions.jsonl")
    result = evaluate(BM25Retriever(chunks), questions, args.k)
    result["config"] = {"retriever": "bm25", "k": args.k, "max_chars": args.max_chars, "corpus": corpus, "n_chunks": len(chunks)}

    for r in result["per_question"]:
        flag = "ok  " if r["recall"] == 1 else "MISS"
        print(f"{flag} {r['id']} [{r['category']}] recall={r['recall']:.2f} rr={r['rr']:.2f} gold={r['gold']} got={r['ranked']}")
    print(f"\nrecall@{args.k}={result[f'recall@{args.k}']}  mrr={result['mrr']}  n={result['n_questions']}  ({corpus}, {len(chunks)} chunks)")

    if not args.no_save:
        out = ROOT / "evals" / "results" / f"{date.today()}-bm25-{corpus}.json"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(json.dumps(result, indent=2), encoding="utf-8")
        print(f"saved {out.relative_to(ROOT)}")

    if result[f"recall@{args.k}"] < args.min_recall:
        sys.exit(f"recall@{args.k} below threshold {args.min_recall}")


if __name__ == "__main__":
    main()
