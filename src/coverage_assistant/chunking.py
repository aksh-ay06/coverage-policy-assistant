"""Turn cleaned NCD documents into section-aware chunks."""

from __future__ import annotations

import json
from collections.abc import Iterable
from pathlib import Path

from .ingest import TEXT_FIELDS, clean_html
from .schemas import Chunk


def split_paragraphs(text: str, max_chars: int) -> list[str]:
    """Greedy-pack paragraphs into pieces of at most max_chars.

    A single paragraph longer than max_chars is split on line boundaries, then hard-wrapped.
    """
    paras = [p.strip() for p in text.split("\n\n") if p.strip()]
    pieces: list[str] = []
    buf = ""
    for para in paras:
        for unit in _fit(para, max_chars):
            candidate = f"{buf}\n\n{unit}" if buf else unit
            if len(candidate) <= max_chars:
                buf = candidate
            else:
                pieces.append(buf)
                buf = unit
    if buf:
        pieces.append(buf)
    return pieces


def _fit(para: str, max_chars: int) -> list[str]:
    if len(para) <= max_chars:
        return [para]
    out: list[str] = []
    buf = ""
    for line in para.split("\n"):
        while len(line) > max_chars:
            out.append(line[:max_chars])
            line = line[max_chars:]
        candidate = f"{buf}\n{line}" if buf else line
        if len(candidate) <= max_chars:
            buf = candidate
        else:
            out.append(buf)
            buf = line
    if buf:
        out.append(buf)
    return out


def chunk_document(doc: dict, max_chars: int = 1500) -> list[Chunk]:
    ncd_id = str(doc["document_display_id"])
    chunks: list[Chunk] = []
    for section in TEXT_FIELDS:
        text = clean_html(doc.get(section))
        for i, piece in enumerate(split_paragraphs(text, max_chars)):
            chunks.append(
                Chunk(
                    chunk_id=f"NCD-{ncd_id}#{section}-{i}",
                    ncd_id=ncd_id,
                    document_id=int(doc["document_id"]),
                    document_version=int(doc["document_version"]),
                    title=doc["title"],
                    section=section,
                    effective_date=doc.get("effective_date"),
                    text=piece,
                )
            )
    return chunks


def chunk_all(docs: Iterable[dict], max_chars: int = 1500) -> list[Chunk]:
    return [c for d in docs for c in chunk_document(d, max_chars)]


def write_chunks(chunks: list[Chunk], path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as f:
        for c in chunks:
            f.write(c.model_dump_json() + "\n")


def read_chunks(path: Path) -> list[Chunk]:
    with path.open(encoding="utf-8") as f:
        return [Chunk(**json.loads(line)) for line in f if line.strip()]
