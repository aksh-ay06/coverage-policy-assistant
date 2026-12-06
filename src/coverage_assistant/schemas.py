"""Data shapes shared across ingestion, retrieval, answering and evaluation."""

from __future__ import annotations

from pydantic import BaseModel, Field


class Chunk(BaseModel):
    """One retrievable unit: a paragraph group from one section of one NCD."""

    chunk_id: str  # e.g. "NCD-30.3.3#indications_limitations-0"
    ncd_id: str  # CMS display ID, e.g. "30.3.3"
    document_id: int
    document_version: int
    title: str
    section: str
    effective_date: str | None = None
    text: str


class Citation(BaseModel):
    chunk_id: str
    quote: str = Field(description="Verbatim span from the chunk that supports the claim.")


class Answer(BaseModel):
    """Structured output the answering step must return."""

    supported: bool = Field(description="False if the retrieved policy text does not answer the question.")
    answer: str
    conditions: list[str] = Field(default_factory=list)
    citations: list[Citation] = Field(default_factory=list)


class EvalQuestion(BaseModel):
    id: str
    question: str
    # answerable | conditions | multi_ncd | redirect (NCD exists but defers to a manual/CFR/LCD) | unanswerable
    category: str
    # policy = uses the NCD's own terms; plain = how a patient or front-desk staffer would ask it
    phrasing: str = "policy"
    gold_ncd_ids: list[str] = Field(default_factory=list)  # empty for unanswerable
    gold_answer_notes: str = ""
    # For questions answered by one row of a reference list (the DME list, 280.1): the row's item
    # name, exactly as it appears on the row's first line. Scored at row level, not NCD level.
    gold_rows: list[str] = Field(default_factory=list)
