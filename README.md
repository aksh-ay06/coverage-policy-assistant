# Coverage Policy Assistant

Answers Medicare coverage questions from the **345 National Coverage Determinations (NCDs)**
published by CMS. Every answer comes with verbatim citations to the NCD section it relies on.
When the policy doesn't answer the question, the assistant says so instead of guessing.

**User:** a claims or utilization-management reviewer, or a provider's billing staff member,
checking national coverage before deciding on a claim or a prior-authorization request.
**Input:** a coverage question. **Output:** an answer, the conditions and limits that apply,
and citations such as `NCD 30.3.3 §B`. If the NCDs don't answer the question, the output is a
refusal instead.

Why this project exists, with links to the payer job postings it targets: [PROJECT_PLAN.md](PROJECT_PLAN.md).
Why it's built this way: [DECISIONS.md](DECISIONS.md).

> Status: **v1 in progress.** Ingestion, chunking, the BM25 baseline, citation validation and
> the retrieval eval work. The LLM answering step is next.

## Results so far

| Retriever | Corpus | Recall@5 | MRR | Questions | Run |
|---|---|---|---|---|---|
| BM25 (baseline) | 345 NCDs, 1,040 chunks | 1.00 | 0.94 | 8 seed | [2026-12-05](evals/results/2026-12-05-bm25-full.json) |

The seed questions use the policies' own wording, so BM25 looks perfect on them. That is
misleading. The same baseline fails when the question is worded the way a person would ask it:

```
"Will Medicare pay for a breathing machine for snoring at night?"
  -> top 3: islet cell transplant, dialysis water purification, ultrasonic surgery   (CPAP NCD 240.4 not found)
```

Closing that gap is the point of the hybrid-retrieval step. It only counts once a larger eval set measures it.

## Quickstart

```bash
uv sync
uv run coverage ingest          # download all NCDs from api.coverage.cms.gov (~2 min, cached)
uv run coverage chunk           # build data/processed/chunks.jsonl
uv run coverage search "What AHI is required for CPAP coverage?"
```

## Tests and evals

```bash
uv run pytest                                              # deterministic tests: parsing, chunking, ranking, citation checks
uv run python evals/run_retrieval_eval.py                  # retrieval eval on the full corpus; saves evals/results/<date>-bm25-full.json
uv run python evals/run_retrieval_eval.py --fixture --no-save   # what CI runs (6 committed NCDs, no network)
```

Eval questions are in [`evals/questions.jsonl`](evals/questions.jsonl). Categories: `answerable`,
`conditions`, `multi_ncd`, `unanswerable`. Unanswerable questions are skipped by the retrieval
eval; the refusal eval will score them.

## Layout

```
src/coverage_assistant/
  ingest.py      CMS API client, HTML cleaning (fields arrive double-escaped)
  chunking.py    section-aware chunks with NCD ID, version, section, effective date
  retrieval.py   BM25 baseline written from scratch; later retrievers share the same interface
  answer.py      citation validation (done) and the answering step (TODO)
  schemas.py     Chunk, Answer, Citation, EvalQuestion
  cli.py         `coverage ingest | chunk | search`
evals/           question set, retrieval eval runner, dated results
tests/           pytest, plus fixtures/ncd (6 real NCDs for offline tests and CI)
```

## Roadmap (v1)

- [x] Ingest the 345 NCDs, chunk by section
- [x] BM25 baseline and retrieval eval (Recall@k, MRR)
- [x] Citation validator: each quote must appear verbatim in a retrieved chunk
- [ ] Grow the eval set to 60–100 questions, with about 30% in plain, non-policy wording and about 20% unanswerable
- [ ] Answering step: structured output, prompt versioning, JSONL request log (latency, tokens, cost)
- [ ] Refusal eval: precision and recall on the unanswerable questions
- [ ] Hybrid retrieval (BM25 + embeddings, combined with reciprocal rank fusion), kept only if the eval improves
- [ ] Faithfulness judge (an LLM grading answers), checked against hand labels
- [ ] FastAPI + Docker, and a demo GIF

## Limitations

- NCDs only. Local Coverage Determinations (LCDs) and commercial-payer policies are out of scope for v1.
- NCDs come as structured JSON, which is cleaner than the PDFs real payers publish, so v1
  measures retrieval and grounding, not document parsing.
- This is a reviewer aid that produces a cited draft. It doesn't make coverage decisions and isn't medical or legal advice.

## Data

US government data from the [CMS Medicare Coverage Database](https://www.cms.gov/medicare-coverage-database/)
through its public [Coverage API](https://api.coverage.cms.gov/). The AMA-copyrighted
`ama_statement` field and CPT descriptors are not ingested.
