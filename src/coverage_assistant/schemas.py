"""Data shapes shared across ingestion, retrieval, answering and evaluation."""

from __future__ import annotations

from pydantic import BaseModel, Field


class Chunk(BaseModel):
    """One retrievable unit: a paragraph group from one section of one NCD."""

    chunk_id: str
    ncd_id: str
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
    category: str
    phrasing: str = "policy"
    gold_ncd_ids: list[str] = Field(default_factory=list)
    gold_answer_notes: str = ""
    gold_rows: list[str] = Field(default_factory=list)
