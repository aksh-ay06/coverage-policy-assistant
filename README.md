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

Retrieval, scored by NCD, over 345 NCDs (1,040 chunks). Unanswerable questions are excluded here.

| Retriever | Question set | Recall@5 | MRR | n | Run |
|---|---|---|---|---|---|
| BM25 (baseline) | **plain wording** | **0.76** | **0.60** | 25 | [n33](evals/results/2026-12-05-bm25-full-n33.json) |
| BM25 (baseline) | policy wording | 1.00 | 0.94 | 8 | [n33](evals/results/2026-12-05-bm25-full-n33.json) |
| BM25 (baseline) | redirect cases | 0.33 | 0.33 | 3 | [n33](evals/results/2026-12-05-bm25-full-n33.json) |
| BM25 (baseline) | all | 0.82 | 0.68 | 33 | [n33](evals/results/2026-12-05-bm25-full-n33.json) |

The first 8 questions use the policies' own wording, and BM25 scored a perfect 1.00 on them
([first run](evals/results/2026-12-05-bm25-full-n8.json)). Rewording questions the way a
patient or front-desk staffer would ask them drops recall to 0.76. BM25 misses 6 of the 25:

| Question | Wanted | BM25 returned instead |
|---|---|---|
| "I stop breathing when I sleep ... breathing machine?" | CPAP (240.4) | sleep testing, home ventilation, oxygen |
| "...my doctor to check if I'm depressed?" | depression screening (210.9) | digoxin assay, clinical trials |
| "I used drugs with needles ... hepatitis C?" | HCV screening (210.13) | gastric freezing, hepatitis panel |
| "...the pill that prevents HIV?" | PrEP (210.15) | HIV screening, mobility equipment |
| "...classes to manage my diabetes?" | DSMT redirect (40.1) | pancreas transplant, speech therapy |
| "...breathing exercise program for my COPD?" | pulmonary rehab redirect (240.8) | home ventilation, PAD exercise |

The vocabulary gap ("pill" vs. "pre-exposure prophylaxis", "breathing machine" vs. "CPAP") is
what hybrid retrieval is supposed to close. The **redirect** policies are short notes that point
to a manual, a federal regulation or a regional policy, so they contain almost no matching words.
They need a separate fix, not just embeddings.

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

Eval questions are in [`evals/questions.jsonl`](evals/questions.jsonl): 40 questions, 30 of them in plain wording.

- `category`:
  - `answerable`, `conditions`, `multi_ncd`
  - `redirect`: the NCD exists but defers to a manual, a federal regulation or an LCD. The right answer cites the redirect and doesn't invent criteria.
  - `unanswerable`: several are deliberate traps, such as hearing aids pulling in the cochlear-implant policy, or dental cleanings pulling in the dental exam before kidney transplant.
- `phrasing`: `policy` (uses the NCD's own terms) or `plain` (how a patient or staffer would ask).

Every label was checked against the NCD text, and `gold_answer_notes` cites the section.
Unanswerable questions are skipped by the retrieval eval; the refusal eval will score them.
With `--fixture`, the eval only scores questions whose gold policies are among the 6 fixture NCDs.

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
- [x] Add 30 plain-language questions (25 answerable or redirect, 5 unanswerable traps). The BM25 baseline drops to recall@5 0.76.
- [ ] Grow the eval set to 60–100 questions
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
