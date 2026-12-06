from pathlib import Path

from coverage_assistant.chunking import chunk_document, split_paragraphs
from coverage_assistant.ingest import load_raw

FIXTURES = Path(__file__).parent / "fixtures" / "ncd"


def test_pieces_respect_max_chars():
    text = "\n\n".join(["word " * 50] * 10)
    pieces = split_paragraphs(text, max_chars=400)
    assert all(len(p) <= 400 for p in pieces)
    assert len(pieces) > 1


def test_oversized_paragraph_is_split_not_dropped():
    text = "x" * 1000
    pieces = split_paragraphs(text, max_chars=300)
    assert "".join(pieces) == text


def test_fixture_chunks_carry_citation_metadata():
    docs = {d["document_display_id"]: d for d in load_raw(FIXTURES)}
    chunks = chunk_document(docs["30.3.3"])
    assert chunks, "expected chunks for NCD 30.3.3"
    for c in chunks:
        assert c.ncd_id == "30.3.3"
        assert c.chunk_id.startswith("NCD-30.3.3#")
        assert c.section in {"item_service_description", "indications_limitations", "other_text"}
    joined = " ".join(c.text for c in chunks)
    assert "Up to 12 visits in 90 days" in joined


def test_chunk_ids_are_unique():
    chunks = [c for d in load_raw(FIXTURES) for c in chunk_document(d, max_chars=500)]
    ids = [c.chunk_id for c in chunks]
    assert len(ids) == len(set(ids))
