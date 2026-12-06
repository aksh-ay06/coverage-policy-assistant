# Decision Log

Write one entry for each decision that changes how the system behaves. This file is the raw
material for the interview deep dive ("I chose X over Y because Z").

Format: date, decision, alternatives considered, why, evidence (an eval run or link), what would change it.

Entries marked **proposed** are not settled yet. Implemented entries still need your reasoning in your own words; confirm, change or reject each one
yourself, and rewrite it in your own words when you do. Interviewers will ask why.

---

## 2026-12-05: Data source is CMS NCDs through the Coverage API

- **Alternatives:** commercial payer medical policies (PDFs from Aetna, UHC and others); LCDs; synthetic policies.
- **Why:** public, structured JSON with labelled sections and stable display IDs (good citation
  targets). It is the ground truth Medicare claims are judged against. It avoids PDF-parsing
  noise in v1, so retrieval quality is measured rather than OCR quality.
- **Cost:** structured JSON makes ingestion easier than real payer PDFs. Mention this
  limitation openly; LCDs or a payer PDF set are the natural v2.
- **Would change if:** the eval saturates on NCDs, so that harder, messier documents are needed to show progress.

## 2026-12-05: Chunk by NCD section, then by paragraph up to a size limit

- **Alternatives:** fixed-size token windows with overlap; whole-document chunks.
- **Why:** coverage rules live in specific sections ("Indications and Limitations"), and
  citations need to point to a section. Whole documents are too long; fixed windows cut
  rules in half.
- **Evidence:** _to fill in after the first retrieval eval_. Compare max_chars at 800, 1500 and 3000.

## 2026-12-05: BM25 is the baseline, not vector search

- **Why:** every later retrieval change needs a baseline to beat. Coverage questions often
  contain exact terms (procedure names, conditions) where BM25 is strong.
- **Next:** add embeddings plus reciprocal rank fusion, and keep it only if Recall@5 improves on paraphrased questions.

## 2026-12-05: Hybrid retrieval (BM25 + dense, RRF k=60) is the first stage (default until 2026-12-06, now under the reranker)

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

## 2026-12-05: Embedding model is bge-small-en-v1.5 (weakly supported)

- **Alternatives tested:** all-MiniLM-L6-v2. Not tested: larger models and API embeddings.
- **Evidence:** the two tie within the hybrid (0.96 plain recall@5 each). Each misses a different single question, which is within noise at n=25.
- **Why bge-small anyway:** it has a 512-token context versus MiniLM's 256, so a 1,500-character
  chunk isn't truncated, and it ranks higher on the MTEB retrieval benchmark (the standard
  public leaderboard for embedding models). MiniLM indexes about 2x faster (85 s vs. 195 s for 1,040 chunks).
- **Would change if:** a larger eval set separates them, or index time starts to matter.

## 2026-12-05: Answering uses Claude Opus 5.5 with structured output, effort medium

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

## 2026-12-05: Refusal is model-reported, enforced by the citation check

- **Rule:** the model sets `supported`. A supported answer whose quotes don't appear verbatim
  gets one retry, with the failures fed back. If it still fails, it is downgraded to
  `supported=False`. An unverifiable answer is never shown as supported.
- **Alternative rejected for now:** a retrieval-score threshold. RRF scores are rank-based and
  not calibrated, so a threshold on them would be arbitrary. Revisit if the eval shows the model
  answering unanswerable questions that retrieval scored low.
- **Known gap:** the check proves a quote exists, not that the answer means what the quote
  says. That needs the faithfulness judge.

## 2026-12-05: Every NCD in the context brings its coverage-rules section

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

## 2026-12-06: Cross-encoder reranker over the hybrid top 20 (default since 2026-12-06)

- **Trigger:** after rules expansion, the 2 remaining answer-eval misses were ranking failures.
  Pulmonary rehab (q029, "breathing exercise program for my COPD") and TAVR (q030, "replace my heart
  valve through a tube") both sat at hybrid rank 7: in the pool, but outside the top-5 chunks.
- **Model:** `cross-encoder/ms-marco-MiniLM-L-6-v2` (about 90 MB, local CPU, no API cost). It reads
  the question and each chunk (title + text) together, instead of comparing two separate vectors.
- **Evidence** (33 answerable questions, [`evals/results/`](evals/results/)):

  | | Hybrid | Rerank, pool 50 | **Rerank, pool 20** | Rerank, pool 10 |
  |---|---|---|---|---|
  | NCD recall@5 | 0.97 | 1.00 | 1.00 | 1.00 |
  | MRR | 0.771 | 0.905 | 0.907 | 0.894 |
  | Rules section in context (after expansion) | 0.924 | 0.985 | **1.00** | 1.00 |
  | p50 retrieval latency | 24 ms | 3.9 s | 1.8 s | 1.3 s |

  - Fixes both q029 (now rank 3) and q030 (now rank 1). 7 other questions move up, most to rank 1.
  - Regressions vs. hybrid: q012, q013 and q023 drop a rank or two (all still in the top 5). With
    pool 50, q003 (multi-NCD) lost one gold NCD's rules section; pool 20 keeps it.
- **Why pool 20:** same accuracy as 50 at half the latency; both fixed questions sit at hybrid rank 7,
  so 10 leaves little margin.
- **Cost:** +1.8 s per question on a laptop CPU, against about 7.5 s for the LLM call. It is the
  biggest latency cost in retrieval. A GPU, a smaller pool or batching would cut it.
- **Answer eval (40 questions, $1.39,
  [`evals/results/`](evals/results/2026-12-06-answer-answer-v1-rerank-rules-claude-opus-5-5-medium-n40.json)):**
  answered-when-answerable 0.939 → 0.970 (32/33); refused-when-unanswerable 1.00 → 0.857 (6/7);
  citations still 1.00 valid; p50 latency 7.4 s → 8.3 s; $0.035 per question.
  - Fixed: q029 (pulmonary rehab) and q030 (TAVR), both answered from the right NCD.
  - **New miss, q011 (CPAP):** the reranker swapped NCD 240.4's first rules chunk (the coverage
    criteria) for two later ones. Rules expansion only adds a rules chunk when an NCD has none, so it
    didn't help. The retrieval metric scored this as a hit because it counts *any* rules chunk.
    Both the expansion rule and the metric are too coarse.
  - **New "wrong answer", q037 (hearing aids):** the reranker surfaced NCD 310.1 (clinical trials),
    which lists hearing aids as "statutorily excluded from coverage". The model answered "No" from
    that quote and said it was a passing mention, not a hearing-aid policy. That is grounded and
    correct, so this is an eval-label question rather than a model error: the label says no NCD
    addresses hearing aids. **Decided (2026-12-06, by me): q037 stays unanswerable.** A passing
    example inside the clinical-trials policy isn't a coverage policy for hearing aids, so the
    assistant should not answer from it. This counts as a real failure: the fix belongs in the
    prompt (don't answer from a service named only in passing in another service's policy).
- **Decided (2026-12-06, by me): `rerank` is the default retriever** for `coverage ask` and the
  answer eval, ahead of the held-out set. Accepted cost: +1.5 s p50 per question. `--retriever hybrid`
  still works for comparison; the retrieval eval's default stays BM25, the baseline.
  _Why (write in your own words):_

## 2026-12-06: Rules expansion always includes the opening rules chunk; prompt answer-v2

- **q011 (CPAP) fix, context:** for every NCD in the top k, also add its opening rules chunk
  (`indications_limitations-0`) if it is missing. The rules section opens with the covered
  indications in 249 of 342 NCDs (checked by keyword); for CPAP it holds the coverage criteria.
  - Retrieval eval, rerank top 20: opening chunk of the gold NCD in the top 5 = 0.818 before
    expansion, 1.00 after. So about 1 question in 5 was at risk of the q011 failure, not just q011.
  - Cost: mean context grows from 5.27 to 6.3 chunks (hybrid 5.24 → 5.85). Estimated full-run cost
    $1.64 vs. $1.39.
  - Metric honesty: "opening chunk after expansion" equals "gold NCD in the top k" by construction,
    so it shows the rule works, not that the opening chunk is always the right one.
- **q037 (hearing aids) fix, prompt `answer-v2`:** one added rule. Answer only from an NCD whose
  subject is the service asked about; a service named in passing inside another NCD (an example in
  a list, a comparison, an aside) doesn't count. `answer_v1.md` is kept for comparison.
- **Risk to watch:** the new rule could make the model refuse redirect or multi-NCD questions where the
  answer legitimately comes from a broader NCD (for example acupuncture's parent NCD 30.3).
- **Answer eval (40 questions, reranker + both fixes, $1.49,
  [`evals/results/`](evals/results/2026-12-06-answer-answer-v2-rerank-rules-claude-opus-5-5-medium-n40.json)):**
  answered-when-answerable 1.00 (33/33), refused-when-unanswerable 1.00 (7/7), citations 1.00
  valid, 0 retries. p50 / p95 latency 8.9 s / 14.7 s; $0.037 per question.
  - q011 (CPAP) now answered from the opening chunk; q037 (hearing aids) now refused.
  - No new wrong refusals. Compared with the v1 reranker run, only q011 and q037 changed outcome;
    q012, q015 and q030 changed which NCDs they cite (one fewer, one fewer, one more).
  - Checked by hand against the gold notes: q011, q029 (redirect to LCDs, no invented criteria),
    q030 (symptomatic covered, asymptomatic only under CED, heart-team and facility rules), q037.
- **Overfitting caveat, the big one:** every fix since the first run (rules expansion, reranker,
  opening chunk, the v2 rule) was designed after reading failures in these same 40 questions. 40/40
  is a training score. The next honest number comes from a fresh held-out set written before
  running the system on it.
- **Would change if:** the held-out set shows wrong refusals from the v2 rule, or misses the
  reranker doesn't fix.
- **Overfitting risk:** the reranker was chosen after seeing 2 failures in a 33-question set, so
  the gain is optimistic. A larger, fresh question set is the real test.
- **Would change if:** the answer eval regresses, or a medical-domain or larger reranker
  (for example bge-reranker-base) does better on a bigger eval set.

## 2026-12-06: Held-out eval set, drafted by Claude, labels reviewed by me, frozen before any run

- **Why:** the 40-question set has been used to design every fix, so 40/40 is a training score.
- **How the questions were chosen** (to limit cherry-picking): 30 NCDs sampled with a fixed seed
  (`random.seed(20261206)`) from the 286 that are neither retired nor gold in `questions.jsonl`.
  One question was written per sampled NCD (two NCDs share a multi-NCD question; the white-cane
  question also has the DME list as gold). None were skipped. Seven unanswerable questions were
  checked against the corpus by text search to confirm no NCD addresses them; most have a
  related-but-different trap NCD named in the notes.
- **How the labels were written:** by reading the NCD text directly, not by running the retriever
  or the assistant. Each `gold_answer_notes` cites the section.
- **Mix:** 36 questions: 13 answerable, 13 conditions, 2 multi-NCD, 1 redirect, 7 unanswerable;
  31 plain, 5 policy wording.
- **Known biases:** Claude wrote these after seeing every failure on the training set, so the
  question style may unconsciously avoid known weaknesses; a human-written set would be stronger.
  Only 1 redirect question came up in the sample. h007 (EKG) puts the rule in the General section,
  which tests whether rules expansion is too narrow.
- **Protocol:** review and edit the labels before the first run. Then run it once with the current
  default config and report the number as is. Don't change the system based on held-out failures;
  fix with new training questions instead, and write a new held-out set for the next measurement.

## 2026-12-06: First held-out result (recorded as is; no system changes from it)

- **Run:** default config (hybrid + rerank top 20, rules expansion with opening chunk, prompt
  `answer-v2`, Opus 5.5 effort medium), once, after the set was committed (544bec0). $1.01.
  [Result](evals/results/2026-12-06-heldout-answer-answer-v2-rerank-rules-claude-opus-5-5-medium-n36.json).
- **Answer metrics:** answered-when-answerable 0.931 (27/29), refused-when-unanswerable 1.00 (7/7),
  citations 1.00 valid, cites a gold NCD 1.00, 0 retries; p50 / p95 4.2 s / 15.6 s; $0.028 per question.
  Training set for comparison: 1.00 / 1.00.
- **Both misses are retrieval misses; the model refused correctly given its context:**
  - h009 (bedside commode): the rule is one line in the 16,000-character DME reference list (280.1).
    Neither hybrid nor rerank finds that chunk. List-shaped NCDs chunk badly.
  - h019 (AFP test for cirrhosis): hybrid ranks 190.25 in the top 5; **the reranker drops it** in
    favour of hepatitis C screening and liver transplant chunks.
- **Retrieval on the held-out set (no API cost, 29 answerable):**

  | | Recall@5 | MRR | Rules section in context |
  |---|---|---|---|
  | Hybrid | 0.966 | 0.899 | 0.948 |
  | Hybrid + rerank (default) | 0.931 | 0.871 | 0.931 |

  On the training set the reranker raised recall@5 from 0.97 to 1.00 and MRR from 0.77 to 0.91.
  On held-out questions it is slightly worse than hybrid alone (one question at n=29, so within
  noise), and the large MRR gain did not carry over. The training-set gain was at least partly
  overfitting to the two questions it was chosen to fix.
- **What this changes:** nothing yet, by protocol. Switching back to hybrid because of these numbers
  would be tuning on the held-out set. **Decide:** whether the default should be revisited using new
  training questions (for example list-shaped NCDs and lab-test questions like h009 and h019), and
  write a fresh held-out set for the next measurement.

## 2026-12-06: 20 training questions for list-style NCDs and lab tests (proposed: review the labels)

- **Why:** the held-out run's two misses were a list-style NCD (the DME reference list) and a lab
  test the reranker dropped. These are training questions, written to work on those weaknesses;
  they don't replace a fresh held-out set.
- **What (q041–q060), labels written from the NCD text:**
  - 10 list- or table-style: 5 items from the DME reference list (280.1: continuous passive motion,
    grab bars, humidifiers, percussors, patient lifts), 2 from Obsolete or Unreliable Diagnostic Tests
    (300.1), 1 from CRD lab frequencies (190.10), 2 from the FDG PET oncology table (220.6.17).
  - 8 lab tests (190.x): A1c, lipids, thyroid, PSA, CEA, hair analysis, fecal occult blood, iron studies.
  - 2 unanswerable lab-adjacent: vitamin D test and ancestry DNA test (no corpus match).
- **Contamination note:** 280.1 is also the gold NCD of held-out h009. That set is already spent, so
  this doesn't change its status; the next held-out set should be written fresh.
- **Retrieval (no API cost; 51 answerable now):**

  | | Old 33: R@5 / MRR | New list (10): R@5 / MRR | New lab (8): R@5 / MRR | All 51: rules in context |
  |---|---|---|---|---|
  | Hybrid | 0.970 / 0.771 | 0.80 / 0.55 | 1.00 / 0.73 | 0.892 |
  | Hybrid + rerank | 1.000 / 0.907 | 0.80 / 0.68 | 0.875 / 0.56 | 0.941 |

  - List-style is the weakest category for both: q044 (percussor) and q045 (patient lift) are missed
    by both; for q045 both retrievers return the neighbouring DME NCDs (seat lift, hospital beds)
    instead of the list entry.
  - On lab tests the reranker is worse than hybrid: it drops PSA (q054), the same pattern as the
    held-out AFP miss. Hybrid finds all 8.
  - The reranker's overall lead comes from the original 33 questions it was chosen on.
- **Open decision:** the default retriever. These numbers, from questions not used to pick the reranker,
  lean towards hybrid for lab tests and slightly towards rerank for lists. The list-style failures
  need a chunking or retrieval change either way (for example, one chunk per list entry with the
  NCD title prepended).

## 2026-12-06: One extra chunk per row of the DME reference list (proposed, retrieval-only evidence)

- **Problem:** in the 16,000-character DME reference list (280.1), each item is two lines inside a
  1,500-character chunk of 15–20 other items, so neither retriever finds it. Both missed q044
  (percussor) and q045 (patient lift), and the held-out run missed the bedside commode the same way.
- **Change:** `chunking.py` adds entry chunks after the normal section chunks. Three modes, set by
  `coverage chunk --entries`:
  - `reference` (**default**): one chunk per row of an Item/Coverage table. Only 280.1 has one:
    131 extra chunks (1,040 → 1,171). Entry text is a verbatim span, so citations still validate.
  - `bullets`: also one chunk per bullet in runs of 6+ short bullets, prefixed with the sentence
    that introduces the list: 506 extra chunks across 31 NCDs.
  - `none`: the old chunking.
- **Evidence** (51 answerable training questions; R@5 / MRR / rules section in context):

  | | Original 33 | List-style 10 | Lab tests 8 |
  |---|---|---|---|
  | Hybrid, no entries | 0.97 / 0.77 / 0.92 | 0.80 / 0.55 / 0.70 | 1.00 / 0.73 / 1.00 |
  | Hybrid, reference | 0.94 / 0.76 / 0.89 | **1.00 / 0.76 / 1.00** | 1.00 / 0.73 / 1.00 |
  | Rerank, no entries | 1.00 / 0.91 / 1.00 | 0.80 / 0.68 / 0.80 | 0.88 / 0.56 / 0.88 |
  | Rerank, reference | 1.00 / 0.90 / 0.97 | **1.00 / 0.82 / 1.00** | 0.88 / 0.56 / 0.88 |
  | Rerank, bullets | 1.00 / 0.90 / 0.94 | 1.00 / 0.82 / 1.00 | 0.88 / 0.58 / 0.88 |

  - `reference` fixes every list-style question for both retrievers.
  - Cost: the 131 small DME chunks now crowd some equipment questions. q013 (hospital bed, 280.7)
    keeps its NCD in the ranking but loses its rules chunk from the top 5 for both retrievers, and
    with hybrid q029 (pulmonary rehab) drops out of the top 5.
  - `bullets` adds nothing on lists beyond `reference` and costs more on the original questions
    (rules in context 0.94 vs. 0.97 with rerank; the opening rules chunk is in the top 5 for only
    0.60 of questions vs. 0.71), so it stays off.
- **Answer eval (60 training questions, default config + reference entries, $2.08,
  [result](evals/results/2026-12-06-answer-answer-v2-rerank-rules-claude-opus-5-5-medium-n60.json)):**
  answered-when-answerable 0.941 (48/51), refused-when-unanswerable 1.00 (9/9), citations 1.00 valid,
  cites a gold NCD 0.979; p50 / p95 7.0 s / 15.1 s; $0.035 per question.
  - **q013 (hospital bed) regressed:** 40/40 before, now refused. DME-list rows (mattresses, bed pans)
    pushed the hospital-bed NCD (280.7) out, exactly the crowding the retrieval eval predicted.
  - **q043 (room humidifier) and q045 (patient lift) refused:** the retrieval eval scored both as
    hits because NCD 280.1 was in the context, but the rows retrieved were the wrong ones
    (nebulizers, breathing assisters; bed lifters, cushion lift seats). For a 131-row list the NCD is
    the wrong unit to score: each row is effectively its own policy.
  - q044 (percussor) and the other list questions were answered from the right row.
  - q054 (PSA for urinary symptoms) was answered from the screening-PSA NCD (210.1), and the model
    said itself that the excerpts don't cover diagnostic PSA. Counted as answered, but it is not the
    right answer: the reranker dropped 190.31 again.
- **What this shows:** entry chunks help but aren't enough, and the NCD-level retrieval metric hides
  row-level misses. **Next options:** label the gold row (chunk) for list questions and score at
  that level; cap entry chunks per NCD in the top k to stop crowding; or prepend the item name to
  queries' best-matching rows. Decide whether to keep `reference` as the default meanwhile.

## 2026-12-06: Row-level labels, a cap of one list row per NCD, and plural stripping in BM25 (proposed)

- **Row-level labels:** `gold_rows` on the 5 DME-list questions (q041–q045) names the exact row each
  needs. The retrieval eval now reports `ctx_row`: the share of gold rows whose full text is in the
  context. Before this change it was 0.60 (3/5) for every retriever, matching the answer eval
  (q043 humidifier and q045 patient lift refused). The NCD-level score had said 1.00.
- **Cap on list rows:** `context.select_top` keeps at most `DEFAULT_MAX_ENTRIES` row chunks per NCD
  in the top k, and a list NCD no longer gets its "opening rules chunk" (that is just its first rows).
  Sweep (rows in context unchanged at 0.60 for every cap):

  | Cap | Hybrid: q013 rules in context | Rerank: q013 rules in context | Rerank: original 33 rules in context |
  |---|---|---|---|
  | none | no | no | 0.97 |
  | 3 | yes | no | 0.97 |
  | 2 | yes | no | 0.97 |
  | **1** | yes | **yes** | **1.00** |

  Default set to **1**. The cap fixes crowding, not row ranking.
- **Plural stripping in the BM25 tokenizer (`retrieval._stem`):** the row misses were a tokenizer
  bug. BM25 had no stemming, so "humidifier" never matched the row "Humidifiers", nor "lift" the
  row "Patient Lifts". Plural stripping only (`-ies` → `-y`, else drop a final `s`, not `ss`).
  Retrieval, cap 1, 51 answerable (before → after):
  - Hybrid: MRR 0.754 → 0.782; rows in context 0.60 → 0.80; lab-test MRR 0.73 → 0.81.
  - Rerank: MRR 0.832 → 0.842; rows in context 0.60 → 0.80; still misses PSA (q054).
  - BM25 alone, original 33: R@5 0.82 (Dec 5, no stemming) → 0.85.
- **Still missing:** q045 ("a lift to move my wife from her bed to a chair"). The query never says
  "patient", and the "lift" rows for seat lifts and bed lifters rank above "Patient Lifts".
- **Metric note:** `ctx_opening_*` now counts list questions as misses, because list NCDs skip
  the opening chunk by design. Read it on non-list questions only.
- **Answer eval (60 training questions, $2.10,
  [result](evals/results/2026-12-06-answer-answer-v2-rerank-rules-claude-opus-5-5-medium-n60.json);
  previous run kept as `...-n60-rowchunks-nocap.json`):** answered-when-answerable 0.941 → **0.980**
  (50/51), refused-when-unanswerable 1.00 (9/9), citations 1.00 valid, cites a gold NCD 0.98;
  p50 / p95 7.7 s / 15.8 s; $0.035 per question.
  - Fixed: q013 (hospital bed, the crowding regression) and q043 (room humidifier, the tokenizer bug).
  - Still refused: q045 (patient lift), as the retrieval eval predicted.
  - Still wrong though counted as answered: q054 (PSA for urinary symptoms) is answered from the
    screening-PSA NCD; the reranker drops the diagnostic PSA NCD (190.31). Substantively 49/51.
  - No other question changed outcome; q014 and q015 changed which NCDs they cite.

## TODO: decisions you own next

- [ ] Confirm the model after the first eval run, or try Sonnet 5.5 / Haiku 5.5 on the same questions
- [ ] Faithfulness judge: which model grades, and how many hand labels to check it against
- [ ] Reranker or weighted RRF for the TAVR failure and the MRR drop
- [ ] How the LLM judge is checked against your hand labels
