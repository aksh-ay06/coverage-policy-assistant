"""Context assembly: turn a retriever's ranking into the chunks the answering model actually reads.

Why this exists: the first answer eval (2026-12-05, n=40) wrongly refused 4 answerable questions.
In 2 of them (q018, q021) the right NCD was retrieved, but only its background section
(item_service_description). The coverage rules live in indications_limitations, which ranked lower
and fell outside the top k, so the model correctly said the excerpts gave no criteria.

Rule ("rules expansion"): take the top-k chunks. For every NCD among them that has no
indications_limitations chunk in the context yet, add one: the best-ranked rules chunk of that NCD
in the retriever's pool, or, if none ranked, the NCD's first rules chunk. At most one chunk per NCD
is added, so the context is at most 2k chunks.
"""

from __future__ import annotations

from .retrieval import Hit
from .schemas import Chunk

RULES_SECTION = "indications_limitations"
MODES = ("top-k", "rules")


def rules_index(chunks: list[Chunk]) -> dict[str, list[Chunk]]:
    """NCD id -> its indications_limitations chunks, in document order."""
    out: dict[str, list[Chunk]] = {}
    for c in chunks:
        if c.section == RULES_SECTION:
            out.setdefault(c.ncd_id, []).append(c)
    return out


def expand_with_rules(top: list[Hit], pool: list[Hit], rules: dict[str, list[Chunk]]) -> list[Hit]:
    """Add one rules chunk for each NCD in `top` that lacks one. Added hits get score 0.0 (not ranked)."""
    context = list(top)
    have = {h.chunk.chunk_id for h in context}
    covered = {h.chunk.ncd_id for h in context if h.chunk.section == RULES_SECTION}
    for ncd in dict.fromkeys(h.chunk.ncd_id for h in top):  # rank order, de-duplicated
        if ncd in covered or ncd not in rules:
            continue
        ranked = next((h.chunk for h in pool if h.chunk.ncd_id == ncd and h.chunk.section == RULES_SECTION and h.chunk.chunk_id not in have), None)
        add = ranked or rules[ncd][0]
        if add.chunk_id not in have:
            context.append(Hit(add, 0.0))
            have.add(add.chunk_id)
            covered.add(ncd)
    return context


def build_context(retriever, query: str, k: int, mode: str = "rules", rules: dict[str, list[Chunk]] | None = None, pool: int = 50) -> list[Hit]:
    """The chunks the model sees. mode 'top-k' is the old behaviour; 'rules' adds rules sections."""
    if mode == "top-k":
        return retriever.search(query, k)
    if mode != "rules":
        raise ValueError(f"unknown context mode: {mode}")
    if rules is None:
        raise ValueError("rules mode needs rules_index(chunks)")
    ranked = retriever.search(query, max(pool, k))
    return expand_with_rules(ranked[:k], ranked, rules)
