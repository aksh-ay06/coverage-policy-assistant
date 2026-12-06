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

> Status: **v1 in progress.** Ingestion, chunking, BM25 / dense / hybrid retrieval, citation
> validation and the retrieval eval work. The LLM answering step is next.

## Results so far

Retrieval, scored by NCD, over 345 NCDs (1,040 chunks), 33 answerable questions (25 in plain
wording). Embeddings come from small local CPU models, with no API cost. Hybrid combines BM25
and embedding results by rank, using reciprocal rank fusion (RRF, k=60).

| Retriever | Plain R@5 | Plain MRR | Policy R@5 | Redirect R@5 | All R@5 | All MRR | p50 query |
|---|---|---|---|---|---|---|---|
| BM25 (baseline) | 0.76 | 0.60 | 1.00 | 0.33 | 0.82 | 0.68 | 2 ms |
| Dense, bge-small-en-v1.5 | 0.90 | **0.80** | 0.94 | 1.00 | 0.91 | **0.85** | |
| Dense, all-MiniLM-L6-v2 | 0.92 | 0.78 | 1.00 | 1.00 | 0.94 | 0.82 | |
| **Hybrid, BM25 + bge-small** | **0.96** | 0.72 | 1.00 | 1.00 | **0.97** | 0.77 | 37 ms |
| Hybrid, BM25 + MiniLM | **0.96** | 0.73 | 1.00 | 1.00 | **0.97** | 0.78 | |

Result files: [`evals/results/`](evals/results/). R@5 = recall@5. Latency is per query on a
laptop CPU, with the embedding index cached. p50 is measured for BM25 and hybrid bge-small only.

What the numbers say:

- **Hybrid fixes all 6 of BM25's plain-language misses**: CPAP ("breathing machine"),
  depression screening, hepatitis C, PrEP ("the pill that prevents HIV") and both redirect cases.
- **It breaks one question BM25 got right.** For "replace my heart valve through a tube instead
  of open-heart surgery", BM25 ranked TAVR first, but the embedding model didn't have it in its
  top 50. RRF rewards chunks that both retrievers agree on, so a confident hit from one retriever
  alone (1/61) loses to chunks both rank moderately. Weighted RRF or a reranker are the
  candidate fixes; the eval decides.
- **Hybrid has higher recall but lower MRR than dense alone.** Mixing in BM25 drops some
  correct answers from rank 1 to rank 2–3. The answering step reads the top 5, so recall@5
  matters more here, but a reranker could recover the ranking.
- **The two embedding models tie.** They differ by one question out of 25 (4 points), which this
  eval is too small to call. That's the next reason to grow the eval set.
- **A prediction I got wrong:** I expected the redirect policies (short notes pointing to a
  manual or regulation) to need a separate fix. Embeddings matched them on the title alone,
  for example "diabetes classes" to "Diabetes Outpatient Self-Management Training".

The first BM25 run on 8 policy-worded questions scored a perfect 1.00
([n8](evals/results/2026-12-05-bm25-full-n8.json)), which is why the plain-language set exists.

## Quickstart

```bash
uv sync --extra hybrid        # BM25 alone only needs `uv sync`
uv run coverage ingest          # download all NCDs from api.coverage.cms.gov (~2 min, cached)
uv run coverage chunk           # build data/processed/chunks.jsonl
uv run coverage search "What AHI is required for CPAP coverage?"
uv run coverage search "Will Medicare pay for a breathing machine?" --retriever hybrid
```

## Tests and evals

```bash
uv run pytest                                              # deterministic tests: parsing, chunking, ranking, citation checks
uv run python evals/run_retrieval_eval.py                  # BM25 on the full corpus; saves evals/results/<date>-bm25-full-n<N>.json
uv run python evals/run_retrieval_eval.py --retriever hybrid --model BAAI/bge-small-en-v1.5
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
  retrieval.py   BM25 (written from scratch), dense, and RRF hybrid retrievers, all with the same search(query, k)
  embeddings.py  local sentence-transformers embedder and an embedding cache keyed by the chunk texts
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
- [x] Hybrid retrieval (BM25 + embeddings, RRF): plain-language recall@5 rises from 0.76 to 0.96
- [ ] Fix the RRF failure on TAVR (weighted RRF or a reranker), and recover MRR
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
