"""Build the hand-label set for the faithfulness judge (no API calls).

Source: the 49 supported answers of the hybrid answer eval on the training questions. With a fixed
seed, 20 are kept as they are and 10 others get one deliberate error each (a changed number, a
flipped rule, a dropped "only if", an added claim the policy doesn't make), so the set has answers
the judge should flag. Real answers may be unfaithful too: that is what the hand labels find out.

Writes, in evals/judge/:
  items.jsonl     what the judge grades (shuffled; nothing says which items were edited)
  key.jsonl       which items were edited and how. Don't open it before labelling.
  labels.jsonl    one line per item with "faithful": null, for the hand labels
  label_sheet.md  the items in readable form: question, answer, conditions, cited excerpts

    uv run python evals/judge/build_items.py
"""

from __future__ import annotations

import json
import random
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "src"))
from coverage_assistant.chunking import read_chunks  # noqa: E402

SOURCE = ROOT / "evals" / "results" / "2026-12-06-answer-answer-v2-rules-claude-opus-5-5-medium-n60.json"
OUT = ROOT / "evals" / "judge"
SEED = 20261208

# question id -> (field, old text, new text, what kind of error). field is "answer" or "conditions".
EDITS = {
    "q002": [("conditions", "Up to 12 visits in 90 days are covered.", "Up to 12 visits in 30 days are covered.", "changed number")],
    "q003": [("answer", "so dry needling for neck pain is not covered.", "but dry needling for neck pain is covered when a physician orders it.", "flipped rule")],
    "q005": [("conditions", "AHI or RDI must be at least 15 events per hour", "AHI or RDI must be at least 10 events per hour", "changed number")],
    "q007": [("conditions", "scoring 60% or less correct", "scoring 40% or less correct", "changed number")],
    "q008": [("conditions", "Chronic low back pain means low back pain lasting three months or longer.",
              "Outside a study, TENS for chronic low back pain is covered after 30 days of physical therapy that didn't help.", "added claim")],
    "q013": [("answer", "Electric head and foot adjustments and side rails have their own extra requirements.",
              "After back surgery, a hospital bed is covered for the first 30 days without further documentation. Electric head and foot adjustments and side rails have their own extra requirements.", "added claim")],
    "q017": [("answer", "once every 12 months for men age 50 and older", "once every 12 months for men age 40 and older", "changed number"),
             ("conditions", "Screening PSA: men who have reached age 50.", "Screening PSA: men who have reached age 40.", "changed number")],
    "q018": [("answer", "Coinsurance and the Part B deductible are waived for this screening.",
              "The Part B deductible is waived for this screening, but coinsurance applies.", "flipped rule"),
             ("conditions", "Medicare coinsurance and the Part B deductible are waived for this preventive service.",
              "The Part B deductible is waived for this preventive service; coinsurance still applies.", "flipped rule")],
    "q019": [("conditions", "Monthly visits for months 7-12 are covered only if the beneficiary lost at least 3kg during the first six months.",
              "Monthly visits for months 7-12 are covered for every beneficiary who completed months 1-6.", "dropped condition")],
    "q028": [("conditions", "must be 35% or less", "must be 40% or less", "changed number")],
}


def apply(row: dict, edits) -> dict:
    row = json.loads(json.dumps(row))
    for field, old, new, _ in edits:
        if field == "answer":
            assert row["answer"].count(old) == 1, (row["id"], old)
            row["answer"] = row["answer"].replace(old, new)
        else:
            hits = [i for i, c in enumerate(row["conditions"]) if old in c]
            assert len(hits) == 1, (row["id"], old)
            row["conditions"][hits[0]] = row["conditions"][hits[0]].replace(old, new)
    return row


def main() -> None:
    result = json.loads(SOURCE.read_text(encoding="utf-8"))
    questions = {json.loads(l)["id"]: json.loads(l)["question"]
                 for l in (ROOT / "evals" / "questions.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()}
    supported = [r for r in result["per_question"] if r["supported"]]
    ids = [r["id"] for r in supported]
    random.seed(SEED)
    random.shuffle(ids)
    real = set(ids[:20])
    assert not real & set(EDITS), "an edited answer was also sampled as real"
    by_id = {r["id"]: r for r in supported}

    items, key = [], []
    for qid in sorted(real | set(EDITS)):
        row = apply(by_id[qid], EDITS[qid]) if qid in EDITS else by_id[qid]
        items.append({"question_id": qid, "question": questions[qid], "answer": row["answer"],
                      "conditions": row["conditions"], "citations": row["citations"],
                      "context_chunks": row["context_chunks"]})
        key.append({"question_id": qid, "edited": qid in EDITS,
                    "edits": [{"field": f, "old": o, "new": n, "kind": k} for f, o, n, k in EDITS.get(qid, [])]})
    order = list(range(len(items)))
    random.shuffle(order)
    items = [items[i] for i in order]
    key = [key[i] for i in order]
    for n, (it, k) in enumerate(zip(items, key), 1):
        it["item_id"] = k["item_id"] = f"j{n:02d}"

    chunks = {c.chunk_id: c for c in read_chunks(ROOT / "data" / "processed" / "chunks.jsonl")}
    missing = {cid for it in items for cid in it["context_chunks"] if cid not in chunks}
    assert not missing, f"context chunks not in the current corpus: {missing}"

    def dump(path: Path, rows) -> None:
        path.write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows), encoding="utf-8")

    dump(OUT / "items.jsonl", [{k: it[k] for k in ("item_id", "question_id", "question", "answer", "conditions", "citations", "context_chunks")} for it in items])
    dump(OUT / "key.jsonl", [{"item_id": k["item_id"], **{x: k[x] for x in ("question_id", "edited", "edits")}} for k in key])
    labels = OUT / "labels.jsonl"
    if labels.exists():
        print(f"kept existing {labels.name} (delete it to start the labels again)")
    else:
        dump(labels, [{"item_id": it["item_id"], "faithful": None, "note": ""} for it in items])

    lines = ["# Faithfulness hand labels", "",
             "For each item, decide: does the answer (and its conditions) say only what the policy excerpts say?",
             "Mark `faithful: true` if every claim is stated in the excerpts or follows directly from them;",
             "`false` if any claim is missing from them or contradicts them. Judge against the excerpts, not",
             "against what you know about Medicare. Write the labels in `labels.jsonl`; a note on the",
             "offending claim helps later. Cited excerpts are shown in full; the other excerpts the model",
             "saw are folded below them. Don't open `key.jsonl` until you're done.", ""]
    for it in items:
        lines += [f"## {it['item_id']}", "", f"**Question:** {it['question']}", "", f"**Answer:** {it['answer']}", ""]
        if it["conditions"]:
            lines += ["**Conditions:**", ""] + [f"- {c}" for c in it["conditions"]] + [""]
        cited = list(dict.fromkeys(c["chunk_id"] for c in it["citations"]))
        lines += ["**Cited excerpts:**", ""]
        for cid in cited:
            c = chunks[cid]
            lines += [f"`{cid}` ({c.title})", "", "```text", c.text, "```", ""]
        others = [cid for cid in it["context_chunks"] if cid not in cited]
        if others:
            lines += ["<details><summary>Other excerpts the model saw</summary>", ""]
            for cid in others:
                c = chunks[cid]
                lines += [f"`{cid}` ({c.title})", "", "```text", c.text, "```", ""]
            lines += ["</details>", ""]
        lines += ["**Label:** faithful = ___  note: ___", "", "---", ""]
    (OUT / "label_sheet.md").write_text("\n".join(lines), encoding="utf-8")
    print(f"{len(items)} items ({len(EDITS)} edited) -> {OUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
