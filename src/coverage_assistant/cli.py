"""Command line: `coverage ingest | chunk | search "<question>"`."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
RAW_DIR = ROOT / "data" / "raw" / "ncd"
CHUNKS = ROOT / "data" / "processed" / "chunks.jsonl"


def main(argv: list[str] | None = None) -> None:
    p = argparse.ArgumentParser(prog="coverage")
    sub = p.add_subparsers(dest="cmd", required=True)
    ing = sub.add_parser("ingest", help="download NCDs from the CMS Coverage API")
    ing.add_argument("--force", action="store_true")
    ch = sub.add_parser("chunk", help="build data/processed/chunks.jsonl")
    ch.add_argument("--max-chars", type=int, default=1500)
    ch.add_argument("--entries", choices=["none", "reference", "bullets"], default="reference",
                    help="extra chunks per list entry (see chunking.chunk_document)")
    s = sub.add_parser("search", help="search chunks (bm25, dense or hybrid)")
    s.add_argument("question")
    s.add_argument("-k", type=int, default=5)
    s.add_argument("--retriever", choices=["bm25", "dense", "hybrid", "rerank"], default="bm25")
    s.add_argument("--model", default="BAAI/bge-small-en-v1.5")
    a = sub.add_parser("ask", help="answer a question with citations (needs Anthropic credentials)")
    a.add_argument("question")
    a.add_argument("-k", type=int, default=5)
    a.add_argument("--retriever", choices=["bm25", "dense", "hybrid", "rerank"], default="rerank")
    a.add_argument("--context", choices=["top-k", "rules"], default="rules", help="add each retrieved NCD's rules section")
    a.add_argument("--model", default=None, help="Claude model (default: ANSWER_MODEL or claude-opus-5-5)")
    args = p.parse_args(argv)
    if hasattr(sys.stdout, "reconfigure"):  # Windows consoles default to cp1252 and mangle § and ’
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")

    if args.cmd == "ingest":
        from .ingest import fetch_all

        n = fetch_all(RAW_DIR, force=args.force)
        print(f"fetched {n} new NCDs into {RAW_DIR}")
    elif args.cmd == "chunk":
        from .chunking import chunk_all, write_chunks
        from .ingest import load_raw

        chunks = chunk_all(load_raw(RAW_DIR), args.max_chars, args.entries)
        write_chunks(chunks, CHUNKS)
        print(f"wrote {len(chunks)} chunks to {CHUNKS}")
    elif args.cmd == "search":
        from .chunking import read_chunks
        from .retrieval import build_retriever

        retriever = build_retriever(args.retriever, read_chunks(CHUNKS), args.model, cache_dir=CHUNKS.parent)
        for h in retriever.search(args.question, args.k):
            preview = h.chunk.text[:160].replace("\n", " ")
            print(f"{h.score:7.3f}  {h.chunk.chunk_id}  [{h.chunk.title}]\n        {preview}...")

    elif args.cmd == "ask":
        from .answer import answer_question
        from .chunking import read_chunks
        from .context import build_context, rules_index
        from .retrieval import build_retriever

        chunks = read_chunks(CHUNKS)
        retriever = build_retriever(args.retriever, chunks, cache_dir=CHUNKS.parent)
        hits = build_context(retriever, args.question, args.k, args.context, rules_index(chunks))
        r = answer_question(args.question, hits, model=args.model)
        ans = r.answer
        print(("SUPPORTED" if ans.supported else "NOT SUPPORTED") + f": {ans.answer}")
        for cond in ans.conditions:
            print(f"  - {cond}")
        for cit in ans.citations:
            print(f'  [{cit.chunk_id}] "{cit.quote}"')
        print(f"\n({r.served_by or r.model}, {r.attempts} attempt(s), {r.latency_ms} ms, "
              f"{r.input_tokens}+{r.output_tokens} tokens, ${r.cost_usd:.4f}, request {r.request_id})")


if __name__ == "__main__":
    main()
