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


# --- list entries -------------------------------------------------------------------------

from coverage_assistant.chunking import bullet_entries, chunk_document, reference_entries, resolve_pointers  # noqa: E402

REFERENCE = (
    "Durable Medical Equipment Reference List\n\nItem\nCoverage\n\n"
    "Grab Bars\nDeny - self-help device; not primarily medical in nature.\n\n"
    "Percussors\nCovered for mobilizing respiratory tract secretions.\n\n"
    "Bed Side Rails\n(See Hospital Beds.)"
)
BULLETS = (
    "Do not pay for the following tests because they are outmoded and of little clinical value:\n"
    + "\n".join(f"- Test number {i}," for i in range(7))
)


def test_reference_entries_one_per_item():
    entries = reference_entries(REFERENCE)
    assert entries[1] == "Percussors\nCovered for mobilizing respiratory tract secretions."
    assert len(entries) == 3


def test_reference_entries_need_the_item_coverage_header():
    assert reference_entries("Grab Bars\nDeny - self-help device.") == []


def test_bullet_entries_carry_the_lead_in_sentence():
    entries = bullet_entries(BULLETS)
    assert len(entries) == 7
    assert entries[0].startswith("Do not pay for the following tests") and entries[0].endswith("- Test number 0,")


def test_short_bullet_runs_are_left_alone():
    assert bullet_entries("Intro sentence that is long enough to be a lead-in:\n- a\n- b\n- c") == []


def _doc(rules: str) -> dict:
    return {"document_display_id": "280.1", "document_id": 1, "document_version": 1, "title": "DME List",
            "effective_date": None, "indications_limitations": rules}


def test_entry_chunks_follow_section_chunks_and_quotes_stay_verbatim():
    chunks = chunk_document(_doc(REFERENCE), entries="reference")
    rules = [c for c in chunks if c.section == "indications_limitations"]
    assert rules[0].chunk_id.endswith("indications_limitations-0")  # opening chunk is still first
    entry = next(c for c in rules if "Percussors" in c.text and "-entry-" in c.chunk_id)
    assert entry.text in REFERENCE  # entries are verbatim spans of the policy text


def test_entries_none_keeps_the_old_chunking():
    assert all("-entry-" not in c.chunk_id for c in chunk_document(_doc(REFERENCE), entries="none"))


def test_pointer_rows_get_their_target_row():
    rows = [
        "Hydraulic Lifts\n(See Patient Lifts.)",
        "Patient Lifts\nCovered if periodic movement is necessary.",
        "Bead Beds\n(See §280.8.)",
    ]
    out = resolve_pointers(rows)
    assert out[0] == "Hydraulic Lifts\n(See Patient Lifts.)\n\nPatient Lifts\nCovered if periodic movement is necessary."
    assert out[1] == rows[1]
    assert out[2] == rows[2]  # pointer to another NCD: unchanged
