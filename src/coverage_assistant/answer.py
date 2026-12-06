"""Answering step and citation validation.

`validate_citations` is deterministic and tested. `answer_question` is yours to build: choose the
provider and model, write the prompt (version it in prompts/), and record the choice in DECISIONS.md.
"""

from __future__ import annotations

import re

from .retrieval import Hit
from .schemas import Answer

PROMPT_VERSION = "unset"


def _norm(s: str) -> str:
    return re.sub(r"\s+", " ", s).strip().lower()


def validate_citations(answer: Answer, hits: list[Hit]) -> list[str]:
    """Return a list of problems. Empty means every citation quotes text that exists in a retrieved chunk."""
    by_id = {h.chunk.chunk_id: _norm(h.chunk.text) for h in hits}
    problems: list[str] = []
    if answer.supported and not answer.citations:
        problems.append("supported answer has no citations")
    for c in answer.citations:
        if c.chunk_id not in by_id:
            problems.append(f"cites chunk not in retrieved context: {c.chunk_id}")
        elif _norm(c.quote) not in by_id[c.chunk_id]:
            problems.append(f"quote not found verbatim in {c.chunk_id}")
    return problems


def answer_question(question: str, hits: list[Hit]) -> Answer:  # pragma: no cover - to be implemented
    """TODO(you): call the LLM with the retrieved chunks and parse the result into `Answer`.

    Requirements from PROJECT_PLAN.md:
      - answer only from the retrieved chunks; set supported=False otherwise
      - every claim gets a Citation with a verbatim quote
      - run validate_citations() and refuse (or retry once) if it returns problems
      - log request id, model, PROMPT_VERSION, chunk ids, latency, tokens, cost to logs/requests.jsonl
    """
    raise NotImplementedError("Answering step not built yet. See DECISIONS.md TODOs.")
