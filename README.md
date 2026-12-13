# Coverage Policy Assistant

Answers Medicare coverage questions from the **345 National Coverage Determinations (NCDs)**
published by CMS. Every answer comes with verbatim citations to the NCD section it relies on.
When the policy doesn't answer the question, the assistant says so instead of guessing.

**User:** a claims or utilization-management reviewer, or a provider's billing staff member,
checking national coverage before deciding on a claim or a prior-authorization request.
**Input:** a coverage question. **Output:** an answer, the conditions and limits that apply,
and citations such as `NCD 30.3.3 §B`. If the NCDs don't answer the question, the output is a
refusal instead.

![Demo: a covered question with conditions and citations, a refusal (hearing aids), and a plain-language PSA question](docs/demo.gif)

*The web demo (`GET /`, see [Web demo](#web-demo-fastapi)): acupuncture limits with quoted citations, a refusal for hearing aids, and a plain-language PSA question. Still frames from live answers by Claude Opus 5.5.*

Why this project exists, with links to the payer job postings it targets: [PROJECT_PLAN.md](PROJECT_PLAN.md).
Why it's built this way: [DECISIONS.md](DECISIONS.md).

> Status: **v1 in progress.** Retrieval, answering and both evals work end to end. On 60 training
> questions (with the reranker), the assistant answers 50 of 51 answerable questions, refuses all 9
> unanswerable ones, and every quote appears word for word in the policy; every fix was designed on
> these questions, so that is a training score. **Held-out sets, each run once: set 1, 27/29
> answered and 7/7 refused; set 2, 28/28 answered and 5/7 refused (both misses are label errors).**
> The default retriever is now hybrid (no reranker): on the same 60 training questions it answers
> 49 of 51 (0.961) and refuses 9/9. The held-out results above used the reranker.

## Results so far

### Answers (end to end)

40 questions (33 answerable, 7 unanswerable), Claude Opus 5.5 at effort medium. Rows 1–3 use
prompt `answer-v1`; row 4 uses `answer-v2`. "Rules expansion" adds the coverage-rules section of every retrieved NCD that
lacks one (see [DECISIONS.md](DECISIONS.md)).

| Context given to the model | Answered (answerable) | Refused (unanswerable) | Quotes verbatim | Cites a gold NCD | Retries | p50 / p95 | Cost per question |
|---|---|---|---|---|---|---|---|
| Top 5 chunks | 0.879 | 1.00 | 1.00 | 1.00 | 0 | 7.5 s / 15.7 s | $0.033 |
| **Top 5 + rules expansion** | **0.939** | 1.00 | 1.00 | 1.00 | 0 | 7.4 s / 15.1 s | $0.034 |
| Reranked top 5 + rules expansion | 0.970 | 0.857 | 1.00 | 1.00 | 0 | 8.3 s / 16.2 s | $0.035 |
| **Reranked + opening rules chunk + prompt `answer-v2`** | **1.00** | **1.00** | 1.00 | 1.00 | 0 | 8.9 s / 14.7 s | $0.037 |
| Same + DME-list row chunks, **60 questions** (adds list-style and lab questions) | 0.941 | 1.00 | 1.00 | 0.979 | 0 | 7.0 s / 15.1 s | $0.035 |
| + list-row cap and BM25 plural stripping, 60 questions | 0.980 | 1.00 | 1.00 | 0.98 | 0 | 7.7 s / 15.8 s | $0.035 |
| **Hybrid, no reranker (default since 2026-12-06) + list pointer rows, 60 questions** | **0.961** | 1.00 | 1.00 | 1.00 | 0 | 6.8 s / 15.1 s | $0.034 |

Result files: [top 5](evals/results/2026-12-05-answer-answer-v1-top-k-claude-opus-5-5-medium-n40.json),
[rules expansion](evals/results/2026-12-05-answer-answer-v1-rules-claude-opus-5-5-medium-n40.json).

### Held-out set (the honest number)

Each set: questions from 30 NCDs sampled with a fixed seed, labels written from the NCD text and
reviewed before the first run, then run once with the default config; nothing was changed because
of it. Set 1: [`evals/heldout.jsonl`](evals/heldout.jsonl) (36 questions). Set 2:
[`evals/heldout-2.jsonl`](evals/heldout-2.jsonl) (35 questions), written after the list-row,
cap and stemming changes.

| | Answered (answerable) | Refused (unanswerable) | Quotes verbatim | Cites a gold NCD | p50 / p95 | Cost per question |
|---|---|---|---|---|---|---|
| Training set (40) | 1.00 | 1.00 | 1.00 | 1.00 | 8.9 s / 14.7 s | $0.037 |
| **Held-out set 1 (36)** | **0.931** | **1.00** | 1.00 | 1.00 | 4.2 s / 15.6 s | $0.028 |
| **Held-out set 2 (35)** | **1.00** | **0.714** | 1.00 | 1.00 | 5.5 s / 13.2 s | $0.029 |

- **Both misses are retrieval misses,** and the model correctly refused. The bedside-commode rule
  is one line in a 16,000-character DME list that no retriever finds. The AFP-test NCD is in the
  hybrid top 5, but the reranker pushes it out.
- **Set 2: every answerable question answered, but 2 of 7 "unanswerable" questions answered,
  and both are label errors, not model errors.** The medical alert button is in the DME
  list ("Telephone Alert Systems: Deny"), which the corpus text search missed; tattoo removal falls
  under the general laser NCD (140.5), which leaves it to the local contractor. The model's
  answers are grounded and correct. The score stays as recorded, because the labels were frozen.
- **Set 1: the reranker didn't generalise.** Held-out retrieval: hybrid recall@5 0.966 / MRR 0.899,
  hybrid + rerank 0.931 / 0.871. Its training-set gain (MRR 0.77 → 0.91) was mostly fitted to the
  questions it was chosen to fix. Details and next steps in [DECISIONS.md](DECISIONS.md).

### Retrieval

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
| **Hybrid + cross-encoder rerank (top 20)** | **1.00** | **0.88** | 1.00 | 1.00 | **1.00** | **0.91** | 1.8 s |

Result files: [`evals/results/`](evals/results/). R@5 = recall@5. Latency is per query on a
laptop CPU, with the embedding index cached. p50 is measured for BM25 and hybrid bge-small only.

The first BM25 run on 8 policy-worded questions scored a perfect 1.00
([n8](evals/results/2026-12-05-bm25-full-n8.json)), which is why the plain-language set exists.

## Quickstart

```bash
uv sync --extra hybrid        # BM25 alone only needs `uv sync`
uv run coverage ingest          # download all NCDs from api.coverage.cms.gov (~2 min, cached)
uv run coverage chunk           # build data/processed/chunks.jsonl
uv run coverage search "What AHI is required for CPAP coverage?"
uv run coverage search "Will Medicare pay for a breathing machine?" --retriever hybrid

# answering needs the llm extra and Anthropic credentials (ant auth login, or set ANTHROPIC_API_KEY)
uv sync --extra hybrid --extra llm
uv run coverage ask "Will Medicare pay for a breathing machine?"   # hybrid (default; --retriever rerank to compare), rules expansion, answer-v2
```

To run through the [LLM gateway](https://github.com/aksh-ay06/llm-gateway) (failover between
upstreams, caching, a daily budget, a trace and cost record per call), set two variables. No code
change; unset them to call the API directly again.

```bash
ANTHROPIC_BASE_URL=http://localhost:8080     # the gateway
ANTHROPIC_API_KEY=<gateway key for coverage-assistant>       # for eval runs: the coverage-assistant-evals key (no cache)
```

Through the gateway, `logs/requests.jsonl` records the cost the gateway billed (`cost_source:
"gateway"`, so a cached answer costs $0) and its cache result per attempt (`gateway_cache`).

## Web demo (FastAPI)

```bash
uv sync --extra hybrid --extra llm --extra api
uv run uvicorn coverage_assistant.api:app --port 8000   # needs data/processed/chunks.jsonl (ingest + chunk first)
# open http://127.0.0.1:8000 for the demo page; http://127.0.0.1:8000/docs for the OpenAPI docs
```

| Endpoint | What it does | Cost |
|---|---|---|
| `GET /` | One page: ask a question, see the answer, conditions and quoted citations | |
| `GET /health` | Chunk count and retriever | free |
| `POST /search` `{"question", "k"}` | Ranked chunks from the retriever | free (local) |
| `POST /ask` `{"question", "k"}` | Same pipeline as `coverage ask`: answer, conditions, citations, model, latency, cost, request ID | one Claude call (~$0.04) |

The retriever comes from the `RETRIEVER` env var (default `hybrid`) and the index is built once at startup.
Missing Anthropic credentials return a 503 that says so. The demo has no auth or rate limits, so run it on localhost only.

### Docker

```bash
docker build -t coverage-assistant .      # downloads the NCDs and builds the index into the image
docker run --rm -p 127.0.0.1:8000:8000 -e ANTHROPIC_API_KEY coverage-assistant
```

The image uses CPU-only PyTorch, so it doesn't pull the CUDA wheels. It runs as a non-root user and has a health check on `/health`.
The key is passed in at run time, never baked into the image.

## Tests and evals

```bash
uv run pytest                                              # deterministic tests: parsing, chunking, ranking, citation checks
uv run python evals/run_retrieval_eval.py                  # BM25 on the full corpus; saves evals/results/<date>-bm25-full-n<N>.json
uv run python evals/run_retrieval_eval.py --retriever hybrid --model BAAI/bge-small-en-v1.5
uv run python evals/run_retrieval_eval.py --retriever rerank   # hybrid + cross-encoder over the top 20 (--rerank-pool)
uv run python evals/run_retrieval_eval.py --fixture --no-save   # what CI runs (6 committed NCDs, no network)
uv run python evals/run_answer_eval.py --estimate         # cost estimate, no API calls (~$2.43 answers + up to ~$1.01 judge, 60 questions)
uv run python evals/run_answer_eval.py --limit 5          # paid: retrieve, answer and score
uv run python evals/run_answer_eval.py --ids q029,q030    # paid: re-run specific questions
uv run python evals/run_answer_eval.py --context top-k    # paid: without rules expansion, for comparison
uv run python evals/run_answer_eval.py --questions heldout.jsonl   # paid: held-out set (run once, after label review)
uv run python evals/run_answer_eval.py --no-judge         # paid: skip the faithfulness judge (it runs by default)
uv run python evals/run_judge_eval.py                     # paid: check the judge against the hand labels in evals/judge/
```

Eval questions are in [`evals/questions.jsonl`](evals/questions.jsonl): 60 training questions, 48 of them in plain wording.
q041–q060 target list-style NCDs (the DME reference list, obsolete tests, the PET oncology table) and
lab tests, the two weaknesses the held-out run exposed. Answer-eval results above cover q001–q040.

- `category`:
  - `answerable`, `conditions`, `multi_ncd`
  - `redirect`: the NCD exists but defers to a manual, a federal regulation or an LCD. The right answer cites the redirect and doesn't invent criteria.
  - `unanswerable`: several are deliberate traps, such as hearing aids pulling in the cochlear-implant policy, or dental cleanings pulling in the dental exam before kidney transplant.
- `phrasing`: `policy` (uses the NCD's own terms) or `plain` (how a patient or staffer would ask).

Every label was checked against the NCD text, and `gold_answer_notes` cites the section.
Unanswerable questions are skipped by the retrieval eval; the answer eval scores them.
With `--fixture`, the eval only scores questions whose gold policies are among the 6 fixture NCDs.

## Layout

```
src/coverage_assistant/
  ingest.py      CMS API client, HTML cleaning (fields arrive double-escaped)
  chunking.py    section-aware chunks with NCD ID, version, section, effective date, plus one chunk per DME-list row
  retrieval.py   BM25 (written from scratch), dense, RRF hybrid and cross-encoder reranking retrievers, all with the same search(query, k)
  context.py     context assembly: top-k chunks plus each retrieved NCD's opening and best-ranked rules chunks
  embeddings.py  local sentence-transformers embedder and an embedding cache keyed by the chunk texts
  answer.py      answering step: Claude structured output, citation check, one retry, downgrade, JSONL log
  schemas.py     Chunk, Answer, Citation, EvalQuestion
  cli.py         `coverage ingest | chunk | search | ask`
  api.py         FastAPI app: /search, /ask, /health and a one-page demo
  judge.py       faithfulness judge (claim-by-claim grading against the excerpts)
prompts/         versioned system prompts (answer_v1.md, answer_v2.md); PROMPT_VERSION is logged on every request
evals/           question set, retrieval and answer eval runners, dated results
tests/           pytest, plus fixtures/ncd (6 real NCDs for offline tests and CI)
```

## Roadmap (v1)

- [x] Ingest the 345 NCDs, chunk by section
- [x] BM25 baseline and retrieval eval (Recall@k, MRR)
- [x] Citation validator: each quote must appear verbatim in a retrieved chunk
- [x] Add 30 plain-language questions (25 answerable or redirect, 5 unanswerable traps). The BM25 baseline drops to recall@5 0.76.
- [x] Grow the eval set to 60–100 questions (60 training, 36 held-out)
- [x] Answering step: structured output, prompt versioning, citation retry/downgrade, JSONL request log (latency, tokens, cost)
- [x] Answer eval runner: refusal behaviour, citation validity, cites-gold-NCD, retries, cost, latency
- [x] First live answer eval run (answered 0.879, refused 1.00)
- [x] Rules expansion in context assembly: answered 0.879 → 0.939, and a retrieval metric for what the model sees
- [x] Hybrid retrieval (BM25 + embeddings, RRF): plain-language recall@5 rises from 0.76 to 0.96
- [x] Fix the RRF failure on TAVR and recover MRR: cross-encoder reranker, recall@5 1.00, MRR 0.91 (retrieval only)
- [x] Answer eval with the reranker: answered 0.97, refused 0.857 (q011 lost its criteria chunk; q037 answered from a passing mention)
- [x] Rules expansion always adds each NCD's opening rules chunk (q011); built, retrieval-checked
- [x] Prompt `answer-v2`: don't answer from a service named only in passing in another policy (q037); built
- [x] Answer eval of both fixes with the reranker: 40/40 (training score)
- [x] Held-out eval set drafted: [`evals/heldout.jsonl`](evals/heldout.jsonl), 36 questions from 30 NCDs sampled with a fixed seed, labels reviewed
- [x] Held-out run: answered 0.931, refused 1.00, citations 1.00 (reranker slightly worse than hybrid on retrieval)
- [x] 20 training questions for list-style NCDs and lab tests (retrieval: lists R@5 0.80 for both retrievers; labs hybrid 1.00, rerank 0.875)
- [x] One chunk per row of the DME reference list: list-style questions R@5 0.80 → 1.00 (both retrievers); retrieval-only
- [x] Answer eval on all 60 training questions with the new chunks: answered 0.941 (48/51), refused 9/9; list rows still retrieved imprecisely, hospital-bed question crowded out
- [x] Row-level gold labels for list questions, a cap of one list row per NCD in the top 5, and plural stripping in BM25: list rows in context 0.60 → 0.80; retrieval-only
- [x] Answer eval with these changes: answered 0.980 (50/51), refused 9/9; open: patient lift (q045), PSA dropped by the reranker (q054)
- [x] Default retriever: hybrid + cross-encoder rerank (2026-12-06)
- [x] List pointer rows ("See Patient Lifts") carry their target row: patient lift fixed with hybrid, not with rerank; a larger reranker was worse (retrieval-only)
- [x] Default retriever back to hybrid (reranker kept as `--retriever rerank`): answered 0.961 (49/51), refused 9/9; PSA and patient lift fixed, pulmonary rehab and TAVR refused again
- [x] Second held-out set (35 questions): answered 1.00, refused 0.714; both "wrong answers" are label errors
- [x] Faithfulness judge (Sonnet 5.5 grading each claim), checked against 30 hand labels: caught 10/10 unfaithful answers, 2 false alarms on hedges (kappa 0.857)
- [x] Judge added to the answer eval as a reported metric: 45/49 answers judged faithful on the training set; by hand, 3 of the 4 flags are hedge false alarms and 1 is a minor real overreach
- [x] FastAPI app (`/search`, `/ask`, demo page) and a Dockerfile (CPU-only torch, index built into the image)
- [x] Demo GIF of the web page ([docs/demo.gif](docs/demo.gif))

## Limitations

- NCDs only. Local Coverage Determinations (LCDs) and commercial-payer policies are out of scope for v1.
- NCDs come as structured JSON, which is cleaner than the PDFs real payers publish, so v1
  measures retrieval and grounding, not document parsing.
- This is a reviewer aid that produces a cited draft. It doesn't make coverage decisions and isn't medical or legal advice.

## Data

US government data from the [CMS Medicare Coverage Database](https://www.cms.gov/medicare-coverage-database/)
through its public [Coverage API](https://api.coverage.cms.gov/). The AMA-copyrighted
`ama_statement` field and CPT descriptors are not ingested.
