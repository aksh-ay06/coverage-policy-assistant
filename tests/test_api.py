"""HTTP API with the fixture corpus, BM25 and a fake answering function (no API calls, no models)."""

from pathlib import Path

import pytest

pytest.importorskip("fastapi")
from fastapi.testclient import TestClient  # noqa: E402

from coverage_assistant.answer import AnswerResult  # noqa: E402
from coverage_assistant.api import create_app  # noqa: E402
from coverage_assistant.chunking import chunk_all  # noqa: E402
from coverage_assistant.ingest import load_raw  # noqa: E402
from coverage_assistant.retrieval import BM25Retriever  # noqa: E402
from coverage_assistant.schemas import Answer, Citation  # noqa: E402

CHUNKS = chunk_all(load_raw(Path(__file__).parent / "fixtures" / "ncd"))


def fake_answer(question, hits):
    c = hits[0].chunk
    return AnswerResult(
        answer=Answer(supported=True, answer="Yes.", conditions=["If X."],
                      citations=[Citation(chunk_id=c.chunk_id, quote=c.text[:30])]),
        request_id="abc", model="claude-opus-5-5", served_by="claude-opus-5-5", prompt_version="answer-v2",
        chunk_ids=[h.chunk.chunk_id for h in hits], attempts=1, problems=[], refused=False, downgraded=False,
        latency_ms=12, cost_usd=0.03)


def client(answer_fn=fake_answer):
    return TestClient(create_app(retriever=BM25Retriever(CHUNKS), chunks=CHUNKS, answer_fn=answer_fn))


def test_health_and_page():
    with client() as c:
        assert c.get("/health").json() == {"status": "ok", "chunks": len(CHUNKS), "retriever": "custom"}
        assert "Coverage Policy Assistant" in c.get("/").text


def test_search_returns_ranked_chunks():
    with client() as c:
        hits = c.post("/search", json={"question": "acupuncture for low back pain", "k": 3}).json()
        assert 1 <= len(hits) <= 3 and {"chunk_id", "ncd_id", "title", "text"} <= set(hits[0])


def test_ask_returns_answer_with_cited_ncd():
    with client() as c:
        d = c.post("/ask", json={"question": "acupuncture for low back pain"}).json()
        assert d["supported"] and d["conditions"] == ["If X."]
        assert d["citations"][0]["ncd_id"] and d["citations"][0]["chunk_id"] in d["context_chunk_ids"]


def test_bad_input_is_rejected():
    with client() as c:
        assert c.post("/ask", json={"question": "x"}).status_code == 422
        assert c.post("/ask", json={"question": "acupuncture", "k": 50}).status_code == 422


def test_missing_credentials_is_a_503_with_a_hint():
    class AuthenticationError(Exception):
        pass

    def no_key(question, hits):
        raise AuthenticationError("no api_key")

    with client(no_key) as c:
        r = c.post("/ask", json={"question": "acupuncture for low back pain"})
        assert r.status_code == 503 and "ANTHROPIC_API_KEY" in r.json()["detail"]
