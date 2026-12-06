# Decision Log

Write one entry for each decision that changes how the system behaves. This file is the raw
material for the interview deep dive ("I chose X over Y because Z").

Format: date, decision, alternatives considered, why, evidence (an eval run or link), what would change it.

Entries marked **proposed** came from the initial scaffold. Confirm, change or reject each one
yourself, and rewrite it in your own words when you do. Interviewers will ask why.

---

## 2026-12-05: Data source is CMS NCDs through the Coverage API (proposed)

- **Alternatives:** commercial payer medical policies (PDFs from Aetna, UHC and others); LCDs; synthetic policies.
- **Why:** public, structured JSON with labelled sections and stable display IDs (good citation
  targets). It is the ground truth Medicare claims are judged against. It avoids PDF-parsing
  noise in v1, so retrieval quality is measured rather than OCR quality.
- **Cost:** structured JSON makes ingestion easier than real payer PDFs. Mention this
  limitation openly; LCDs or a payer PDF set are the natural v2.
- **Would change if:** the eval saturates on NCDs, so that harder, messier documents are needed to show progress.

## 2026-12-05: Chunk by NCD section, then by paragraph up to a size limit (proposed)

- **Alternatives:** fixed-size token windows with overlap; whole-document chunks.
- **Why:** coverage rules live in specific sections ("Indications and Limitations"), and
  citations need to point to a section. Whole documents are too long; fixed windows cut
  rules in half.
- **Evidence:** _to fill in after the first retrieval eval_. Compare max_chars at 800, 1500 and 3000.

## 2026-12-05: BM25 is the baseline, not vector search (proposed)

- **Why:** every later retrieval change needs a baseline to beat. Coverage questions often
  contain exact terms (procedure names, conditions) where BM25 is strong.
- **Next:** add embeddings plus reciprocal rank fusion, and keep it only if Recall@5 improves on paraphrased questions.

## 2026-12-05: Hybrid retrieval (BM25 + dense, RRF k=60) is the default retriever (proposed)

- **Alternatives:** BM25 only; dense only; weighted score blending (alpha * BM25 + (1 - alpha) * cosine).
- **Evidence** (33 answerable questions, [`evals/results/`](evals/results/)):
  - plain-language recall@5: BM25 0.76, dense 0.90–0.92, hybrid 0.96
  - hybrid fixes all 6 BM25 misses and breaks 1 (TAVR)
  - p50 latency goes from 2 ms to 37 ms on CPU, well under the cost of an LLM call
- **Why RRF over score blending:** BM25 scores are unbounded and cosine scores sit in [-1, 1].
  RRF uses ranks only, so there is no alpha to tune on a 33-question set (that would overfit).
- **Cost:** MRR is lower than dense alone (0.77 vs. 0.85 overall), because BM25 drags some
  correct answers from rank 1 to rank 2–3. Acceptable while the answering step reads the top 5.
- **Known failure:** when only one retriever finds the right chunk, RRF ranks chunks both
  retrievers agree on above it (the TAVR question).
- **Would change if:** a reranker on top of hybrid recovers MRR without losing recall, or
  weighted RRF fixes TAVR without breaking the others.

## 2026-12-05: Embedding model is bge-small-en-v1.5 (proposed, weakly supported)

- **Alternatives tested:** all-MiniLM-L6-v2. Not tested: larger models and API embeddings.
- **Evidence:** the two tie within the hybrid (0.96 plain recall@5 each). Each misses a different single question, which is within noise at n=25.
- **Why bge-small anyway:** it has a 512-token context versus MiniLM's 256, so a 1,500-character
  chunk isn't truncated, and it ranks higher on the MTEB retrieval benchmark (the standard
  public leaderboard for embedding models). MiniLM indexes about 2x faster (85 s vs. 195 s for 1,040 chunks).
- **Would change if:** a larger eval set separates them, or index time starts to matter.

## 2026-12-05: Answering uses Claude Opus 5.5 with structured output, effort medium (proposed, no eval yet)

- **Model:** `claude-opus-5-5` ($4 / $20 per 1M tokens). It can be overridden with
  `ANSWER_MODEL`. Estimated cost is about $0.04 per question, or $1.50 for the 40-question eval.
  Cheaper options to compare on the same eval: `claude-sonnet-5-5` ($2 / $10) and
  `claude-haiku-5-5` ($0.10 / $0.50). Grounded Q&A over five short chunks may not need Opus;
  the eval should decide, not the price list.
- **Effort `medium`:** that's Opus 5.5's default. Thinking can't be turned off on this model; effort is the control.
- **Structured output** (`messages.parse` with the `Answer` Pydantic model) instead of the API's
  built-in document citations. The two can't be combined, and our own quote check also works
  for any model and catches paraphrased "quotes".
- **Server-side refusal fallback** (`fallbacks: "default"`): if the model declines, the API
  retries on a fallback model in the same call. `served_by` is logged.

## 2026-12-05: Refusal is model-reported, enforced by the citation check (proposed)

- **Rule:** the model sets `supported`. A supported answer whose quotes don't appear verbatim
  gets one retry, with the failures fed back. If it still fails, it is downgraded to
  `supported=False`. An unverifiable answer is never shown as supported.
- **Alternative rejected for now:** a retrieval-score threshold. RRF scores are rank-based and
  not calibrated, so a threshold on them would be arbitrary. Revisit if the eval shows the model
  answering unanswerable questions that retrieval scored low.
- **Known gap:** the check proves a quote exists, not that the answer means what the quote
  says. That needs the faithfulness judge.

## 2026-12-05: Every NCD in the context brings its coverage-rules section (proposed)

- **Trigger:** the first answer eval (40 questions, top-5 chunks) wrongly refused 4 of 33 answerable
  questions. In 2 (q018 depression screening, q021 hepatitis C screening) the right NCD was retrieved
  only as its background section. The rules were in `indications_limitations`, outside the top 5, so
  the model correctly said the excerpts had no criteria. In the other 2 (q029, q030) the right NCD
  wasn't in the top-5 chunks at all.
- **Root cause in the eval, not just the system:** retrieval recall@5 counted the first 5 *distinct
  NCDs* from a 50-chunk pool (0.97), but the model reads the top 5 *chunks*. Measured on what the
  model sees, the right NCD's rules section was there for only 0.864 of questions.
- **Rule:** take the top-k chunks; for each NCD among them without a rules chunk, add its best-ranked
  rules chunk from the pool (or its first one). At most one extra chunk per NCD.
- **Evidence (retrieval only, no API cost):** rules section in context 0.864 → 0.924; mean context
  grows from 5 to 5.24 chunks. Remaining misses: q029, q030 (NCD not in the top-5 chunks) and q032
  (multi-NCD, second NCD ranks 5th by NCD but not in the top-5 chunks).
- **Evidence (answer re-run of the 4 failures, $0.12,
  [`evals/results/`](evals/results/2026-12-05-answer-answer-v1-rules-claude-opus-5-5-medium-n4-subset.json)):**
  q018 and q021 are now answered correctly, citing only the added rules chunk (checked by hand
  against the gold notes). q029 and q030 are still refused, as expected: their NCD never enters the context.
- **Evidence (full 40-question re-run, $1.36,
  [`evals/results/`](evals/results/2026-12-05-answer-answer-v1-rules-claude-opus-5-5-medium-n40.json)):**
  answered-when-answerable 0.879 → 0.939; refused-when-unanswerable stays 1.0 (7/7); citation
  validity and gold-NCD citation stay 1.0; 0 retries. The other 38 questions kept the same
  supported/refused outcome and the same cited NCDs (answer wording not re-checked by hand).
  Cost per question $0.033 → $0.034; p50 latency 7.5 s → 7.4 s.
- **Alternatives:** raise k to 8–10 (more tokens on every question, still no guarantee of the rules
  section); retrieve whole NCDs (some have 12 rules chunks, ~18k characters).
- **Eval change:** the retrieval eval now reports `ctx_ncd_topk`, `ctx_rules_topk` and
  `ctx_rules_expanded` next to recall@k, and the answer eval records `--context` in its config and filename.
- **Would change if:** the answer re-run doesn't recover q018 and q021, or the extra chunk lowers
  accuracy elsewhere.

## TODO: decisions you own next

- [ ] Confirm the model after the first eval run, or try Sonnet 5.5 / Haiku 5.5 on the same questions
- [ ] Faithfulness judge: which model grades, and how many hand labels to check it against
- [ ] Reranker or weighted RRF for the TAVR failure and the MRR drop
- [ ] How the LLM judge is checked against your hand labels
