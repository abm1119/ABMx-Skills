#!/usr/bin/env python3
"""
build_eval_prompt.py — assembles a ready-to-send grading prompt for the
clean-context eval subagent, so every grading call is instructed identically
regardless of which iteration it's on.

Usage:
    python build_eval_prompt.py path/to/draft.md path/to/eval.md > prompt.txt

Pipe the output directly as the task/prompt for the subagent (Task tool,
Cowork subagent, or a fresh conversation). The subagent should receive ONLY
this prompt — no prior conversation history — so it grades the draft on its
own merits rather than being influenced by how proud the writer seemed.
"""
import argparse
import sys

TEMPLATE = """You are grading a project case study draft against a fixed checklist. You have NOT seen how this draft was produced and you should not assume it's good — grade it exactly as a skeptical first-time reader would.

Read the checklist below, then the draft, then output a grading result in the exact JSON format shown in the checklist's "Grading output format" section. Grade all 10 checks — do not skip any. Be concrete in your evidence field: quote or point to the specific spot in the draft, don't just restate the check.

=== EVAL CHECKLIST ===
{eval_md}

=== DRAFT TO GRADE ===
{draft}

=== YOUR TASK ===
Output ONLY the JSON grading result. No preamble, no commentary outside the JSON.
"""


def main():
    parser = argparse.ArgumentParser(description="Build a grading prompt for the eval subagent.")
    parser.add_argument("draft_path", help="Path to the draft markdown file")
    parser.add_argument("eval_path", help="Path to eval.md")
    args = parser.parse_args()

    with open(args.draft_path, "r", encoding="utf-8") as f:
        draft = f.read()
    with open(args.eval_path, "r", encoding="utf-8") as f:
        eval_md = f.read()

    sys.stdout.write(TEMPLATE.format(eval_md=eval_md, draft=draft))


if __name__ == "__main__":
    main()
