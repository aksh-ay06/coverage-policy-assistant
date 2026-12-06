"""Dense and hybrid retrieval, tested with a deterministic fake embedder (no model download in CI)."""

import numpy as np

from coverage_assistant.embeddings import cached_document_embeddings
from coverage_assistant.retrieval import BM25Retriever, DenseRetriever, Hit, HybridRetriever, RerankingRetriever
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


class FakeReranker:
    """Scores a passage by how many query words it contains; enough to check the reordering logic."""

    def score(self, query, passages):
        words = set(query.lower().split())
        return [float(sum(w in p.lower() for w in words)) for p in passages]


class FixedRetriever:
    def __init__(self, chunks):
        self.chunks = chunks
        self.requested_k = None

    def search(self, query, k=5):
        self.requested_k = k
        return [Hit(c, 1.0 / (i + 1)) for i, c in enumerate(self.chunks[:k])]


def _c(i, text):
    return Chunk(chunk_id=f"NCD-{i}#indications_limitations-0", ncd_id=str(i), document_id=i, document_version=1,
                 title=f"NCD {i}", section="indications_limitations", effective_date=None, text=text)


def test_reranker_promotes_a_low_ranked_match_from_the_pool():
    chunks = [_c(1, "hearing aids"), _c(2, "dental exam"), _c(3, "pulmonary rehabilitation for copd breathing")]
    base = FixedRetriever(chunks)
    r = RerankingRetriever(base, FakeReranker(), pool=50)
    hits = r.search("breathing program for copd", k=1)
    assert [h.chunk.ncd_id for h in hits] == ["3"]
    assert base.requested_k == 50  # reranks the whole pool, not just the top k


def test_reranker_ties_keep_first_stage_order():
    chunks = [_c(1, "alpha"), _c(2, "beta"), _c(3, "gamma")]
    hits = RerankingRetriever(FixedRetriever(chunks), FakeReranker()).search("unrelated words", k=3)
    assert [h.chunk.ncd_id for h in hits] == ["1", "2", "3"]


def test_reranker_handles_empty_pool():
    assert RerankingRetriever(FixedRetriever([]), FakeReranker()).search("q") == []


def test_chunks_past_the_rerank_pool_follow_in_first_stage_order():
    chunks = [_c(1, "alpha"), _c(2, "copd"), _c(3, "copd copd"), _c(4, "delta")]
    hits = RerankingRetriever(FixedRetriever(chunks), FakeReranker(), pool=2).search("copd", k=4)
    assert [h.chunk.ncd_id for h in hits] == ["2", "1", "3", "4"]  # 3 matches but is outside the pool
