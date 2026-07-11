# Chopper Eval Checklist

Ten pass/fail checks, four categories. A draft **ships only when all 10 pass**. This file is the contract between the writer and the grader — it should never need the conversation history to be applied, just the draft text itself (plus the original intake answers, to check check #9).

Each check below has: what it's checking, and a concrete pass/fail cue so grading is consistent across runs and across different agents.

---

## Introduction (3 checks)

**1. Hook lands immediately.**
Pass: the first 1-2 sentences are a concrete moment, a specific number, or a sharply stated problem — something that couldn't have been written about any project.
Fail: the opening summarizes what the project is/does, or could be copy-pasted onto a different project unchanged.

**2. No throat-clearing opener.**
Pass: no variant of "In today's world...", "This project is about...", "Excited to share...", "Have you ever wondered...", "I'm thrilled to announce..." in the first paragraph.
Fail: any of the above (or a close paraphrase) appears.

**3. Reader knows why this exists, fast.**
Pass: within the first two short paragraphs, a reader with zero context understands the problem or itch that motivated the project.
Fail: the "why" is buried past the build details, or never stated at all.

## Voice (3 checks)

**4. No inflated/promotional language.**
Pass: free of words like "revolutionary," "seamless," "cutting-edge," "game-changing," "state-of-the-art," "next-generation" used as unearned adjectives.
Fail: one or more of these appears without being immediately justified by a specific fact.

**5. No AI-tell patterns.**
Pass: no em-dash overuse (more than ~2 in the piece), no rule-of-three padding lists, no vague uncited attribution ("many developers believe...", "it's widely known that..."), no negative-parallelism constructions ("it's not just X, it's Y").
Fail: any of these patterns shows up more than once.

**6. Reads like a specific person, not a template.**
Pass: tone is confident and plain, consistent with how the user actually talks in the intake conversation; sentence rhythm varies; it would be recognizable as "written by this person" if you saw it next to their other writing.
Fail: could be swapped onto a different project/person with only nouns changed and nothing would feel off.

## Substance (3 checks)

**7. At least one concrete specific detail.**
Pass: contains a real number, a named technical decision, or a described moment (something broke, something got debugged, a specific tradeoff) — not just "improved performance" or "used modern tools."
Fail: every claim is generic/vague, nothing a reader could picture or verify.

**8. A genuine practical insight.**
Pass: a reader building something similar would take away one real, applicable lesson (a technique, a mistake to avoid, a tradeoff worth knowing) — not just a list of features.
Fail: the piece only describes what exists, never what was learned or why a decision mattered.

**9. Every claim traces back to the intake.**
Pass: nothing in the draft — numbers, quotes, outcomes, the origin story — was invented or embellished beyond what the user actually said.
Fail: any fabricated detail, invented metric, or overstated outcome not grounded in the intake material.

## CTA (1 check)

**10. Next step is unambiguous.**
Pass: it's immediately clear where to watch the demo and/or visit the live link, stated at least once near the top and once at the close.
Fail: the demo/live link is missing, buried, or only mentioned once in a way easy to miss.

---

## Grading output format

When grading, produce a result for each of the 10 checks as `pass` or `fail` with one line of evidence (a quote or specific location in the draft), then an overall verdict. Example:

```json
{
  "checks": [
    {"id": 1, "category": "Introduction", "result": "pass", "evidence": "Opens with a specific 3am debugging moment, not a summary."},
    {"id": 2, "category": "Introduction", "result": "fail", "evidence": "Second sentence begins 'In today's fast-paced world of...'"}
  ],
  "overall": "fail",
  "failed_ids": [2]
}
```

See `Examples/example-eval-pass.json` for a fully passing example.
