"""Retrieval eval: Recall@k and MRR at the NCD (document) level, plus what the answering model sees.

Two views:
  - NCD ranking (recall@k, mrr): are the right NCDs among the first k distinct NCDs? Measures ranking.
  - Context (ctx_*): is the right NCD's coverage-rules section (indications_limitations) in the chunks
    the model is actually given? ctx_opening_* checks the opening rules chunk specifically, which
    usually holds the covered indications. ctx_rules_topk = plain top-k chunks; ctx_rules_expanded = after rules
    expansion (see coverage_assistant/context.py). The first answer eval showed the NCD ranking
    overstates what the model gets, so both are reported.

Usage:
    uv run python evals/run_retrieval_eval.py                       # full corpus, saves a result file
    uv run python evals/run_retrieval_eval.py --fixture --no-save   # CI: tiny committed corpus, no network

Unanswerable questions (empty gold_ncd_ids) are skipped here; they are scored by the refusal eval.
"""

from __future__ import annotations

import argparse
import json
import sys
import time
from datetime import date
from pathlib import Path

from coverage_assistant.chunking import chunk_all, read_chunks
from coverage_assistant.ingest import load_raw
from coverage_assistant.chunking import reference_entries
from coverage_assistant.context import DEFAULT_MAX_ENTRIES, RULES_SECTION, expand_with_rules, rules_index, select_top
from coverage_assistant.retrieval import DEFAULT_RERANKER, RETRIEVERS, build_retriever
from coverage_assistant.schemas import EvalQuestion

ROOT = Path(__file__).resolve().parents[1]


def load_questions(path: Path) -> list[EvalQuestion]:
    with path.open(encoding="utf-8") as f:
        return [EvalQuestion(**json.loads(line)) for line in f if line.strip()]


def ranked_ncds(hits, k: int) -> list[str]:
    """Collapse a chunk ranking to a de-duplicated NCD ranking, keeping the first k distinct NCDs."""
    seen: list[str] = []
    for h in hits:
        if h.chunk.ncd_id not in seen:
            seen.append(h.chunk.ncd_id)
        if len(seen) == k:
            break
    return seen


def rules_coverage(hits, gold: set[str], rules: dict) -> float:
    """Share of gold NCDs whose rules section is in `hits`. A gold NCD with no rules section counts if any of its chunks is."""
    have_rules = {h.chunk.ncd_id for h in hits if h.chunk.section == RULES_SECTION}
    have_any = {h.chunk.ncd_id for h in hits}
    return sum(1 for g in gold if (g in have_rules) or (g not in rules and g in have_any)) / len(gold)


def opening_coverage(hits, gold: set[str], rules: dict) -> float:
    """Share of gold NCDs (with a rules section) whose opening rules chunk is in `hits`."""
    gold = {g for g in gold if g in rules}
    if not gold:
        return 1.0
    have = {h.chunk.chunk_id for h in hits}
    return sum(1 for g in gold if rules[g][0].chunk_id in have) / len(gold)


def _norm(s: str) -> str:
    return " ".join(s.split()).lower()


def row_texts(chunks) -> dict[str, str]:
    """Item name -> full row text for every reference-list row, rebuilt from the section chunks so it
    works whatever the entry-chunking mode."""
    by_ncd: dict[str, list[str]] = {}
    for c in chunks:
        if c.section == RULES_SECTION and "-entry-" not in c.chunk_id:
            by_ncd.setdefault(c.ncd_id, []).append(c.text)
    out: dict[str, str] = {}
    for texts in by_ncd.values():
        for row in reference_entries("\n\n".join(texts)):
            out.setdefault(row.split("\n")[0].strip(), _norm(row))
    return out


def row_coverage(hits, gold_rows: list[str], rows: dict[str, str]) -> float:
    """Share of gold rows whose full text appears inside some chunk in `hits`."""
    texts = [_norm(h.chunk.text) for h in hits]
    return sum(1 for g in gold_rows if any(rows[g] in t for t in texts)) / len(gold_rows)


def evaluate(retriever, questions: list[EvalQuestion], k: int, rules: dict | None = None, pool: int = 50,
             max_entries: int | None = DEFAULT_MAX_ENTRIES, rows_index: dict | None = None) -> dict:
    rows = []
    for q in questions:
        if not q.gold_ncd_ids:
            continue
        t0 = time.perf_counter()
        pool_hits = retriever.search(q.question, k=max(pool, k))
        ms = (time.perf_counter() - t0) * 1000
        ranked = ranked_ncds(pool_hits, k)
        gold = set(q.gold_ncd_ids)
        recall = len(gold & set(ranked)) / len(gold)
        rr = next((1 / (i + 1) for i, n in enumerate(ranked) if n in gold), 0.0)
        row = {"id": q.id, "category": q.category, "phrasing": q.phrasing, "recall": recall, "rr": rr, "ranked": ranked, "gold": sorted(gold), "latency_ms": round(ms, 1)}
        if rules is not None:
            top = select_top(pool_hits, k, max_entries)
            ctx = expand_with_rules(top, pool_hits, rules)
            if q.gold_rows and rows_index is not None:
                missing = [g for g in q.gold_rows if g not in rows_index]
                assert not missing, f"{q.id}: unknown gold rows {missing}"
                row["ctx_row"] = row_coverage(ctx, q.gold_rows, rows_index)
            row["ctx_ncd_topk"] = len(gold & {h.chunk.ncd_id for h in top}) / len(gold)
            row["ctx_rules_topk"] = rules_coverage(top, gold, rules)
            row["ctx_rules_expanded"] = rules_coverage(ctx, gold, rules)
            row["ctx_opening_topk"] = opening_coverage(top, gold, rules)  # ranking alone
            row["ctx_opening_expanded"] = opening_coverage(ctx, gold, rules)  # = gold NCD in top k, by construction
            row["ctx_size"] = len(ctx)
            row["context"] = [h.chunk.chunk_id for h in ctx]
        rows.append(row)
    result = _summary(rows, k)
    lat = sorted(r["latency_ms"] for r in rows)
    result["latency_ms_p50"] = lat[len(lat) // 2] if lat else None  # includes the 50-chunk pool search
    result["by_phrasing"] = {p: _summary([r for r in rows if r["phrasing"] == p], k) for p in sorted({r["phrasing"] for r in rows})}
    result["by_category"] = {c: _summary([r for r in rows if r["category"] == c], k) for c in sorted({r["category"] for r in rows})}
    result["per_question"] = rows
    return result


def _summary(rows: list[dict], k: int) -> dict:
    n = max(len(rows), 1)
    out = {
        f"recall@{k}": round(sum(r["recall"] for r in rows) / n, 3),
        "mrr": round(sum(r["rr"] for r in rows) / n, 3),
        "n_questions": len(rows),
    }
    if rows and "ctx_rules_topk" in rows[0]:
        for key in ("ctx_ncd_topk", "ctx_rules_topk", "ctx_rules_expanded", "ctx_opening_topk", "ctx_opening_expanded"):
            out[key] = round(sum(r[key] for r in rows) / n, 3)
        out["ctx_size_mean"] = round(sum(r["ctx_size"] for r in rows) / n, 2)
    row_qs = [r for r in rows if "ctx_row" in r]
    if row_qs:
        out["ctx_row"] = round(sum(r["ctx_row"] for r in row_qs) / len(row_qs), 3)
        out["n_row_questions"] = len(row_qs)
    return out


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("-k", type=int, default=5)
    p.add_argument("--retriever", choices=RETRIEVERS, default="bm25")
    p.add_argument("--reranker", default=DEFAULT_RERANKER, help="cross-encoder for --retriever rerank")
    p.add_argument("--rerank-pool", type=int, default=20, help="how many first-stage chunks the reranker scores")
    p.add_argument("--model", default="BAAI/bge-small-en-v1.5", help="embedding model for dense/hybrid")
    p.add_argument("--fixture", action="store_true", help="use tests/fixtures/ncd instead of the full corpus")
    p.add_argument("--max-chars", type=int, default=1500)
    p.add_argument("--min-recall", type=float, default=0.0, help="exit non-zero if recall@k falls below this")
    p.add_argument("--no-save", action="store_true")
    p.add_argument("--entries", choices=["none", "reference", "bullets"], default=None,
                   help="rebuild chunks in memory from data/raw with this list-entry mode instead of reading chunks.jsonl")
    p.add_argument("--max-entries", default=str(DEFAULT_MAX_ENTRIES),
                   help="cap on list-row chunks per NCD in the top k; 'none' for no cap")
    p.add_argument("--questions", default="questions.jsonl", help="question file in evals/ (heldout.jsonl = held-out set)")
    args = p.parse_args()

    if args.fixture:
        chunks = chunk_all(load_raw(ROOT / "tests" / "fixtures" / "ncd"), args.max_chars)
        corpus = "fixture"
    elif args.entries:
        chunks = chunk_all(load_raw(ROOT / "data" / "raw" / "ncd"), args.max_chars, args.entries)
        corpus = f"full-entries-{args.entries}"
    else:
        chunks = read_chunks(ROOT / "data" / "processed" / "chunks.jsonl")
        corpus = "full"

    questions = load_questions(ROOT / "evals" / args.questions)
    qset = "" if args.questions == "questions.jsonl" else Path(args.questions).stem + "-"
    if args.fixture:  # only score questions whose gold NCDs exist in the small fixture corpus
        present = {c.ncd_id for c in chunks}
        questions = [q for q in questions if q.gold_ncd_ids and set(q.gold_ncd_ids) <= present]
    retriever = build_retriever(args.retriever, chunks, args.model, cache_dir=ROOT / "data" / "processed", reranker=args.reranker, rerank_pool=args.rerank_pool)
    max_entries = None if args.max_entries == "none" else int(args.max_entries)
    result = evaluate(retriever, questions, args.k, rules=rules_index(chunks), max_entries=max_entries, rows_index=row_texts(chunks))
    model = None if args.retriever == "bm25" else args.model
    rr_model = args.reranker if args.retriever == "rerank" else None
    result["config"] = {"retriever": args.retriever, "model": model, "reranker": rr_model, "rerank_pool": args.rerank_pool if rr_model else None, "k": args.k, "max_chars": args.max_chars, "corpus": corpus, "n_chunks": len(chunks), "questions": args.questions, "max_entries": max_entries}

    for r in result["per_question"]:
        flag = "ok  " if r["recall"] == 1 else "MISS"
        ctx = "" if r["ctx_rules_expanded"] == 1 and r["ctx_opening_expanded"] == 1 else (
            f" CTX-MISS(rules topk={r['ctx_rules_topk']:.2f} expanded={r['ctx_rules_expanded']:.2f} opening={r['ctx_opening_expanded']:.2f})")
        print(f"{flag} {r['id']} [{r['phrasing']}/{r['category']}] recall={r['recall']:.2f} rr={r['rr']:.2f} gold={r['gold']} got={r['ranked']}{ctx}")
    print(f"\nrecall@{args.k}={result[f'recall@{args.k}']}  mrr={result['mrr']}  n={result['n_questions']}  ({corpus}, {len(chunks)} chunks)")
    print(f"context: gold NCD in top-{args.k} chunks={result['ctx_ncd_topk']}  rules in top-{args.k}={result['ctx_rules_topk']}  "
          f"rules after expansion={result['ctx_rules_expanded']}  opening rules chunk in top-{args.k}={result['ctx_opening_topk']}  "
          f"after expansion={result['ctx_opening_expanded']}  list row in context={result.get('ctx_row')} (n={result.get('n_row_questions', 0)})  mean chunks={result['ctx_size_mean']}  p50 query={result['latency_ms_p50']} ms")
    for group in ("by_phrasing", "by_category"):
        for name, s in result[group].items():
            print(f"  {group[3:]}={name:<12} recall@{args.k}={s[f'recall@{args.k}']:.3f}  mrr={s['mrr']:.3f}  n={s['n_questions']}")

    if not args.no_save:
        out = ROOT / "evals" / "results" / f"{date.today()}-{qset}{args.retriever}{'-' + args.model.split('/')[-1] if model else ''}{'-' + rr_model.split('/')[-1] + f'-pool{args.rerank_pool}' if rr_model else ''}-{corpus}{'' if max_entries == DEFAULT_MAX_ENTRIES else f'-cap{args.max_entries}'}-n{result['n_questions']}.json"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(json.dumps(result, indent=2), encoding="utf-8")
        print(f"saved {out.relative_to(ROOT)}")

    if result[f"recall@{args.k}"] < args.min_recall:
        sys.exit(f"recall@{args.k} below threshold {args.min_recall}")


if __name__ == "__main__":
    main()
