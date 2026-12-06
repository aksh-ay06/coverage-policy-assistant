"""Turn cleaned NCD documents into section-aware chunks."""

from __future__ import annotations

import json
import re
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


ENTRY_MODES = ("none", "reference", "bullets")
_REFERENCE_HEADER = re.compile(r"(^|\n)Item\s*\nCoverage\s*(\n|$)")


def reference_entries(text: str) -> list[str]:
    """Entries of an 'Item / Coverage' reference table (the DME reference list, NCD 280.1).

    Each entry is a blank-line-separated paragraph: the item name, then its coverage line(s).
    Returns [] when the text has no such header.
    """
    m = _REFERENCE_HEADER.search(text)
    if not m:
        return []
    paras = [p.strip() for p in text[m.end():].split("\n\n") if p.strip()]
    return [p for p in paras if "\n" in p]  # a name line plus at least one coverage line


_POINTER = re.compile(r"\(See ([^,§.)]+)[.)]*")


def resolve_pointers(entries: list[str]) -> list[str]:
    """Append the target row to rows whose only coverage line is a pointer to another row of the
    same table, e.g. 'Hydraulic Lifts / (See Patient Lifts.)'. On its own such a row has no
    coverage text, so retrieving it (or citing it) can't answer the question. Pointers to other
    NCDs ('See §280.8') are left as they are. Both parts stay verbatim NCD text."""
    by_name = {e.split("\n", 1)[0].strip().lower(): e for e in entries}
    out = []
    for e in entries:
        name, _, rest = e.partition("\n")
        m = _POINTER.fullmatch(rest.strip())
        target = by_name.get(m.group(1).strip().lower()) if m else None
        out.append(f"{e}\n\n{target}" if target and target != e else e)
    return out


def bullet_entries(text: str, min_run: int = 6, max_len: int = 200) -> list[str]:
    """One entry per bullet in runs of at least `min_run` short bullets, each prefixed with the
    sentence that introduces the list and any short sub-heading just above the bullet."""
    lines = [ln.strip() for ln in text.split("\n") if ln.strip()]
    out: list[str] = []
    i = 0
    while i < len(lines):
        if not lines[i].startswith("- "):
            i += 1
            continue
        j = i
        while j < len(lines) and (lines[j].startswith("- ") or len(lines[j]) < 40):
            j += 1  # a run of bullets, allowing short sub-headings such as "Monthly" between them
        bullets = [k for k in range(i, j) if lines[k].startswith("- ")]
        if len(bullets) >= min_run and all(len(lines[k]) <= max_len for k in bullets):
            lead = next((lines[k] for k in range(i - 1, -1, -1) if len(lines[k]) >= 40), "")
            for k in bullets:
                head = next((lines[h] for h in range(k - 1, i - 2, -1) if h >= 0 and not lines[h].startswith("- ") and len(lines[h]) < 40), "")
                out.append("\n".join(x for x in (lead[:400], head, lines[k]) if x))
        i = j
    return out


def chunk_document(doc: dict, max_chars: int = 1500, entries: str = "reference") -> list[Chunk]:
    """Section chunks, plus (in rules sections) one extra chunk per list entry.

    entries: 'none' = section chunks only; 'reference' = also one chunk per row of an
    Item/Coverage reference table; 'bullets' = 'reference' plus one chunk per bullet in long
    lists of short bullets. Entry chunks come after the section chunks, so a section's
    opening chunk is still its first, and their ids end in -entry-N.
    """
    if entries not in ENTRY_MODES:
        raise ValueError(f"unknown entries mode: {entries}")
    ncd_id = str(doc["document_display_id"])
    chunks: list[Chunk] = []

    def make(chunk_id: str, section: str, text: str) -> Chunk:
        return Chunk(
            chunk_id=chunk_id,
            ncd_id=ncd_id,
            document_id=int(doc["document_id"]),
            document_version=int(doc["document_version"]),
            title=doc["title"],
            section=section,
            effective_date=doc.get("effective_date"),
            text=text,
        )

    for section in TEXT_FIELDS:
        text = clean_html(doc.get(section))
        for i, piece in enumerate(split_paragraphs(text, max_chars)):
            chunks.append(make(f"NCD-{ncd_id}#{section}-{i}", section, piece))
        if section != "indications_limitations" or entries == "none":
            continue
        found = resolve_pointers(reference_entries(text))
        if not found and entries == "bullets":
            found = bullet_entries(text)
        for j, entry in enumerate(found):
            chunks.append(make(f"NCD-{ncd_id}#{section}-entry-{j}", section, entry[:max_chars]))
    return chunks


def chunk_all(docs: Iterable[dict], max_chars: int = 1500, entries: str = "reference") -> list[Chunk]:
    return [c for d in docs for c in chunk_document(d, max_chars, entries)]


def write_chunks(chunks: list[Chunk], path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as f:
        for c in chunks:
            f.write(c.model_dump_json() + "\n")


def read_chunks(path: Path) -> list[Chunk]:
    with path.open(encoding="utf-8") as f:
        return [Chunk(**json.loads(line)) for line in f if line.strip()]
