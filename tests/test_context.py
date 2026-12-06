"""Rules expansion: every NCD in the context should bring its coverage-rules section."""

from coverage_assistant.context import build_context, expand_with_rules, rules_index
from coverage_assistant.retrieval import Hit
from coverage_assistant.schemas import Chunk


def chunk(ncd: str, section: str, i: int = 0) -> Chunk:
    return Chunk(
        chunk_id=f"NCD-{ncd}#{section}-{i}", ncd_id=ncd, document_id=1, document_version=1,
        title=f"NCD {ncd}", section=section, effective_date=None, text=f"{ncd} {section} {i}",
    )


BG_A = chunk("A", "item_service_description")
RULES_A0, RULES_A1 = chunk("A", "indications_limitations", 0), chunk("A", "indications_limitations", 1)
RULES_B0 = chunk("B", "indications_limitations", 0)
BG_C = chunk("C", "item_service_description")  # C has no rules section at all
ALL = [BG_A, RULES_A0, RULES_A1, RULES_B0, BG_C]


class ListRetriever:
    def __init__(self, ranking):
        self.ranking = ranking

    def search(self, query, k=5):
        return [Hit(c, 1.0 / (i + 1)) for i, c in enumerate(self.ranking[:k])]


def ids(hits):
    return [h.chunk.chunk_id for h in hits]


def test_background_only_ncd_gets_its_best_ranked_rules_chunk():
    # A's background is in the top 2; A's second rules chunk ranks above its first in the pool.
    r = ListRetriever([BG_A, RULES_B0, RULES_A1, RULES_A0])
    ctx = build_context(r, "q", k=2, mode="rules", rules=rules_index(ALL))
    # It also gets its opening rules chunk (A0), which holds the covered indications.
    assert ids(ctx) == [BG_A.chunk_id, RULES_B0.chunk_id, RULES_A1.chunk_id, RULES_A0.chunk_id]


def test_unranked_rules_fall_back_to_first_rules_chunk():
    ctx = expand_with_rules([Hit(BG_A, 1.0)], pool=[Hit(BG_A, 1.0)], rules=rules_index(ALL))
    assert ids(ctx) == [BG_A.chunk_id, RULES_A0.chunk_id]


def test_nothing_added_when_rules_already_present_or_missing():
    top = [Hit(RULES_A0, 1.0), Hit(BG_A, 0.9), Hit(BG_C, 0.8)]
    assert ids(expand_with_rules(top, top, rules_index(ALL))) == ids(top)


def test_top_k_mode_is_unchanged_retrieval():
    r = ListRetriever([BG_A, RULES_B0, RULES_A0])
    assert ids(build_context(r, "q", k=2, mode="top-k")) == [BG_A.chunk_id, RULES_B0.chunk_id]


def test_opening_rules_chunk_added_when_ncd_has_only_a_later_one():
    # The CPAP case (q011): a later rules chunk is in the context, the opening one with the criteria isn't.
    top = [Hit(RULES_A1, 1.0)]
    assert ids(expand_with_rules(top, top, rules_index(ALL))) == [RULES_A1.chunk_id, RULES_A0.chunk_id]


def test_context_is_at_most_3k():
    r = ListRetriever([BG_A, BG_C, RULES_B0, RULES_A1, RULES_A0])
    ctx = build_context(r, "q", k=3, mode="rules", rules=rules_index(ALL))
    assert len(ctx) <= 9 and len({h.chunk.chunk_id for h in ctx}) == len(ctx)
