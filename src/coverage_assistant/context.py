"""Context assembly: turn a retriever's ranking into the chunks the answering model actually reads.

Why this exists: the first answer eval (2026-12-05, n=40) wrongly refused 4 answerable questions.
In 2 of them (q018, q021) the right NCD was retrieved, but only its background section
(item_service_description). The coverage rules live in indications_limitations, which ranked lower
and fell outside the top k, so the model correctly said the excerpts gave no criteria.

Rule ("rules expansion"), for every NCD among the top-k chunks:
  1. If none of its indications_limitations chunks is in the context, add its best-ranked one from
     the retriever's pool (if any ranked).
  2. Always make sure its opening rules chunk (indications_limitations-0) is in the context. The
     rules section opens with the covered indications in 249 of 342 NCDs.
At most two chunks per NCD are added, so the context is at most 3k chunks.

Step 2 was added after the reranker eval (2026-12-06): for CPAP (q011) the reranker kept two late
rules chunks about research-study requirements and dropped the opening one with the coverage
criteria. Step 1 alone didn't help, because the NCD already had "a" rules chunk.
"""

from __future__ import annotations

from .retrieval import Hit
from .schemas import Chunk

RULES_SECTION = "indications_limitations"
MODES = ("top-k", "rules")
# At most this many list-row chunks (chunk ids with "-entry-") per NCD in the top k. The DME
# reference list has 131 rows; uncapped, its rows crowded other NCDs out (q013, hospital bed).
# Sweep on 51 training questions: caps 3 and 2 fix q013 for hybrid only, 1 fixes it for both.
DEFAULT_MAX_ENTRIES = 1


def is_entry(c: Chunk) -> bool:
    return "-entry-" in c.chunk_id


def select_top(ranked: list[Hit], k: int, max_entries_per_ncd: int | None = DEFAULT_MAX_ENTRIES) -> list[Hit]:
    """First k hits of a ranking, skipping list-row chunks beyond the per-NCD cap (None = no cap)."""
    if max_entries_per_ncd is None:
        return ranked[:k]
    out: list[Hit] = []
    rows: dict[str, int] = {}
    for h in ranked:
        if is_entry(h.chunk):
            if rows.get(h.chunk.ncd_id, 0) >= max_entries_per_ncd:
                continue
            rows[h.chunk.ncd_id] = rows.get(h.chunk.ncd_id, 0) + 1
        out.append(h)
        if len(out) == k:
            break
    return out


def rules_index(chunks: list[Chunk]) -> dict[str, list[Chunk]]:
    """NCD id -> its indications_limitations chunks, in document order."""
    out: dict[str, list[Chunk]] = {}
    for c in chunks:
        if c.section == RULES_SECTION:
            out.setdefault(c.ncd_id, []).append(c)
    return out


def expand_with_rules(top: list[Hit], pool: list[Hit], rules: dict[str, list[Chunk]]) -> list[Hit]:
    """Apply the rules-expansion rule above. Added hits get score 0.0 (they weren't ranked into the top k)."""
    context = list(top)
    have = {h.chunk.chunk_id for h in context}
    covered = {h.chunk.ncd_id for h in context if h.chunk.section == RULES_SECTION}

    def add(c: Chunk) -> None:
        if c.chunk_id not in have:
            context.append(Hit(c, 0.0))
            have.add(c.chunk_id)

    list_ncds = {h.chunk.ncd_id for h in top if is_entry(h.chunk)}
    for ncd in dict.fromkeys(h.chunk.ncd_id for h in top):  # rank order, de-duplicated
        if ncd not in rules or ncd in list_ncds:
            continue  # a list NCD's opening chunk is just its first rows, not its criteria
        if ncd not in covered:
            ranked = next((h.chunk for h in pool if h.chunk.ncd_id == ncd and h.chunk.section == RULES_SECTION), None)
            if ranked is not None:
                add(ranked)
        add(rules[ncd][0])
    return context


def build_context(
    retriever,
    query: str,
    k: int,
    mode: str = "rules",
    rules: dict[str, list[Chunk]] | None = None,
    pool: int = 50,
    max_entries_per_ncd: int | None = DEFAULT_MAX_ENTRIES,
) -> list[Hit]:
    """The chunks the model sees. mode 'top-k' is the old behaviour; 'rules' adds rules sections.
    In 'rules' mode the top k is taken with the list-row cap (select_top)."""
    if mode == "top-k":
        return retriever.search(query, k)
    if mode != "rules":
        raise ValueError(f"unknown context mode: {mode}")
    if rules is None:
        raise ValueError("rules mode needs rules_index(chunks)")
    ranked = retriever.search(query, max(pool, k))
    return expand_with_rules(select_top(ranked, k, max_entries_per_ncd), ranked, rules)
