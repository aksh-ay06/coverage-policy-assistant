"""Dense and hybrid retrieval, tested with a deterministic fake embedder (no model download in CI)."""

import numpy as np

from coverage_assistant.embeddings import cached_document_embeddings
from coverage_assistant.retrieval import BM25Retriever, DenseRetriever, Hit, HybridRetriever
from coverage_assistant.schemas import Chunk


def _chunk(cid: str, title: str, text: str) -> Chunk:
    return Chunk(chunk_id=cid, ncd_id=cid, document_id=0, document_version=1, title=title, section="indications_limitations", text=text)


CHUNKS = [
    _chunk("cpap", "Continuous Positive Airway Pressure (CPAP)", "CPAP for obstructive sleep apnea."),
    _chunk("oxygen", "Home Use of Oxygen", "Oxygen therapy for hypoxemia."),
    _chunk("acu", "Acupuncture", "Acupuncture for chronic low back pain."),
]

# Hand-built concept space: [sleep/breathing-machine, oxygen, needles/back]
CONCEPTS = {"cpap": [1, 0, 0], "sleep": [1, 0, 0], "breathing machine": [1, 0, 0], "oxygen": [0, 1, 0], "acupuncture": [0, 0, 1], "needles": [0, 0, 1]}


class FakeEmbedder:
    name = "fake"

    def __init__(self):
        self.doc_calls = 0

    def _vec(self, text: str) -> np.ndarray:
        v = np.zeros(3, dtype=np.float32)
        for phrase, c in CONCEPTS.items():
            if phrase in text.lower():
                v += np.asarray(c, dtype=np.float32)
        n = np.linalg.norm(v)
        return v / n if n else v

    def embed_documents(self, texts):
        self.doc_calls += 1
        return np.stack([self._vec(t) for t in texts])

    def embed_query(self, text):
        return self._vec(text)


def test_dense_finds_paraphrase_that_bm25_misses():
    query = "will they pay for a breathing machine at night"
    assert BM25Retriever(CHUNKS).search(query, k=3) == []  # no shared terms with any chunk
    hits = DenseRetriever(CHUNKS, FakeEmbedder()).search(query, k=1)
    assert hits[0].chunk.chunk_id == "cpap"


class _Fixed:
    """Retriever that returns a fixed ranking, to test fusion arithmetic in isolation."""

    def __init__(self, ids):
        self.ids = ids

    def search(self, query, k=5):
        by_id = {c.chunk_id: c for c in CHUNKS}
        return [Hit(by_id[i], 0.0) for i in self.ids[:k]]


def test_rrf_scores_and_order():
    hybrid = HybridRetriever([_Fixed(["cpap", "oxygen"]), _Fixed(["oxygen", "acu"])], rrf_k=60)
    hits = hybrid.search("q", k=3)
    assert [h.chunk.chunk_id for h in hits] == ["oxygen", "cpap", "acu"]  # in both lists beats first in one
    assert abs(hits[0].score - (1 / 62 + 1 / 61)) < 1e-12
    assert abs(hits[1].score - 1 / 61) < 1e-12


def test_rrf_survives_one_empty_retriever():
    hits = HybridRetriever([_Fixed([]), _Fixed(["acu"])]).search("q", k=5)
    assert [h.chunk.chunk_id for h in hits] == ["acu"]


def test_hybrid_end_to_end_with_bm25_and_dense():
    hybrid = HybridRetriever([BM25Retriever(CHUNKS), DenseRetriever(CHUNKS, FakeEmbedder())])
    assert hybrid.search("breathing machine for sleep", k=1)[0].chunk.chunk_id == "cpap"
    assert hybrid.search("needles in my back", k=1)[0].chunk.chunk_id == "acu"


def test_embedding_cache_reuses_vectors(tmp_path):
    emb = FakeEmbedder()
    texts = ["cpap", "oxygen"]
    a = cached_document_embeddings(emb, texts, tmp_path)
    b = cached_document_embeddings(emb, texts, tmp_path)
    assert emb.doc_calls == 1
    np.testing.assert_array_equal(a, b)
    cached_document_embeddings(emb, ["cpap", "acupuncture"], tmp_path)  # different texts -> new cache entry
    assert emb.doc_calls == 2
