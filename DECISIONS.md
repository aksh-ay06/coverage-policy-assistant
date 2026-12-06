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

## TODO: decisions you own next

- [ ] LLM provider and model for answering (cost and latency per question vs. quality)
- [ ] Refusal rule: retrieval score threshold vs. model-reported support vs. both
- [ ] Embedding model for hybrid search
- [ ] How the LLM judge is checked against your hand labels
