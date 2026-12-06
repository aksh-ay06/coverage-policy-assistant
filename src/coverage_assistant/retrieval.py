"""Retrieval: from-scratch BM25 baseline, dense embeddings, and RRF hybrid. All share `search(query, k)`."""

from __future__ import annotations

import math
import re
from collections import Counter
from dataclasses import dataclass
from pathlib import Path
from typing import Protocol

from .schemas import Chunk

_TOKEN = re.compile(r"[a-z0-9]+(?:\.[0-9]+)*")
_STOP = frozenset(
    "a an and are as at be by for from has have in is it its of on or that the to was were will with "
    "does do i my can what which who when how this these those under".split()
)


def _stem(t: str) -> str:
    """Plural stripping only: 'humidifiers' -> 'humidifier', 'lifts' -> 'lift', 'therapies' -> 'therapy'.
    Leaves words ending in 'ss', short words and numbers alone. Crude ('glasses' -> 'glasse', so it
    won't match 'glass'), but queries and documents are stemmed the same way. Without it BM25 could not
    match 'humidifier' to the DME row 'Humidifiers' (q043) or 'lift' to 'Patient Lifts' (q045)."""
    if len(t) > 3 and t.endswith("s") and not t.endswith("ss") and not t[0].isdigit():
        if t.endswith("ies") and len(t) > 4:
            return t[:-3] + "y"
        return t[:-1]
    return t


def tokenize(text: str, stem: bool = True) -> list[str]:
    toks = [t for t in _TOKEN.findall(text.lower()) if t not in _STOP]
    return [_stem(t) for t in toks] if stem else toks


@dataclass
class Hit:
    chunk: Chunk
    score: float


class Retriever(Protocol):
    def search(self, query: str, k: int = 5) -> list[Hit]: ...


class BM25Retriever:
    """Okapi BM25 over chunk title + text. The title is included because NCD titles name the service."""

    def __init__(self, chunks: list[Chunk], k1: float = 1.5, b: float = 0.75) -> None:
        self.chunks = chunks
        self.k1, self.b = k1, b
        self.docs = [Counter(tokenize(f"{c.title}\n{c.text}")) for c in chunks]
        self.lengths = [sum(d.values()) for d in self.docs]
        self.avgdl = sum(self.lengths) / max(len(self.lengths), 1)
        df: Counter[str] = Counter()
        for d in self.docs:
            df.update(d.keys())
        n = len(chunks)
        self.idf = {t: math.log(1 + (n - f + 0.5) / (f + 0.5)) for t, f in df.items()}

    def score(self, query_tokens: list[str], i: int) -> float:
        doc, dl = self.docs[i], self.lengths[i]
        s = 0.0
        for t in query_tokens:
            tf = doc.get(t, 0)
            if tf:
                s += self.idf[t] * tf * (self.k1 + 1) / (tf + self.k1 * (1 - self.b + self.b * dl / self.avgdl))
        return s

    def search(self, query: str, k: int = 5) -> list[Hit]:
        q = tokenize(query)
        scored = ((self.score(q, i), i) for i in range(len(self.chunks)))
        top = sorted((x for x in scored if x[0] > 0), reverse=True)[:k]
        return [Hit(self.chunks[i], s) for s, i in top]


def chunk_embedding_text(c: Chunk) -> str:
    """What gets embedded: the NCD title carries the service name, which the section text often omits."""
    return f"{c.title}\n{c.text}"


class DenseRetriever:
    """Cosine similarity over normalised embeddings (dot product)."""

    def __init__(self, chunks: list[Chunk], embedder, cache_dir: Path | None = None) -> None:
        from .embeddings import cached_document_embeddings

        self.chunks = chunks
        self.embedder = embedder
        self.matrix = cached_document_embeddings(embedder, [chunk_embedding_text(c) for c in chunks], cache_dir)

    def search(self, query: str, k: int = 5) -> list[Hit]:
        import numpy as np

        scores = self.matrix @ np.asarray(self.embedder.embed_query(query), dtype=np.float32)
        top = np.argsort(-scores)[:k]
        return [Hit(self.chunks[i], float(scores[i])) for i in top]


class HybridRetriever:
    """Reciprocal rank fusion: score(chunk) = sum over retrievers of 1 / (rrf_k + rank).

    RRF uses ranks only, so BM25 scores (unbounded) and cosine scores (-1..1) never need calibrating
    against each other. rrf_k=60 is the value from Cormack et al. (2009); it damps the top ranks.
    """

    def __init__(self, retrievers: list, rrf_k: int = 60, pool: int = 50) -> None:
        self.retrievers = retrievers
        self.rrf_k = rrf_k
        self.pool = pool

    def search(self, query: str, k: int = 5) -> list[Hit]:
        fused: dict[str, float] = {}
        by_id: dict[str, Chunk] = {}
        for r in self.retrievers:
            for rank, h in enumerate(r.search(query, k=self.pool), start=1):
                fused[h.chunk.chunk_id] = fused.get(h.chunk.chunk_id, 0.0) + 1.0 / (self.rrf_k + rank)
                by_id[h.chunk.chunk_id] = h.chunk
        top = sorted(fused.items(), key=lambda kv: (-kv[1], kv[0]))[:k]
        return [Hit(by_id[cid], s) for cid, s in top]


class RerankingRetriever:
    """Second stage: take the base retriever's top `pool` chunks and reorder them with a reranker.

    The reranker reads the query and each chunk (title + text) together, so it can match
    "breathing exercise program for COPD" to "pulmonary rehabilitation" even when the two
    first-stage retrievers disagree about the chunk. It can only promote what is in the pool.
    """

    def __init__(self, base, reranker, pool: int = 50) -> None:
        self.base = base
        self.reranker = reranker
        self.pool = pool

    def search(self, query: str, k: int = 5) -> list[Hit]:
        candidates = self.base.search(query, max(self.pool, k))
        head, tail = candidates[: self.pool], candidates[self.pool :]
        if not head:
            return []
        scores = self.reranker.score(query, [chunk_embedding_text(h.chunk) for h in head])
        order = sorted(range(len(head)), key=lambda i: (-scores[i], i))  # ties keep first-stage order
        lowest = min(scores)
        # Chunks past the reranked pool keep first-stage order below every reranked chunk.
        return ([Hit(head[i].chunk, scores[i]) for i in order] + [Hit(h.chunk, lowest - 1.0) for h in tail])[:k]


RETRIEVERS = ("bm25", "dense", "hybrid", "rerank")
DEFAULT_RERANKER = "cross-encoder/ms-marco-MiniLM-L-6-v2"


def build_retriever(
    kind: str,
    chunks: list[Chunk],
    model: str = "BAAI/bge-small-en-v1.5",
    cache_dir: Path | None = None,
    reranker: str = DEFAULT_RERANKER,
    rerank_pool: int = 20,
):
    """Factory used by the CLI and the eval so both build retrievers the same way.
    'rerank' = hybrid first stage + cross-encoder reranker over its top `rerank_pool` chunks (20: see DECISIONS.md)."""
    if kind == "bm25":
        return BM25Retriever(chunks)
    from .embeddings import SentenceTransformerEmbedder

    dense = DenseRetriever(chunks, SentenceTransformerEmbedder(model), cache_dir)
    if kind == "dense":
        return dense
    hybrid = HybridRetriever([BM25Retriever(chunks), dense])
    if kind == "hybrid":
        return hybrid
    if kind == "rerank":
        from .embeddings import CrossEncoderReranker

        return RerankingRetriever(hybrid, CrossEncoderReranker(reranker), pool=rerank_pool)
    raise ValueError(f"unknown retriever: {kind}")
