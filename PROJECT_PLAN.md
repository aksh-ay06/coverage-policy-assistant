# Project Plan: Coverage Policy Assistant

Status: discovery done, version 1 in progress. Started 2026-12-05.

## Domain

Health insurance and claims operations, specifically **coverage determination**: deciding whether
a service is covered under a payer's medical policy.

Why this domain:

- Healthcare (2,380 mentions) and finance (3,877) are the two most-served domains in the
  [AI Engineering Field Guide use-case analysis](https://github.com/alexeygrigorev/ai-engineering-field-guide/blob/main/role/04-use-cases.md)
  (9,760 AI engineering postings, Feb to Nov 2026). Payers sit where the two meet.
- Optum is the #4 hirer in that dataset (118 postings), and payer and claims companies post
  RAG + agents + evaluation work again and again (see Evidence).
- The source data is public, versioned and authoritative (CMS), so there is a real ground truth to evaluate against.

## Target Companies

Payers and payer-tech companies whose postings name medical-policy, claims or prior-auth work:

| Company | What they do | Posting (job ID, scrape date) |
|---|---|---|
| Optum | Healthcare services, claims | Senior AI or ML Engineer (9555550, 2026-06-25) |
| Elevance Health | Health insurer (payer) | AI-Native Software Engineer Advisor Senior (10101780, 2026-07-22) |
| Machinify | Payment integrity for health plans | Staff AI Engineer (8999504, 2026-05-29) |
| Lyric | Claims payment accuracy | AI Engineer, Staff (9422529, 2026-05-29) |
| Humata Health | Prior-authorization automation | Staff Software Engineer, AI/ML Platform (7583841, 2026-02-04) |
| The Hartford | Insurer, underwriting and claims | Sr Applied AI/ML Engineer (8403734, 2026-02-27) |
| Chubb | Global insurer | Senior AI Engineer (10067101, 2026-08-25) |
| EvolutionIQ | AI for insurance claims | Staff/Sr. Staff SWE, AI Insurance Tech (10321207, 2026-08-25) |

Job IDs are builtin.com IDs. The full structured postings are in the field guide's
[`job-market/data_structured/`](https://github.com/alexeygrigorev/ai-engineering-field-guide/tree/main/job-market/data_structured)
folder, under the scrape date shown. Many postings have since closed, so the dataset is the
durable record.

## Evidence

What these postings ask for, quoted or closely paraphrased from the structured records:

- **Lyric:** "Extraction and structuring of data from unstructured documents such as PDFs,
  scanned forms, and **medical policies**"; "Build and optimize core RAG infrastructure ...
  for efficient retrieval and structured output generation."
- **Optum:** "Design and build LLM-powered solutions including RAG pipelines"; "Continuously
  evaluate model performance, **hallucination risks**, explainability"; claims "adjudication
  assistance, exception handling, and human-in-the-loop scenarios."
- **Machinify:** "Own prompt engineering and evaluation, **writing evals before prompts** and
  treating both as code"; "caching, streaming, retries, fallbacks, cost controls,
  observability, and guardrails."
- **The Hartford:** "evaluation-driven development harnesses with grading logic and rubrics";
  "offline evaluation (LLM-as-a-judge, RAGAS)"; "Knowledge retrieval and question answering
  via advanced RAG."
- **Chubb:** "search and retrieval solutions ... including indexing strategies and **hybrid
  search** configurations"; "Evaluate and improve ... retrieval strategies."
- **Elevance Health:** "tool/function calling, RAG, memory, model routing, guardrails, and
  evaluations"; "Secure handling of PHI ... in a HIPAA-regulated payer and claims environment."

Patterns that repeat across them: **RAG over policy documents, evaluation and hallucination
control, hybrid search, human review, regulated data.** Version 1 targets the first three.

Public data:

- **CMS Medicare Coverage Database, National Coverage Determinations (NCDs):** 345 documents
  through the public Coverage API at `https://api.coverage.cms.gov/v1/reports/national-coverage-ncd/`.
  JSON, no key needed, US-government work. Each NCD has labelled sections (description,
  indications and limitations, other text) and a display ID such as `30.3.3`, which gives
  stable citations.
- Later: Local Coverage Determinations (LCDs) from the same API, which add regional variation
  and conflicting policies, a good source of hard eval cases.
- Not used: the `ama_statement` field and CPT code descriptors, which are AMA-copyrighted.

## Problem

- **User:** a claims or utilization-management reviewer, or a provider's billing staff member,
  checking Medicare national coverage before deciding on a claim or a prior-auth request.
- **Input:** a natural-language coverage question ("Is acupuncture covered for chronic low back
  pain, and how many visits?").
- **Output:** a short answer, the conditions and limits that apply, and **citations to the exact
  NCD and section**. If the NCDs do not answer the question, the output is an explicit "not
  covered by national policy, check LCDs or the plan" response instead of a guess.
- **Failure modes:**
  - inventing coverage that the policy doesn't grant (the costly one: a wrongly paid claim or a wrong denial)
  - citing the right NCD with the wrong limits (visit counts, dates, conditions)
  - answering commercial-plan questions from Medicare policy
  - missing that a newer NCD version replaced an older one
- **Success check:** on a labelled question set, retrieval Recall@5, citation correctness,
  faithfulness to the cited text, and refusal correctness on unanswerable questions, each
  compared with the keyword (BM25) baseline.

## Project Candidates

1. **Coverage policy assistant**: RAG with citations and refusals over NCDs. *(selected)*
2. Prior-auth packet checker: given a synthetic request plus clinical notes, list which NCD criteria are met or missing.
3. Policy change monitor: compare NCD versions and summarize what changed in coverage.
4. Claims exception triage agent: an agent with policy, claims and provider tools plus human approval. *(planned Project 2, reuses #1 as a tool)*
5. Claim-form extraction: turn synthetic CMS-1500 forms into validated JSON. *(planned Project 3)*

## Selected Project

Candidate 1. It matches the most common pattern in the postings (RAG + evaluation), uses clean
public data with real ground truth, and becomes a tool for Project 2.

---

# Build Plan

## First Version

**v1 does:**

- ingest all 345 NCDs from the CMS API and cache them locally
- chunk by NCD section, keeping NCD ID, version, section and effective date on every chunk
- keyword (BM25) retrieval baseline, plus a retrieval eval (Recall@k, MRR) on the labelled question set
- answer from the retrieved chunks using structured output: answer, conditions and citations
- check every citation: the quoted span must appear in the cited chunk
- refuse when the model reports no support, or when its quotes still fail the check after one
  retry (no retrieval-score threshold: RRF scores aren't calibrated; see `DECISIONS.md`)
- run from the CLI; run tests and evals with one command each

**v1 won't:**

- include LCDs, commercial-plan policies or patient-specific data (no PHI)
- have a web UI, multiple users or streaming
- make final claim decisions. It produces a cited draft for a human reviewer.

## Technologies to Demonstrate

- **LLM:** one provider behind a thin client, with the prompt version logged on every call.
- **RAG:** BM25 baseline, then hybrid search (BM25 + embeddings combined with reciprocal rank
  fusion), then a reranker. Each step is kept only if the evals show it helps.
- **Agents and tools:** none in v1. Agents only help when a task needs actions, and this one is
  read-only. (This deliberately waits for Project 2.)
- **Evaluation:** a labelled question set (`evals/questions.jsonl`), retrieval metrics,
  citation checks and an LLM-as-judge for faithfulness, with the judge itself checked against
  hand labels.
- **Tests:** pytest for HTML cleaning, chunking, BM25 ranking, citation validation and refusal rules.
- **Monitoring and logging:** JSONL log per request: request ID, model, prompt version,
  retrieved chunk IDs, latency, tokens, cost.
- **Deployment and demo:** CLI first, then FastAPI + Docker. A README GIF of one answered
  question and one refused question.

## Architecture

```
CMS Coverage API ──> ingest.py ──> data/raw/ncd/*.json (cache)
                                   │
                                   ▼
                     chunking.py ──> data/processed/chunks.jsonl
                                   │   (section chunks + one chunk per DME list row)
                                   ▼
                question ──> retrieval (BM25 + dense, RRF; optional cross-encoder rerank of top 20)
                                   │ ranked pool
                                   ▼
                     context.py: top 5 (at most 1 list row per NCD), then for each NCD add
                                 its best-ranked rules chunk and its opening rules chunk
                                   │ ~6 chunks
                                   ▼
                     answer (LLM, structured output: answer, conditions, citations[])
                                   │
                                   ▼
                     validate citations + refusal rules ──> response + JSONL log
```

## Data

See Evidence above. Raw API responses are cached in `data/raw/` (gitignored). Rebuild with
`uv run coverage ingest`.

## Evaluation

Target: **60–100 questions** in `evals/questions.jsonl`, with labels written from the NCD text
(some questions drafted by Claude, every label reviewed by me):

| Category | Share | Example |
|---|---|---|
| Answerable, single NCD | ~50% | visit limits for acupuncture for chronic low back pain |
| Conditions or limits detail | ~20% | which patients qualify, how often, effective dates |
| Multi-NCD | ~10% | questions spanning a general NCD and its specific variant |
| Unanswerable or out of scope | ~20% | commercial-plan questions, services with no NCD |

Status (2026-12-06): 60 training questions, against the target mix above: answerable 11 (18%),
conditions 35 (58%), multi-NCD 2 (3%), unanswerable 9 (15%), plus 3 redirect questions (5%; a
policy that points to a manual or to local coverage). Multi-NCD and unanswerable are below target.

**Held-out set:** `evals/heldout.jsonl`, 36 questions from 30 NCDs sampled with a fixed seed.
Labels are reviewed and the file is committed before its first run; it is run once with the
default config, and nothing in the system is changed because of it. Failures are fixed with new
training questions, and the next measurement needs a fresh held-out set.

Metrics:

- Retrieval: Recall@5 and MRR by NCD; what the model actually sees (gold NCD, its rules section,
  its opening rules chunk and, for list questions, the gold row in the context).
- Answers: answered rate on answerable questions, refused rate on unanswerable ones, quotes found
  verbatim, cites a gold NCD, retries, downgrades, latency p50/p95, cost per question.
- Not built yet: faithfulness (does the answer mean what its quotes say), via an LLM judge
  checked against hand labels.

Every run is saved to `evals/results/` with a date and the configuration used.

## Tests

`uv run pytest`. CI runs the tests plus the retrieval eval on a small committed fixture corpus,
so no network calls happen in CI.

## Monitoring

`logs/requests.jsonl`, one line per request (request ID, model, prompt version, chunk IDs,
latency, tokens, cost). For now p50/p95 latency, cost per question and refusal rate come from the
answer eval (`evals/run_answer_eval.py`). Planned: a script that summarizes them from the request
log, so they cover real use, not only eval runs.

## Demo

A web page served by FastAPI (`GET /`), also runnable from the Docker image. [docs/demo.gif](docs/demo.gif) shows
one covered question, one question with conditions, one refusal.

## README Notes

Lead with the eval table (baseline vs. each improvement). Link `DECISIONS.md` for the
reasoning and the rejected alternatives.
