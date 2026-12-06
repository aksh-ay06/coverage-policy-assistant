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
from coverage_assistant.retrieval import build_retriever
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
        rows.append(
            {"id": q.id, "category": q.category, "phrasing": q.phrasing, "recall": recall, "rr": rr, "ranked": ranked, "gold": sorted(gold)}
        )
    result = _summary(rows, k)
    result["by_phrasing"] = {p: _summary([r for r in rows if r["phrasing"] == p], k) for p in sorted({r["phrasing"] for r in rows})}
    result["by_category"] = {c: _summary([r for r in rows if r["category"] == c], k) for c in sorted({r["category"] for r in rows})}
    result["per_question"] = rows
    return result


def _summary(rows: list[dict], k: int) -> dict:
    n = max(len(rows), 1)
    return {
        f"recall@{k}": round(sum(r["recall"] for r in rows) / n, 3),
        "mrr": round(sum(r["rr"] for r in rows) / n, 3),
        "n_questions": len(rows),
    }


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("-k", type=int, default=5)
    p.add_argument("--retriever", choices=["bm25", "dense", "hybrid"], default="bm25")
    p.add_argument("--model", default="BAAI/bge-small-en-v1.5", help="embedding model for dense/hybrid")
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
    if args.fixture:  # only score questions whose gold NCDs exist in the small fixture corpus
        present = {c.ncd_id for c in chunks}
        questions = [q for q in questions if q.gold_ncd_ids and set(q.gold_ncd_ids) <= present]
    retriever = build_retriever(args.retriever, chunks, args.model, cache_dir=ROOT / "data" / "processed")
    result = evaluate(retriever, questions, args.k)
    model = None if args.retriever == "bm25" else args.model
    result["config"] = {"retriever": args.retriever, "model": model, "k": args.k, "max_chars": args.max_chars, "corpus": corpus, "n_chunks": len(chunks)}

    for r in result["per_question"]:
        flag = "ok  " if r["recall"] == 1 else "MISS"
        print(f"{flag} {r['id']} [{r['phrasing']}/{r['category']}] recall={r['recall']:.2f} rr={r['rr']:.2f} gold={r['gold']} got={r['ranked']}")
    print(f"\nrecall@{args.k}={result[f'recall@{args.k}']}  mrr={result['mrr']}  n={result['n_questions']}  ({corpus}, {len(chunks)} chunks)")
    for group in ("by_phrasing", "by_category"):
        for name, s in result[group].items():
            print(f"  {group[3:]}={name:<12} recall@{args.k}={s[f'recall@{args.k}']:.3f}  mrr={s['mrr']:.3f}  n={s['n_questions']}")

    if not args.no_save:
        out = ROOT / "evals" / "results" / f"{date.today()}-{args.retriever}{'-' + args.model.split('/')[-1] if model else ''}-{corpus}-n{result['n_questions']}.json"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(json.dumps(result, indent=2), encoding="utf-8")
        print(f"saved {out.relative_to(ROOT)}")

    if result[f"recall@{args.k}"] < args.min_recall:
        sys.exit(f"recall@{args.k} below threshold {args.min_recall}")


if __name__ == "__main__":
    main()
