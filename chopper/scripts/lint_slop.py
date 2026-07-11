#!/usr/bin/env python3
"""
lint_slop.py — deterministic pre-check for obvious AI-writing tells.

Run this on a draft BEFORE spending a subagent call on grading. It can't check
everything in eval.md (hook quality, substance, insight require judgment), but
it catches the mechanical stuff for free: buzzwords, em-dash overuse, generic
openers, and negative-parallelism constructions. Fixing these first means the
grading subagent spends its judgment on the checks that actually need it.

Usage:
    python lint_slop.py path/to/draft.md
    python lint_slop.py path/to/draft.md --json   # machine-readable output

Exit code 0 if clean, 1 if issues found (useful for scripting the loop).
"""
import argparse
import json
import re
import sys

BUZZWORDS = [
    "revolutionary", "seamless", "seamlessly", "cutting-edge", "cutting edge",
    "game-changing", "game changer", "state-of-the-art", "next-generation",
    "next-gen", "unleash", "unlock the power", "supercharge", "elevate your",
    "in today's fast-paced", "leverage synergies", "paradigm shift",
]

GENERIC_OPENERS = [
    r"^in today'?s (fast-paced |digital |ever-changing )?world",
    r"^this project is about",
    r"^excited to (share|announce)",
    r"^i'?m thrilled to (share|announce)",
    r"^have you ever wondered",
    r"^in this (case study|post|article)",
]

NEGATIVE_PARALLELISM = re.compile(
    r"\bit'?s not (just|only)\b.{0,60}\b(it'?s|but)\b", re.IGNORECASE
)

VAGUE_ATTRIBUTION = [
    "many developers believe", "it is widely known", "it's widely known",
    "studies show", "experts agree", "it is often said",
]


def lint(text: str) -> dict:
    issues = []
    lower = text.lower()

    for word in BUZZWORDS:
        if word in lower:
            issues.append({"type": "buzzword", "detail": word})

    first_para = text.strip().split("\n\n", 1)[0].strip().lower()
    for pattern in GENERIC_OPENERS:
        if re.search(pattern, first_para):
            issues.append({"type": "generic_opener", "detail": pattern})

    em_dash_count = text.count("—") + text.count(" -- ")
    if em_dash_count > 2:
        issues.append({"type": "em_dash_overuse", "detail": f"{em_dash_count} em-dashes found (>2)"})

    for match in NEGATIVE_PARALLELISM.finditer(text):
        issues.append({"type": "negative_parallelism", "detail": match.group(0)})

    for phrase in VAGUE_ATTRIBUTION:
        if phrase in lower:
            issues.append({"type": "vague_attribution", "detail": phrase})

    return {
        "clean": len(issues) == 0,
        "issue_count": len(issues),
        "issues": issues,
    }


def main():
    parser = argparse.ArgumentParser(description="Lint a chopper draft for obvious AI-writing tells.")
    parser.add_argument("draft_path", help="Path to the draft markdown file")
    parser.add_argument("--json", action="store_true", help="Output machine-readable JSON")
    args = parser.parse_args()

    with open(args.draft_path, "r", encoding="utf-8") as f:
        text = f.read()

    result = lint(text)

    if args.json:
        print(json.dumps(result, indent=2))
    else:
        if result["clean"]:
            print("✅ Clean — no mechanical slop patterns found. Safe to send to the grading subagent.")
        else:
            print(f"⚠️  {result['issue_count']} issue(s) found — fix these before spending a grading call:\n")
            for issue in result["issues"]:
                print(f"  [{issue['type']}] {issue['detail']}")

    sys.exit(0 if result["clean"] else 1)


if __name__ == "__main__":
    main()
