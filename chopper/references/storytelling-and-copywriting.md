# Storytelling & Copywriting Reference

Use this when synthesizing intake answers into the actual case study prose.

## The narrative arc

A case study that gets read beats a case study that gets skimmed for keywords. Structure it like a story someone would actually tell out loud about something they're proud of:

1. **Hook (1-3 sentences).** Drop the reader into a concrete moment or a sharp claim. Not a summary of the project — a reason to keep reading.
   - Weak: "This project is a tool that helps users track their finances."
   - Strong: "I built a budgeting app because I was tired of screenshotting my bank app into a spreadsheet every Sunday night."
2. **The problem / why it matters.** What gap existed? Who felt it? Keep this short — one or two beats, not a whole essay.
3. **The build.** This is the largest section and where most of the texture lives. Weave in, naturally rather than as separate labeled sub-sections:
   - Key decisions and why they were made
   - What broke, what got rebuilt, what surprised them
   - The origin/inspiration story — where the idea actually came from (a course, a competitor product, a friend's complaint, a stolen-and-adapted idea — all of these are fine and make the story more credible)
   - Who helped, and how
4. **Tech stack.** Give this its own clearly labeled section even though it's less narrative — recruiters and other builders scan for this specifically. List it precisely, don't summarize it away into "modern web technologies."
5. **Result / what's next.** Real numbers if they exist. If not, what they learned, what they'd change, what's planned next. Don't manufacture impact that isn't there.
6. **Proof.** Demo video, screenshots, live link — see the SKILL.md for placement guidance.

## Hooks that work

- A concrete before/after moment
- A specific, surprising number
- A sharply stated problem
- A short, plain declarative sentence that a reader wouldn't expect to see in a "professional" write-up

Avoid hooks that are actually just throat-clearing: "In this case study, I'll walk you through..." / "Have you ever wondered..." / "In today's fast-paced world of software development..." These signal filler before the reader has read a single real sentence.

## Sentence rhythm

Vary sentence length on purpose. A string of same-length sentences reads like a report; a short sentence after a longer one lands like emphasis.

> I spent three days trying to get the WebSocket connection to survive a page refresh, testing five different reconnection strategies before landing on exponential backoff with a jittered retry window. It finally held.

Don't overdo the short-sentence-for-punch trick — used more than once or twice per section it stops working and starts reading like a template.

## Specificity over inflation

Every vague claim is a missed chance to be interesting.

| Vague (cut this) | Specific (write this instead) |
|---|---|
| "significantly improved performance" | "cut page load from 4.2s to 600ms" |
| "used cutting-edge AI technology" | "used a fine-tuned classifier to sort tickets by urgency" |
| "the team worked hard to solve this" | "spent a weekend rewriting the sync logic after the first version lost data on reconnect" |
| "a game-changing solution" | (just describe what it actually does — let the reader decide if it's a game-changer) |

## Common AI-writing failure modes to actively avoid

These are the exact things that make a case study feel machine-written and forgettable — check for them before delivering, and consult `/mnt/skills/user/humanizer/SKILL.md` if it's available:

- Inflated, over-promotional language ("revolutionary," "seamless," "cutting-edge," "game-changing")
- Superficial "-ing" analysis tacked onto sentences ("...highlighting the importance of scalability")
- Vague attribution ("many developers believe...", "it is widely recognized that...")
- Em dash overuse
- Rule-of-three padding where two examples would've been more honest than three
- Negative parallelisms ("It's not just a tool, it's a movement")
- Excessive conjunctive throat-clearing ("Furthermore," "Moreover," "In conclusion")

## What to do when material is thin

If the user's answer to a section was genuinely short, keep that section short in the output. Do not pad it with generic filler to make it "feel complete" — a two-sentence honest build section beats a six-sentence vague one. Thinness in the output should reflect thinness in the input, never be disguised.
