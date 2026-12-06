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

## TODO: decisions you own next

- [ ] LLM provider and model for answering (cost and latency per question vs. quality)
- [ ] Refusal rule: retrieval score threshold vs. model-reported support vs. both
- [ ] Reranker or weighted RRF for the TAVR failure and the MRR drop
- [ ] How the LLM judge is checked against your hand labels
