from pathlib import Path

import pytest

from coverage_assistant.answer import validate_citations
from coverage_assistant.chunking import chunk_all
from coverage_assistant.ingest import load_raw
from coverage_assistant.retrieval import BM25Retriever, tokenize
from coverage_assistant.schemas import Answer, Citation

FIXTURES = Path(__file__).parent / "fixtures" / "ncd"


@pytest.fixture(scope="module")
def retriever():
    return BM25Retriever(chunk_all(load_raw(FIXTURES)))


def test_tokenize_keeps_ncd_style_ids_and_drops_stopwords():
    assert tokenize("Is NCD 240.4.1 covered for the patient?") == ["ncd", "240.4.1", "covered", "patient"]


def test_cpap_question_retrieves_cpap_ncd_first(retriever):
    hits = retriever.search("What AHI is required for CPAP coverage?", k=3)
    assert hits[0].chunk.ncd_id == "240.4"


def test_no_overlap_returns_nothing(retriever):
    assert retriever.search("zzzz qqqq", k=5) == []


def test_valid_citation_passes(retriever):
    hits = retriever.search("acupuncture chronic low back pain visits", k=5)
    target = next(h for h in hits if "Up to 12 visits in 90 days" in h.chunk.text)
    ans = Answer(
        supported=True,
        answer="Up to 12 visits in 90 days.",
        citations=[Citation(chunk_id=target.chunk.chunk_id, quote="Up to 12 visits in 90 days are covered")],
    )
    assert validate_citations(ans, hits) == []


def test_fabricated_quote_is_caught(retriever):
    hits = retriever.search("acupuncture chronic low back pain visits", k=5)
    ans = Answer(
        supported=True,
        answer="Unlimited visits.",
        citations=[Citation(chunk_id=hits[0].chunk.chunk_id, quote="unlimited acupuncture visits are covered")],
    )
    assert any("not found verbatim" in p for p in validate_citations(ans, hits))


def test_citation_outside_context_is_caught(retriever):
    hits = retriever.search("CPAP", k=2)
    ans = Answer(supported=True, answer="x", citations=[Citation(chunk_id="NCD-999#other_text-0", quote="x")])
    assert any("not in retrieved context" in p for p in validate_citations(ans, hits))


def test_supported_answer_without_citations_is_caught():
    assert validate_citations(Answer(supported=True, answer="Yes."), []) == ["supported answer has no citations"]


def test_refusal_needs_no_citations():
    assert validate_citations(Answer(supported=False, answer="Not addressed by NCDs."), []) == []


def test_tokenizer_strips_plurals_only():
    from coverage_assistant.retrieval import tokenize

    assert tokenize("Humidifiers and Patient Lifts") == ["humidifier", "patient", "lift"]
    assert tokenize("therapies class 240.4") == ["therapy", "class", "240.4"]  # -ies -> -y; "ss" and numbers untouched
    assert tokenize("glasses") == tokenize("Glasses")  # crude ("glasse"), but query and documents stem alike
    assert tokenize("Lifts", stem=False) == ["lifts"]
