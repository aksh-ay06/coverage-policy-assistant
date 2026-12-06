"""Retrieval. v1 is a from-scratch BM25 baseline; hybrid/rerank retrievers should share the same interface."""

from __future__ import annotations

import math
import re
from collections import Counter
from dataclasses import dataclass
from typing import Protocol

from .schemas import Chunk

_TOKEN = re.compile(r"[a-z0-9]+(?:\.[0-9]+)*")
_STOP = frozenset(
    "a an and are as at be by for from has have in is it its of on or that the to was were will with "
    "does do i my can what which who when how this these those under".split()
)


def tokenize(text: str) -> list[str]:
    return [t for t in _TOKEN.findall(text.lower()) if t not in _STOP]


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
