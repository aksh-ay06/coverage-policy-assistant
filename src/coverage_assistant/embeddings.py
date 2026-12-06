"""Text embedders. Any object with `embed_documents` and `embed_query` returning L2-normalised vectors works."""

from __future__ import annotations

import hashlib
from pathlib import Path
from typing import Protocol

import numpy as np

# Query instructions recommended by each model's authors. Documents get no prefix.
QUERY_PREFIX = {
    "BAAI/bge-small-en-v1.5": "Represent this sentence for searching relevant passages: ",
    "BAAI/bge-base-en-v1.5": "Represent this sentence for searching relevant passages: ",
}


class Embedder(Protocol):
    name: str

    def embed_documents(self, texts: list[str]) -> np.ndarray: ...

    def embed_query(self, text: str) -> np.ndarray: ...


class SentenceTransformerEmbedder:
    """Local CPU embedder. Requires the `hybrid` extra: `uv sync --extra hybrid`."""

    def __init__(self, model_name: str = "BAAI/bge-small-en-v1.5", batch_size: int = 32) -> None:
        from sentence_transformers import SentenceTransformer

        self.name = model_name
        self.model = SentenceTransformer(model_name, device="cpu")
        self.batch_size = batch_size
        self.query_prefix = QUERY_PREFIX.get(model_name, "")

    def embed_documents(self, texts: list[str]) -> np.ndarray:
        return self.model.encode(texts, batch_size=self.batch_size, normalize_embeddings=True, show_progress_bar=len(texts) > 200)

    def embed_query(self, text: str) -> np.ndarray:
        return self.model.encode(self.query_prefix + text, normalize_embeddings=True)


class CrossEncoderReranker:
    """Scores (query, passage) pairs jointly with a cross-encoder. Slower than embeddings, so it only
    reorders a small candidate pool. Requires the `hybrid` extra."""

    def __init__(self, model_name: str = "cross-encoder/ms-marco-MiniLM-L-6-v2", batch_size: int = 32) -> None:
        from sentence_transformers import CrossEncoder

        self.name = model_name
        self.model = CrossEncoder(model_name, device="cpu")
        self.batch_size = batch_size

    def score(self, query: str, passages: list[str]) -> list[float]:
        return [float(s) for s in self.model.predict([(query, p) for p in passages], batch_size=self.batch_size)]


def cached_document_embeddings(embedder: Embedder, texts: list[str], cache_dir: Path | None) -> np.ndarray:
    """Embed texts, reusing a .npy cache keyed by model name and a hash of the exact texts."""
    if cache_dir is None:
        return np.asarray(embedder.embed_documents(texts), dtype=np.float32)
    digest = hashlib.sha256("\x1e".join(texts).encode("utf-8")).hexdigest()[:16]
    path = cache_dir / f"emb-{embedder.name.replace('/', '__')}-{digest}.npy"
    if path.exists():
        return np.load(path)
    vecs = np.asarray(embedder.embed_documents(texts), dtype=np.float32)
    cache_dir.mkdir(parents=True, exist_ok=True)
    np.save(path, vecs)
    return vecs
