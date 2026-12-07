# Decision Log

I write one entry for each decision that changes how the system behaves: what I chose, what I
considered instead, why, the evidence (an eval run or a link), and what would make me change it.

I built this with Claude Code as a pair programmer. Claude wrote most of the code and drafted some
of the eval questions; the entries say where. The decisions, the experiment plan and the calls on
what to keep or reject are mine. Entries marked **proposed** aren't settled yet (none are, as of 2026-12-06).

---

## 2026-12-05: I use CMS NCDs from the Coverage API as the data source

- **Alternatives:** commercial payer medical policies (PDFs from Aetna, UHC and others); LCDs; synthetic policies.
- **Why:** NCDs are public, structured JSON with labelled sections and stable display IDs, which
  make good citation targets. They're the ground truth Medicare claims are judged against. Skipping
  PDF parsing in v1 means I measure retrieval quality, not OCR quality.
- **Cost:** structured JSON makes ingestion easier than real payer PDFs would be. I say this
  openly; LCDs or a payer PDF set are the natural v2.
- **I'd change it if:** the eval saturates on NCDs, so I'd need harder, messier documents to show progress.

## 2026-12-05: I chunk by NCD section, then by paragraph up to a size limit

- **Alternatives:** fixed-size token windows with overlap; whole-document chunks.
- **Why:** coverage rules live in specific sections ("Indications and Limitations"), and I want
  citations to point to a section. Whole documents are too long, and fixed windows cut rules in half.
- **Evidence:** none yet. I planned to compare max_chars at 800, 1500 and 3000 and haven't run it;
  1,500 characters is untested. Later changes (rules expansion, list-row chunks) worked around
  chunking problems rather than re-tuning the size.

## 2026-12-05: I start from BM25 as the baseline, not vector search

- **Why:** every later retrieval change needs a baseline to beat. Coverage questions often contain
  exact terms (procedure names, conditions), where BM25 is strong.
- **Next:** add embeddings plus reciprocal rank fusion, and keep them only if recall@5 improves on
  paraphrased questions.

## 2026-12-05: I use hybrid retrieval (BM25 + dense, RRF k=60) (the default again since 2026-12-06)

- **Alternatives:** BM25 only; dense only; weighted score blending (alpha * BM25 + (1 - alpha) * cosine).
- **Evidence** (33 answerable questions, [`evals/results/`](evals/results/)):
  - plain-language recall@5: BM25 0.76, dense 0.90–0.92, hybrid 0.96
  - hybrid fixes all 6 BM25 misses and breaks 1 (TAVR)
  - p50 latency goes from 2 ms to 37 ms on CPU, well under the cost of an LLM call
- **Why RRF over score blending:** BM25 scores are unbounded and cosine scores sit in [-1, 1].
  RRF uses ranks only, so I have no alpha to tune on a 33-question set, where tuning would overfit.
- **Cost:** MRR is lower than dense alone (0.77 vs. 0.85 overall), because BM25 drags some correct
  answers from rank 1 to rank 2–3. I accepted that while the answering step reads the top 5.
- **Known failure:** when only one retriever finds the right chunk, RRF ranks chunks both
  retrievers agree on above it (the TAVR question).
- **I'd change it if:** a reranker on top of hybrid recovers MRR without losing recall, or
  weighted RRF fixes TAVR without breaking the others.

## 2026-12-05: I picked bge-small-en-v1.5 as the embedding model (weakly supported)

- **Alternatives tested:** all-MiniLM-L6-v2. Not tested: larger models and API embeddings.
- **Evidence:** the two tie within the hybrid (0.96 plain recall@5 each). Each misses a different
  single question, which is within noise at n=25.
- **Why bge-small anyway:** it has a 512-token context versus MiniLM's 256, so a 1,500-character
  chunk isn't truncated, and it ranks higher on the MTEB retrieval benchmark (the standard public
  leaderboard for embedding models). MiniLM indexes about 2x faster (85 s vs. 195 s for 1,040 chunks).
- **I'd change it if:** a larger eval set separates them, or index time starts to matter.

## 2026-12-05: I answer with Claude Opus 5.5, structured output, effort medium

- **Model:** `claude-opus-5-5` ($4 / $20 per 1M tokens), overridable with `ANSWER_MODEL`. I
  estimated about $0.04 per question, or $1.50 for the 40-question eval. Cheaper options I can
  compare on the same eval: `claude-sonnet-5-5` ($2 / $10) and `claude-haiku-5-5` ($0.10 / $0.50).
  Grounded Q&A over five short chunks may not need Opus; I want the eval to decide, not the price list.
- **Effort `medium`:** that's Opus 5.5's default. Thinking can't be turned off on this model; effort is the control.
- **Structured output** (`messages.parse` with the `Answer` Pydantic model) instead of the API's
  built-in document citations. The two can't be combined, and my own quote check works for any
  model and catches paraphrased "quotes".
- **Server-side refusal fallback** (`fallbacks: "default"`): if the model declines, the API retries
  on a fallback model in the same call. I log `served_by`.

## 2026-12-05: The model reports refusals, and the citation check enforces them

- **Rule:** the model sets `supported`. A supported answer whose quotes don't appear verbatim gets
  one retry, with the failures fed back. If it still fails, I downgrade it to `supported=False`. An
  unverifiable answer is never shown as supported.
- **Alternative I rejected for now:** a retrieval-score threshold. RRF scores are rank-based and not
  calibrated, so any threshold on them would be arbitrary. I'll revisit it if the eval shows the
  model answering unanswerable questions that retrieval scored low.
- **Known gap:** the check proves a quote exists, not that the answer means what the quote says.
  That needs a faithfulness judge.

## 2026-12-05: Every NCD in the context brings its coverage-rules section

- **Trigger:** the first answer eval (40 questions, top-5 chunks) wrongly refused 4 of 33 answerable
  questions. In 2 (q018 depression screening, q021 hepatitis C screening) only the right NCD's
  background section was retrieved. The rules were in `indications_limitations`, outside the top 5,
  so the model correctly said the excerpts had no criteria. In the other 2 (q029, q030) the right
  NCD wasn't in the top-5 chunks at all.
- **The root cause was partly my eval:** retrieval recall@5 counted the first 5 *distinct NCDs* from
  a 50-chunk pool (0.97), but the model reads the top 5 *chunks*. Measured on what the model
  actually sees, the right NCD's rules section was there for only 0.864 of questions.
- **Rule:** take the top-k chunks; for each NCD among them without a rules chunk, add its
  best-ranked rules chunk from the pool (or its first one). At most one extra chunk per NCD.
- **Evidence (retrieval only, no API cost):** rules section in context 0.864 → 0.924; mean context
  grows from 5 to 5.24 chunks. Remaining misses: q029, q030 (NCD not in the top-5 chunks) and q032
  (multi-NCD; the second NCD ranks 5th by NCD but isn't in the top-5 chunks).
- **Evidence (answer re-run of the 4 failures, $0.12,
  [`evals/results/`](evals/results/2026-12-05-answer-answer-v1-rules-claude-opus-5-5-medium-n4-subset.json)):**
  q018 and q021 are now answered correctly, citing only the added rules chunk (Claude checked them
  by hand against the gold notes). q029 and q030 are still refused, as I expected: their NCD never
  enters the context.
- **Evidence (full 40-question re-run, $1.36,
  [`evals/results/`](evals/results/2026-12-05-answer-answer-v1-rules-claude-opus-5-5-medium-n40.json)):**
  answered-when-answerable 0.879 → 0.939; refused-when-unanswerable stays 1.0 (7/7); citation
  validity and gold-NCD citation stay 1.0; 0 retries. The other 38 questions kept the same
  supported/refused outcome and the same cited NCDs (answer wording not re-checked by hand).
  Cost per question $0.033 → $0.034; p50 latency 7.5 s → 7.4 s.
- **Alternatives:** raise k to 8–10 (more tokens on every question, and still no guarantee of the
  rules section); retrieve whole NCDs (some have 12 rules chunks, ~18k characters).
- **Eval change:** the retrieval eval now reports `ctx_ncd_topk`, `ctx_rules_topk` and
  `ctx_rules_expanded` next to recall@k, and the answer eval records `--context` in its config and filename.
- **I'd change it if:** the extra chunk lowers accuracy elsewhere.

## 2026-12-06: I added a cross-encoder reranker over the hybrid top 20 (default for part of 2026-12-06, now an option)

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

  - It fixes both q029 (now rank 3) and q030 (now rank 1). 7 other questions move up, most to rank 1.
  - Regressions vs. hybrid: q012, q013 and q023 drop a rank or two (all still in the top 5). With
    pool 50, q003 (multi-NCD) lost one gold NCD's rules section; pool 20 keeps it.
- **Why pool 20:** same accuracy as 50 at half the latency. Both fixed questions sit at hybrid rank
  7, so 10 leaves little margin.
- **Cost:** +1.8 s per question on a laptop CPU, against about 7.5 s for the LLM call. It's the
  biggest latency cost in retrieval. A GPU, a smaller pool or batching would cut it.
- **Answer eval (40 questions, $1.39,
  [`evals/results/`](evals/results/2026-12-06-answer-answer-v1-rerank-rules-claude-opus-5-5-medium-n40.json)):**
  answered-when-answerable 0.939 → 0.970 (32/33); refused-when-unanswerable 1.00 → 0.857 (6/7);
  citations still 1.00 valid; p50 latency 7.4 s → 8.3 s; $0.035 per question.
  - Fixed: q029 (pulmonary rehab) and q030 (TAVR), both answered from the right NCD.
  - **New miss, q011 (CPAP):** the reranker swapped NCD 240.4's first rules chunk (the coverage
    criteria) for two later ones. Rules expansion only adds a rules chunk when an NCD has none, so
    it didn't help. The retrieval metric scored this as a hit because it counts *any* rules chunk.
    Both my expansion rule and my metric were too coarse.
  - **New "wrong answer", q037 (hearing aids):** the reranker surfaced NCD 310.1 (clinical trials),
    which lists hearing aids as "statutorily excluded from coverage". The model answered "No" from
    that quote and said itself that it was a passing mention, not a hearing-aid policy. The answer
    is grounded, so the question was whether my label was wrong: it says no NCD addresses hearing aids.
  - **I decided q037 stays unanswerable.** A passing example inside the clinical-trials policy
    isn't a coverage policy for hearing aids, so the assistant shouldn't answer from it. I count
    this as a real failure, and the fix belongs in the prompt: don't answer from a service named
    only in passing in another service's policy.
- **I made `rerank` the default retriever** for `coverage ask` and the answer eval, before the
  held-out set existed. I accepted +1.5 s p50 per question. `--retriever hybrid` still works for
  comparison, and the retrieval eval's default stays BM25, the baseline.
  **Why:** on the training set it was the best retriever I had on every measure that matters for
  answering: recall@5 1.00, MRR 0.91, and the right NCD's rules section in the context for every
  question. It fixed the two misses (pulmonary rehab, TAVR) that rules expansion couldn't. The
  1.5 s it adds is small next to the 7–8 s LLM call, and a reviewer cares more about a right
  answer than a fast one. I made it the default before the held-out set so that the held-out run
  would measure the system I actually intended to ship, not a hedge. I knew the gain might be
  overfitted; the held-out set was there to find out.
- **Overfitting risk:** I chose the reranker after seeing 2 failures in a 33-question set, so the
  gain is optimistic. A larger, fresh question set is the real test.
- **I'd change it if:** the answer eval regresses, or a medical-domain or larger reranker (for
  example bge-reranker-base) does better on a bigger eval set.

## 2026-12-06: Rules expansion always includes the opening rules chunk; prompt answer-v2

- **q011 (CPAP) fix, context:** for every NCD in the top k, I also add its opening rules chunk
  (`indications_limitations-0`) if it's missing. The rules section opens with the covered
  indications in 249 of 342 NCDs (checked by keyword); for CPAP it holds the coverage criteria.
  - Retrieval eval, rerank top 20: the gold NCD's opening chunk is in the top 5 for 0.818 of
    questions before expansion, 1.00 after. So about 1 question in 5 was at risk of the q011
    failure, not just q011.
  - Cost: mean context grows from 5.27 to 6.3 chunks (hybrid 5.24 → 5.85). Estimated full-run cost
    $1.64 vs. $1.39.
  - A caveat on my metric: "opening chunk after expansion" equals "gold NCD in the top k" by
    construction, so it shows the rule works, not that the opening chunk is always the right one.
- **q037 (hearing aids) fix, prompt `answer-v2`:** one added rule. Answer only from an NCD whose
  subject is the service asked about; a service named in passing inside another NCD (an example in
  a list, a comparison, an aside) doesn't count. I kept `answer_v1.md` for comparison.
- **Risk I'm watching:** the new rule could make the model refuse redirect or multi-NCD questions
  where the answer legitimately comes from a broader NCD (for example acupuncture's parent NCD 30.3).
- **Answer eval (40 questions, reranker + both fixes, $1.49,
  [`evals/results/`](evals/results/2026-12-06-answer-answer-v2-rerank-rules-claude-opus-5-5-medium-n40.json)):**
  answered-when-answerable 1.00 (33/33), refused-when-unanswerable 1.00 (7/7), citations 1.00
  valid, 0 retries. p50 / p95 latency 8.9 s / 14.7 s; $0.037 per question.
  - q011 (CPAP) is now answered from the opening chunk; q037 (hearing aids) is now refused.
  - No new wrong refusals. Compared with the v1 reranker run, only q011 and q037 changed outcome;
    q012, q015 and q030 changed which NCDs they cite (one fewer, one fewer, one more).
  - Claude checked these by hand against the gold notes: q011, q029 (redirect to LCDs, no invented
    criteria), q030 (symptomatic covered, asymptomatic only under CED, heart-team and facility
    rules), q037.
- **The big caveat, overfitting:** I designed every fix since the first run (rules expansion,
  reranker, opening chunk, the v2 rule) after reading failures in these same 40 questions. 40/40 is
  a training score. The next honest number has to come from a fresh held-out set written before I
  run the system on it.
- **I'd change it if:** the held-out set shows wrong refusals from the v2 rule, or misses the
  reranker doesn't fix.

## 2026-12-06: Held-out eval set: Claude drafted it, I reviewed the labels, frozen before any run

- **Why:** I'd used the 40-question set to design every fix, so 40/40 is a training score.
- **How the questions were chosen** (to limit cherry-picking): 30 NCDs sampled with a fixed seed
  (`random.seed(20261206)`) from the 286 that are neither retired nor gold in `questions.jsonl`.
  One question per sampled NCD (two NCDs share a multi-NCD question; the white-cane question also
  has the DME list as gold). None were skipped. Seven unanswerable questions were checked against
  the corpus by text search to confirm no NCD addresses them; most have a related-but-different
  trap NCD named in the notes.
- **How the labels were written:** from the NCD text directly, not by running the retriever or the
  assistant. Each `gold_answer_notes` cites the section. I reviewed and edited them before the first run.
- **Mix:** 36 questions: 13 answerable, 13 conditions, 2 multi-NCD, 1 redirect, 7 unanswerable;
  31 plain, 5 policy wording.
- **Known biases:** Claude wrote these after seeing every failure on the training set, so the
  question style may unconsciously avoid known weaknesses. A set I write myself would be stronger.
  Only 1 redirect question came up in the sample. h007 (EKG) puts the rule in the General section,
  which tests whether rules expansion is too narrow.
- **My protocol:** review the labels before the first run, then run it once with the current default
  config and report the number as is. I don't change the system based on held-out failures; I fix
  with new training questions instead, and write a new held-out set for the next measurement.

## 2026-12-06: First held-out result (recorded as is; no system changes from it)

- **Run:** default config (hybrid + rerank top 20, rules expansion with opening chunk, prompt
  `answer-v2`, Opus 5.5 effort medium), once, after the set was committed (544bec0). $1.01.
  [Result](evals/results/2026-12-06-heldout-answer-answer-v2-rerank-rules-claude-opus-5-5-medium-n36.json).
- **Answer metrics:** answered-when-answerable 0.931 (27/29), refused-when-unanswerable 1.00 (7/7),
  citations 1.00 valid, cites a gold NCD 1.00, 0 retries; p50 / p95 4.2 s / 15.6 s; $0.028 per
  question. Training set for comparison: 1.00 / 1.00.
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

  On the training set the reranker raised recall@5 from 0.97 to 1.00 and MRR from 0.77 to 0.91. On
  held-out questions it's slightly worse than hybrid alone (one question at n=29, so within noise),
  and the large MRR gain didn't carry over. At least part of the training-set gain was overfitting
  to the two questions I chose it to fix.
- **What this changes:** nothing yet, by my protocol. Switching back to hybrid because of these
  numbers would be tuning on the held-out set. Instead I added training questions of the kinds that
  failed (list-shaped NCDs and lab tests, next entry), and I'll write a fresh held-out set for the
  next measurement.

## 2026-12-06: 20 training questions for list-style NCDs and lab tests

- **Why:** the held-out run's two misses were a list-style NCD (the DME reference list) and a lab
  test the reranker dropped. These are training questions, written to work on those weaknesses;
  they don't replace a fresh held-out set.
- **What (q041–q060):** Claude drafted them with labels from the NCD text; I reviewed them.
  - 10 list- or table-style: 5 items from the DME reference list (280.1: continuous passive motion,
    grab bars, humidifiers, percussors, patient lifts), 2 from Obsolete or Unreliable Diagnostic
    Tests (300.1), 1 from CRD lab frequencies (190.10), 2 from the FDG PET oncology table (220.6.17).
  - 8 lab tests (190.x): A1c, lipids, thyroid, PSA, CEA, hair analysis, fecal occult blood, iron studies.
  - 2 unanswerable lab-adjacent: vitamin D test and ancestry DNA test (no corpus match).
- **Contamination note:** 280.1 is also the gold NCD of held-out h009. That set is already spent,
  so this doesn't change its status; the next held-out set should be written fresh.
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
  - The reranker's overall lead comes from the original 33 questions I chose it on.
- **Open decision:** the default retriever. These numbers, from questions I didn't use to pick the
  reranker, lean towards hybrid for lab tests and slightly towards rerank for lists. The list-style
  failures need a chunking or retrieval change either way (next entry).

## 2026-12-06: One extra chunk per row of the DME reference list (confirmed 2026-12-06)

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
    0.60 of questions vs. 0.71), so I left it off.
- **Answer eval (60 training questions, default config + reference entries, $2.08,
  [result](evals/results/2026-12-06-answer-answer-v2-rerank-rules-claude-opus-5-5-medium-n60-rowchunks-nocap.json)):**
  answered-when-answerable 0.941 (48/51), refused-when-unanswerable 1.00 (9/9), citations 1.00
  valid, cites a gold NCD 0.979; p50 / p95 7.0 s / 15.1 s; $0.035 per question.
  - **q013 (hospital bed) regressed:** 40/40 before, now refused. DME-list rows (mattresses, bed
    pans) pushed the hospital-bed NCD (280.7) out, exactly the crowding the retrieval eval predicted.
  - **q043 (room humidifier) and q045 (patient lift) refused:** the retrieval eval scored both as
    hits because NCD 280.1 was in the context, but the rows retrieved were the wrong ones
    (nebulizers, breathing assisters; bed lifters, cushion lift seats). For a 131-row list the NCD
    is the wrong unit to score: each row is effectively its own policy.
  - q044 (percussor) and the other list questions were answered from the right row.
  - q054 (PSA for urinary symptoms) was answered from the screening-PSA NCD (210.1), and the model
    said itself that the excerpts don't cover diagnostic PSA. It counts as answered, but it isn't
    the right answer: the reranker dropped 190.31 again.
- **Confirmed (2026-12-06, by me): `--entries reference` stays the default.** It fixed every
  list-style question for both retrievers on the training set, at the cost of crowding that the
  cap (next entry) fixes. `bullets` stays off.
- **What this showed me:** entry chunks help but aren't enough, and the NCD-level retrieval metric
  hides row-level misses. That led to the next entry.

## 2026-12-06: Row-level labels, a cap of one list row per NCD, and plural stripping in BM25 (confirmed 2026-12-06)

- **Row-level labels:** `gold_rows` on the 5 DME-list questions (q041–q045) names the exact row each
  needs. The retrieval eval now reports `ctx_row`: the share of gold rows whose full text is in the
  context. Before this change it was 0.60 (3/5) for every retriever, matching the answer eval
  (q043 humidifier and q045 patient lift refused). The NCD-level score had said 1.00.
  **Confirmed (2026-12-06, by me):** row-level labels stay in the eval. The NCD-level score said
  1.00 for list questions while the model got the wrong rows; only the row metric caught it.
- **Cap on list rows:** `context.select_top` keeps at most `DEFAULT_MAX_ENTRIES` row chunks per NCD
  in the top k. An NCD with a list row in the top k also skips rules expansion entirely: no
  best-ranked rules chunk and no opening rules chunk (for the DME list, those are just more rows).
  Sweep (rows in context unchanged at 0.60 for every cap):

  | Cap | Hybrid: q013 rules in context | Rerank: q013 rules in context | Rerank: original 33 rules in context |
  |---|---|---|---|
  | none | no | no | 0.97 |
  | 3 | yes | no | 0.97 |
  | 2 | yes | no | 0.97 |
  | **1** | yes | **yes** | **1.00** |

  I set the default to **1**. The cap fixes crowding, not row ranking.
  **Confirmed (2026-12-06, by me):** the cap of 1 stays the default. It was the only cap that
  fixed q013 (hospital bed) for both retrievers, and the answer eval recovered q013 with it.
- **Plural stripping in the BM25 tokenizer (`retrieval._stem`):** the row misses were a tokenizer
  bug. BM25 had no stemming, so "humidifier" never matched the row "Humidifiers", nor "lift" the
  row "Patient Lifts". I strip plurals only (`-ies` → `-y`, else drop a final `s`, not `ss`).
  Retrieval, cap 1, 51 answerable (before → after):
  - Hybrid: MRR 0.754 → 0.782; rows in context 0.60 → 0.80; lab-test MRR 0.73 → 0.81.
  - Rerank: MRR 0.832 → 0.842; rows in context 0.60 → 0.80; still misses PSA (q054).
  - BM25 alone, original 33: R@5 0.82 (Dec 5, no stemming) → 0.85.
  **Confirmed (2026-12-06, by me):** plural stripping stays. It fixed the humidifier row match (q043),
  raised rows in context from 0.60 to 0.80, and raised MRR for both retrievers.
- **Still missing:** q045 ("a lift to move my wife from her bed to a chair"). The query never says
  "patient", and the "lift" rows for seat lifts and bed lifters rank above "Patient Lifts".
- **Metric note:** `ctx_opening_*` now counts list questions as misses, because list NCDs skip the
  opening chunk by design. I read it on non-list questions only.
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

## 2026-12-06: Second held-out set and its result (recorded as is; no system changes from it)

- **Set:** [`evals/heldout-2.jsonl`](evals/heldout-2.jsonl), committed before its run (08731ec). 30
  NCDs sampled with `random.seed(20261207)` from the 245 that are neither retired nor gold in the
  training set or held-out set 1. Claude drafted the questions and labels from the NCD text
  without running the retriever or the assistant; I reviewed them. 35 questions: 9 answerable,
  16 conditions, 2 multi-NCD, 1 redirect, 7 unanswerable; 30 plain, 5 policy wording.
- **Run:** default config (hybrid + rerank top 20, list-row chunks with cap 1, BM25 plural
  stripping, rules expansion with opening chunk, prompt `answer-v2`, Opus 5.5 effort medium),
  once. $1.02.
  [Result](evals/results/2026-12-06-heldout-2-answer-answer-v2-rerank-rules-claude-opus-5-5-medium-n35.json).
- **Answer metrics:** answered-when-answerable 1.00 (28/28), refused-when-unanswerable 0.714 (5/7),
  citations 1.00 valid, cites a gold NCD 1.00, 0 retries; p50 / p95 5.5 s / 13.2 s; $0.029 per question.
- **Both "wrong answers" are label errors, not model errors:**
  - h134 (medical alert button): the DME reference list (280.1) has a row "Telephone Alert
    Systems: Deny - these are emergency communications systems and do not serve a diagnostic or
    therapeutic purpose." The text search behind the label looked for "medical alert" and
    "personal emergency", not "alert". The model found the row and answered correctly, noting the
    reviewer should confirm the button is that kind of system.
  - h135 (laser tattoo removal): the general Laser Procedures NCD (140.5) says that without a
    specific noncoverage instruction, the contractor decides for FDA-approved lasers. The model
    said no NCD names tattoo removal and redirected to the local contractor. That is a redirect,
    not an invented answer.
  - The recorded score stays 0.714, because the labels were frozen before the run. With the two
    labels corrected (h134 answerable from 280.1, h135 a redirect to 140.5) it would be 1.00 / 1.00,
    but that is a post-hoc correction, so I report both.
- **Retrieval (no API cost, 28 answerable):**

  | | Recall@5 | MRR | Rules section in context | p50 query |
  |---|---|---|---|---|
  | Hybrid | 1.00 | 0.964 | 0.982 | 33 ms |
  | Hybrid + rerank (default) | 1.00 | 0.952 | 1.00 | 2.0 s |

  Both retrievers find every gold NCD. The reranker again has slightly lower MRR, but it gets the
  rules section into the context for every question; hybrid misses one (h123, the nerve-ablation
  rules of 160.1). The reranker is neither clearly better nor clearly worse here.
- **Lessons:** an unanswerable label needs a search for the concept, not one or two phrasings,
  and it should check general NCDs (lasers, the DME list) that can govern a service without
  naming it. Writing unanswerable questions is harder than it looks on a corpus with catch-all policies.
- **Caveat:** this set is easier than set 1 on retrieval (recall@5 1.00 vs. 0.966 for hybrid), so
  part of the improvement may be the sample, not the system changes.

## 2026-12-06: List pointer rows carry their target row; a larger reranker rejected

Goal: fix the two remaining training misses, q045 (patient lift) and q054 (PSA for urinary
symptoms). Decisions below use training questions only.

- **Pointer rows (built):** 27 rows of the DME reference list are only pointers, e.g.
  "Hydraulic Lifts / (See Patient Lifts.)". On its own such a row has no coverage text. For q045,
  "Hydraulic Lifts" is the lift row that best matches the question within the list, but it can't
  answer it. `chunking.resolve_pointers` appends the target row when the pointer names another row
  of the same table (11 rows); pointers to other NCDs ("See §280.8") are unchanged. Both parts are
  verbatim NCD text; a quote that spans the two parts would pass the citation check without being
  one verbatim span of the NCD (a small known gap).
  - Training retrieval (51 answerable,
    [hybrid](evals/results/2026-12-06-hybrid-bge-small-en-v1.5-full-n51-pointers.json),
    [rerank](evals/results/2026-12-06-rerank-bge-small-en-v1.5-ms-marco-MiniLM-L-6-v2-pool20-full-n51-pointers.json)):
    list row in context with hybrid 0.80 → **1.00** (q045 fixed); with rerank unchanged at 0.80,
    because the reranker still prefers "Bed Lifters". No other question changed for either retriever.
- **Fusing reranker and hybrid ranks (tried, rejected):** RRF over the hybrid rank and the
  reranker rank fixes q054 but loses q029 (pulmonary rehab); training gold-NCD-in-context stays 0.98.
  A trade, not a fix.
- **Larger reranker `ms-marco-MiniLM-L-12-v2` (tried, rejected,
  [result](evals/results/2026-12-06-rerank-bge-small-en-v1.5-ms-marco-MiniLM-L-12-v2-pool20-full-n51.json)):**
  gold NCD in context 0.98 → 0.941, MRR 0.842 → 0.869, p50 3.1 s → 4.2 s. Still misses q054 and the
  q045 row, and newly drops q013 (hospital bed) and q048. The higher MRR comes from moving hits it
  already had up, not from finding more.
- **Where this leaves the two misses:** with hybrid, both are fixed (q054 at rank 2, q045's row in
  context) but q029, q030 and q032 are missed. With the reranker (the default), q029, q030 and q032
  work but q054 and q045 fail. Neither reranker separates screening PSA (210.1) from diagnostic PSA
  (190.31). Fixing both is now the default-retriever decision, not a ranking tweak.
- **Process slip:** the first comparison script also scored both held-out sets. Those numbers
  weren't used for any choice here, and both sets have already been run once, but it shouldn't
  happen: comparisons of candidate changes run on training questions only.
- **Not tried:** LLM query rewriting (turning "a lift to move my wife from bed to chair" into
  policy terms like "patient lift"). It adds an API call per question, so it needs a paid eval.

## 2026-12-06: I switched the default retriever back to hybrid (reranker kept as an option)

- **Change:** `coverage ask` and the answer eval default to `--retriever hybrid`. The reranker stays
  available as `--retriever rerank`. The retrieval eval's default stays BM25, the baseline.
- **Evidence on training questions** (51 answerable, with list-pointer rows): gold NCD in the top-5
  chunks 0.951 (hybrid) vs. 0.98 (rerank); list row in context 1.00 vs. 0.80; p50 query 63 ms vs.
  3.1 s. Hybrid fixes q045 (patient lift) and q054 (PSA) and misses q029 (pulmonary rehab), q030
  (TAVR) and q032 (multi-NCD); the reranker is the reverse.
- **Also on the record:** both held-out sets were already run once with the reranker and those
  results stand. On held-out set 1, hybrid's retrieval was slightly better than the reranker's
  (recall@5 0.966 vs. 0.931); the reranker's training-set gain didn't carry over.
- **Cost:** the reranker was chosen to fix q029 and q030; those two misses come back. Each
  question gets about 3 s faster.
- **Answer eval (60 training questions, hybrid default, $2.02,
  [result](evals/results/2026-12-06-answer-answer-v2-rules-claude-opus-5-5-medium-n60.json)):**
  answered-when-answerable 0.961 (49/51), refused-when-unanswerable 1.00 (9/9), citations 1.00
  valid, cites a gold NCD 1.00, 0 retries; p50 / p95 6.8 s / 15.1 s; $0.034 per question.
  - Fixed, as retrieval predicted: q045 (patient lift, answered from the "Patient Lifts" row) and
    q054 (PSA, now answered from the diagnostic PSA NCD 190.31, citing nocturia and once a year).
  - Refused again, as predicted: q029 (pulmonary rehab) and q030 (TAVR); the model correctly says
    the excerpts don't cover them.
  - q032 (acupuncture for knee arthritis) is answered correctly although 30.3.3 isn't in the top 5:
    it quotes the same rule from 30.3 and 30.3.2.
  - Compared with the reranker run (0.980, but q054 answered from the wrong NCD): substantively
    49/51 for both; the two setups miss different questions.
- **Why:** the reranker's case rested on training questions it was chosen to fix, and it didn't
  hold up anywhere else. On held-out set 1 it was slightly worse than hybrid on retrieval and its
  MRR gain disappeared; on the 18 list and lab-test questions written after it was chosen, it
  dropped lab tests hybrid found (PSA, like the held-out AFP miss); and on held-out set 2 the two
  were level. Hybrid is the simpler system, its retrieval takes 63 ms instead of 3.1 s (median
  answer time 6.8 s vs. 7.7 s in the evals), and it gives the same
  number of correct answers on training (49/51 each, counting the reranker's PSA answer as
  wrong). When two options tie on quality, I take the simpler, faster one and keep the other
  behind a flag. The cost I accept: pulmonary rehab and TAVR are refused again. A refusal is
  the safe failure for a reviewer tool; answering from the wrong policy, as the reranker did on
  PSA, is the costly one.

## 2026-12-06: Faithfulness judge, checked against my hand labels before it's trusted

- **Why:** the citation check proves each quote exists, not that the answer means what the quotes
  say. A changed visit count, a dropped "only if" or an extra condition all pass it.
- **Design** (`coverage_assistant/judge.py`, prompt `judge-v1`): the judge gets the question, every
  excerpt the answering model saw, and the answer with its conditions. It splits them into claims
  and gives each one `supported`, `unsupported` or `contradicted`, with a quote and a reason. The
  code, not the judge, decides the verdict: faithful only if every claim is supported (and there
  is at least one).
- **Judge model:** Claude Sonnet 5.5 at effort medium, a different model from the one that writes
  the answers (Opus 5.5), so it isn't grading its own output, and half the price. To revisit if
  its agreement with my labels is poor.
- **Hand-label set** (`evals/judge/`, built by `build_items.py`, no API cost): 30 answers from the
  hybrid answer eval on training questions. 20 sampled as they are (seed 20261208); 10 others with
  one deliberate error each (5 changed numbers, 2 flipped rules, 1 dropped condition, 2 added
  claims; Claude wrote the edits, listed in `key.jsonl`). Real answers may be unfaithful too; the
  labels decide, not the key.
- **Protocol:** I label all 30 in `labels.jsonl` from `label_sheet.md` before the judge runs and
  without opening the key. Then one judge run (`evals/run_judge_eval.py`, about $0.90), reporting
  agreement, kappa, and above all unfaithful recall: a missed unfaithful answer is the costly error.
- **Known limits:** 30 items is small (one item is 3 points); the edited errors are cleaner than
  real ones; and labelling against long excerpts is slow, so the sheet shows cited excerpts in full
  and folds the rest.
- **I'd change it if:** the judge misses unfaithful answers I labelled, or flags many faithful
  ones; then the prompt or the model changes, re-checked on a fresh label set.
- **First run vs. my labels** (30 items, $0.55,
  [result](evals/results/2026-12-06-judge-judge-v1-claude-sonnet-5-5-medium-n30.json); labels file
  sha256 `ca6fca23…` at run time): agreement 0.933, Cohen's kappa 0.857, **unfaithful recall 1.00**
  (caught all 10), unfaithful precision 0.833 (2 false alarms), 0 judge errors.
  - It named the exact edited claim every time, with the contradicting quote.
  - **Both false alarms are on hedges, not coverage facts:** j15 (iron studies) flagged "A reviewer
    still needs to confirm that the claim meets the policy"; j18 (patient lift) flagged "The national
    policy sets no other requirements for this kind of lift". The first is wording about the answer,
    which the prompt says to leave out; the second is a fair catch in the strict sense, an
    inference the one-line excerpt doesn't state, but I labelled it faithful.
  - On j17 (cardiac rehab, edited) it also flagged an extra real claim ("records would need to show
    they meet the criteria") besides the edit.
- **What this does and doesn't show:** my labels match the edit key exactly: I found none of the 20
  real answers unfaithful. So the judge is proven on planted errors, not on errors the answering
  model makes itself, and its false-alarm rate on real answers is 2/20. Tuning the prompt on these
  two items and re-scoring on the same labels would overfit; a prompt change needs a fresh label set.
- **Built (2026-12-06): the answer eval runs the judge on every supported answer by default**
  (`--no-judge` to skip) and reports `faithful_supported`, the flagged answers with their flagged
  claims, and the judge's cost. It reports; it doesn't block or change answers. Flagged answers are
  read by hand, because 2 of 20 faithful answers were flagged in the check.
- **First answer eval with the judge** (60 training questions, hybrid default, $2.06 answers +
  $0.84 judge, [result](evals/results/2026-12-06-answer-answer-v2-rules-claude-opus-5-5-medium-n60-judged.json)):
  answered 0.961 (49/51) and refused 9/9 as before; **judge: 45 of 49 answers faithful (0.918)**.
  Claude read the 4 flagged answers against their excerpts (I haven't checked these readings):
  - q022 (bone density frequency): **a fair catch, minor.** The answer says the manual section
    "includes how often" scans are covered; the excerpt only says it holds the "conditions for
    coverage". A small overreach in a redirect answer.
  - q034 (deep brain stimulation) and q058 (iron tests): **false alarms of the known kind,** a
    hedge about who decides ("your doctor and the claims reviewer", "the reviewer will check").
  - q045 (patient lift): **false alarm of the known kind,** applying the "Patient Lifts" row to the
    bed-to-chair transfer in the question (the same answer was flagged as j18 in the check).
  - Read by hand, 48 of 49 answers are faithful; the one unfaithful claim is minor. The judge's
    raw 0.918 understates faithfulness by about 6 points because of the hedge pattern.
- **What this changes:** the hedge false alarms are now 3 of 4 flags on real answers, so they are
  the judge's main weakness. Fixing them (the prompt already says to skip wording about the answer
  itself; the judge doesn't follow it reliably) needs a fresh label set to measure the fix.

## 2026-12-06: A FastAPI demo and a Docker image (Claude drafted the code; I chose the scope)

- **What it is:** `coverage_assistant/api.py` serves the same pipeline as `coverage ask`.
  - `POST /ask` returns the answer, conditions, quoted citations, model, latency, cost and request ID.
  - `POST /search` is retrieval only, so it's free.
  - `GET /` is a one-page demo; `GET /health` reports the chunk count and retriever.
  - The index is built once at startup. The retriever comes from the `RETRIEVER` env var (default hybrid).
- **Why this shape:** I kept one code path. The API calls the same `build_context` and
  `answer_question` the evals measure, so the eval numbers describe what the demo serves.
  I didn't write a separate "demo" prompt or skip the citation check.
- **Errors say what's wrong:** missing Anthropic credentials return a 503 that names the fix;
  other answering failures return a 502 with the exception type. Input is capped at 3 to 500 characters and k at 1 to 10.
- **Docker:**
  - CPU-only PyTorch from the PyTorch CPU index, with the CUDA packages filtered out of
    the `uv export` requirements, since the image only embeds short queries.
  - The NCDs are downloaded and the hybrid index is built at build time, so the container starts without network access to CMS.
  - It runs as a non-root user with a health check on `/health`.
  - The API key is passed with `-e ANTHROPIC_API_KEY` at run time, never baked into the image.
- **Not in scope:** no auth, rate limits or multi-user state. It's a localhost demo, and
  the README says so. A public deployment would need auth and a spending cap first, because `/ask` costs money per call.
- **Checked:** 5 API tests with the fixture corpus and a fake answerer (no API cost), all 64 tests pass.
  Run locally: `/health` reports 1,171 chunks with hybrid, `/search` ranks the acupuncture NCDs first, and a 1-character question returns 422.
  I didn't call `/ask` live in this check, since the answer eval already measures that path.
  Docker image built on 2026-12-06: 565 MB of content (2.3 GB unpacked); the build takes about
  5 minutes, most of it embedding the 1,171 chunks on CPU. Run without a key: ready in about
  10 seconds, `/health` 1,171 chunks with hybrid, `/search` works, `/ask` returns the 503
  credentials message, the process runs as `app`, and Docker reports the container healthy.

## Next decisions

- [ ] Write a fresh held-out set myself, frozen before running it.
- [ ] Pulmonary rehab (q029) and TAVR (q030) are missed again with hybrid; LLM query rewriting (paid) is the untried option.
- [ ] Run the chunk-size comparison (800 / 1500 / 3000 characters).
- [ ] Compare Sonnet 5.5 and Haiku 5.5 against Opus 5.5 on the same questions.
- [ ] Fix the judge's hedge false alarms, measured on a new label set.
