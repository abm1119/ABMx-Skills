---
name: chopper
description: >
  Turns a finished-but-undocumented project into a polished, shareable case study
  for any project (hackathon build, freelance work, side project, prototype).
  Use whenever the user wants to document, showcase, write up, or "make a case
  study" out of something they built; when a project is "buried" or "no one
  knows I built this"; when they want a portfolio piece, a README that sells the
  project, a LinkedIn post about a project, or a demo write-up; or when turning
  project notes or a repo into something presentable. Trigger even on partial
  details (just a project name plus a short description) - the skill interviews
  the user for the rest. Covers the full pipeline: structured intake interview,
  narrative synthesis with real copywriting technique, output as Markdown or PDF,
  and ready-to-post LinkedIn/X social versions.
---

# Chopper — Project Case Study Generator

## The problem this solves

People build real things — then the thing rots on a laptop because writing it up feels like a second project. Two failure modes show up constantly:

1. **No time.** Building was the fun part; documenting feels like homework, so it never happens.
2. **No confidence.** Even when someone tries, they don't think of themselves as a "writer," so the result is a flat bullet list nobody reads — not a case study, just a changelog.

Chopper's job is to remove both excuses. It does the interviewing, the structuring, the storytelling, and the formatting. The user just needs to answer questions about their own project — the thing they already know better than anyone.

## Overall workflow

1. **Intake** — interview the user (conversationally, not a rigid form) until you have enough raw material.
2. **Synthesize** — turn the raw answers into a narrative using the structure and copywriting techniques below.
3. **Format** — lay it out using the template in `assets/case-study-template.md`.
4. **Self-evaluate and iterate** — grade the draft against `eval.md` with a clean-context subagent and revise until it passes, before the user ever sees a weak draft.
5. **Deliver** — produce the case study as a file (.md and/or .pdf), plus a social pack (LinkedIn post, X/Twitter thread) ready to copy-paste or share directly if a connector is available.
6. **Log to memory** — append a concise entry to `memory.md` so the next run benefits from what this one learned.

Don't skip straight to writing after one or two answers — a thin interview produces a generic case study, and generic is exactly what this skill exists to avoid. But also don't turn the interview into an interrogation: batch related questions together, and if the user has already dropped some of this info earlier in the conversation (a repo, a description, screenshots), use it instead of re-asking.

Before starting intake, skim `memory.md` if it has entries — it may flag a recurring issue (e.g. a voice tic that keeps needing a second iteration) worth getting right on the first draft this time.

---

## Step 1: Intake

Ask conversationally, in a natural order (not as one giant numbered form dumped on the user at once — group into 2-4 short rounds so it doesn't feel like a chore). Cover:

**Basics**
- Project name
- One or two sentences: what does it actually do?
- What problem does it solve, or what was the itch that made them build it?

**The build**
- How did they build it — what was the actual process? (planning, prototyping, iterating, what broke, what they'd redo)
- Full tech stack — languages, frameworks, APIs, infra, tools. Get this precisely; don't paraphrase or guess at technologies.
- Who else was involved, if anyone — collaborators, mentors, someone who reviewed it, a team.

**The origin story**
- Where did the idea come from? Be genuinely curious here — this is often the most human, most differentiating part of a case study. Was it inspired by an existing product, a personal frustration, a course project, something they saw someone else build, a client need? People are often shy about "I basically copied X and adapted it" or "I saw someone else's idea" — reassure them that's a completely normal and honest thing to include; it makes the story more credible, not less.

**Proof it's real**
- Images: ask for at least one or two (screenshots, UI shots, architecture diagrams, photos of a physical build). Check the conversation/uploads first before asking.
- Demo video URL — **required**. Do not produce the final case study without one; explain briefly why (a case study without a demo is just a claim — the video is the proof, and it's also what makes it shareable). If the user genuinely has no video, tell them plainly that the case study will be noticeably weaker without one, and ask if they want to proceed anyway or come back once they've recorded something (even a 30-second screen recording is enough).
- Live project link — optional, but recommended; mention that a working link is what turns a case study from "trust me" into something a reader can verify in ten seconds.

**Impact (optional but valuable if they have it)**
- Any results, usage, feedback, or what they'd build next. Skip gracefully if it's a personal/small project with no metrics — don't force fake numbers.

If the user gives vague or one-line answers to the open questions (especially the origin story and the build process), ask one genuine follow-up before moving on — that's usually where the best material lives. Don't interrogate past that; two rounds of follow-up is plenty.

## Step 2: Synthesize

This is the part that separates a case study from a bullet-pointed README. Use `references/storytelling-and-copywriting.md` for the full technique reference (narrative arc, sentence rhythm, hooks, what to cut). The short version:

- **Structure as a story, not a spec sheet.** Hook → problem/why it matters → the build (with real texture: decisions, dead ends, the origin story woven in naturally, not as a separate FAQ) → tech stack (concrete, not vague) → result/what's next → proof (video, images, live link).
- **Open with a hook, not a summary.** The first line should make someone want the second line — a concrete moment, a surprising number, a sharp problem statement. Never open with "In today's world..." or "This project is about...".
- **Be specific.** "Reduced load time" is filler. "Cut load time from 4.2s to 600ms by lazy-loading the chart bundle" is a case study. Pull real specifics out of what the user told you during intake rather than smoothing them into generic claims.
- **Write like a person telling a colleague about something they're proud of** — not like marketing copy and not like a Jira ticket. Confident, concrete, a little informal is usually right; match the user's own tone from the conversation where you can.
- **After drafting, run it through the humanizer pass** if the `/mnt/skills/user/humanizer/SKILL.md` skill is available in this environment — read it and apply its checks before finalizing. This catches the exact failure mode that makes AI-written case studies feel hollow (inflated language, em-dash overuse, vague hand-waving, rule-of-three padding). If that skill isn't present, still self-check for those patterns before delivering.
- **Don't invent anything.** Every claim, number, and story beat must trace back to something the user actually said. If a section is thin because the user didn't give much material, keep that section short rather than padding it with generic language — a shorter honest section beats a longer vague one.

## Step 3: Format

Use `assets/case-study-template.md` as the section skeleton — read it before writing. Place images where they support the text they're next to (after the hook/intro, alongside the build section, near results) rather than dumping them all at the top or bottom. The demo video and live link belong in a clear "See it in action" section near the top (right after the hook) AND again at the end as a closing CTA — readers skim, so the proof needs to be easy to find whenever they decide to look for it.

## Step 4: Self-evaluate and iterate

This is what makes the skill self-improving instead of one-shot: don't show the user the first draft. Grade it against `eval.md` and fix it first.

1. **Run the deterministic lint first** — `python scripts/lint_slop.py <draft path>`. It catches buzzwords, em-dash overuse, generic openers, and negative-parallelism constructions for free, without spending a subagent call. Fix anything it flags before proceeding.
2. **Build the grading prompt** — `python scripts/build_eval_prompt.py <draft path> eval.md` assembles the full checklist plus the draft into one self-contained prompt.
3. **Grade with a clean-context subagent.** Send that prompt to a fresh agent that has *not* seen the intake conversation or the drafting process — a Task-tool subagent, a Cowork subagent, or (if no subagent mechanism is available in this environment) a fresh conversation you start with only the prompt as input, deliberately setting aside your own memory of writing the draft. The point is independent judgment: a grader that remembers being proud of a line will rate it more generously than a genuinely fresh reader would. It should return the JSON format shown at the bottom of `eval.md` (see `Examples/example-eval-pass.json` for what a clean pass looks like).
4. **If anything fails, revise and resubmit.** Rewrite only the sections tied to the failed check IDs — don't regenerate the whole draft from scratch each time, that wastes the parts that were already working. Send the revised draft through the same grading step again.
5. **Cap it at 4 iterations.** If it's still failing after 4 rounds, stop, tell the user plainly which checks remain unresolved and why (usually it means the intake material itself was too thin for that check, most often substance check 7 or 8), and ask whether to proceed with the honest gap or go back for more intake detail. Don't loop silently forever.
6. **Record the iteration count** — you'll need it for the memory log in Step 6.

## Step 5: Deliver

Ask the user (briefly, don't make it a whole detour) which output(s) they want, defaulting sensibly if they don't care:

- **Markdown (.md)** — default. Write directly with `create_file`, save to `/mnt/user-data/outputs/`, present with `present_files`. This is also what they'd paste into a GitHub README or personal site.
- **PDF** — if requested, read `/mnt/skills/public/pdf/SKILL.md` first. For a visually polished result (this is a case study, not a text dump — layout matters), build clean HTML/CSS with the images embedded and convert that to PDF rather than using plain reportlab text flow; check what HTML-to-PDF tooling (e.g. weasyprint) is available in the environment before choosing an approach.
- **Social pack** — always offer this even if not asked, since it's the actual point (getting the project *seen*): a LinkedIn post version and a short X/Twitter thread, generated per `references/social-pack.md`. These are copy-paste-ready text, not the full case study — LinkedIn and Twitter readers won't click through to read prose, they skim.
  - Check whether a LinkedIn or other social-platform connector is available in this environment (tool list / MCP search). If one is connected, offer to post directly and confirm before actually posting. If not, deliver the copy-paste text and don't imply it was posted anywhere — be plain that the user needs to paste and post it themselves.

Always end by presenting the actual files/text — don't just describe what you made.

## Step 6: Log to memory

Append one entry to `memory.md` using `scripts/log_memory.py` (or a manual edit following its format) — project name, date, which outputs were delivered, how many iterations it took to pass eval.md, and one genuinely useful note for next time. Keep it to the format in `memory.md`; this is a usage log, not a transcript, and it must never duplicate what's already tracked in `eval.md`.

```
python scripts/log_memory.py memory.md --project "..." --date YYYY-MM-DD --output "md, social pack" --iterations N --notable "..."
```

If a check has now failed on the first draft across 3+ logged runs, say so at the start of the *next* run's intake rather than waiting to catch it again in Step 4 — the goal is for the loop to need fewer iterations over time, not to run the same number forever.

---

## Reference files

- `references/storytelling-and-copywriting.md` — narrative arc, hook-writing, sentence rhythm, before/after technique, common pitfalls to avoid.
- `references/social-pack.md` — LinkedIn post and X/Twitter thread formats, with examples.
- `assets/case-study-template.md` — the section-by-section skeleton to fill in for the main case study document.
- `eval.md` — the 10-check pass/fail grading contract used in Step 4.
- `memory.md` — concise log of past runs; skim before intake, append after delivery.
- `scripts/lint_slop.py` — deterministic pre-check for AI-writing tells.
- `scripts/build_eval_prompt.py` — assembles the grading prompt for the clean-context subagent.
- `scripts/log_memory.py` — appends a formatted entry to `memory.md`.
- `Examples/` — a full passing case study, its matching LinkedIn post, and a sample passing eval JSON, useful as concrete reference points for both drafting and grading.
