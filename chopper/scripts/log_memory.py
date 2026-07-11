#!/usr/bin/env python3
"""
log_memory.py — appends one concise entry to memory.md after a chopper run
completes. Keeps the log format consistent instead of relying on freehand
edits each time.

Usage:
    python log_memory.py memory.md \\
        --project "KBB Connect" \\
        --date 2026-07-11 \\
        --output "md, social pack" \\
        --iterations 2 \\
        --notable "Check 5 (em-dash) failed on first draft; clean by iteration 2."
"""
import argparse
from pathlib import Path

ENTRY_TEMPLATE = """## {project} — {date}
- Output: {output}
- Iterations to pass evals: {iterations}
- Notable: {notable}

"""


def main():
    parser = argparse.ArgumentParser(description="Append a run entry to memory.md")
    parser.add_argument("memory_path", help="Path to memory.md")
    parser.add_argument("--project", required=True)
    parser.add_argument("--date", required=True, help="YYYY-MM-DD")
    parser.add_argument("--output", required=True, help='e.g. "md, pdf, social pack"')
    parser.add_argument("--iterations", required=True, type=int)
    parser.add_argument("--notable", required=True, help="One line, no filler")
    args = parser.parse_args()

    entry = ENTRY_TEMPLATE.format(
        project=args.project,
        date=args.date,
        output=args.output,
        iterations=args.iterations,
        notable=args.notable,
    )

    path = Path(args.memory_path)
    text = path.read_text(encoding="utf-8")

    marker = "---\n\n*No runs logged yet."
    if marker in text:
        # First real entry: replace the placeholder line entirely.
        header, _, _ = text.partition("---\n")
        new_text = header + "---\n\n" + entry.rstrip() + "\n"
    else:
        # Insert the new entry right after the "---" divider, above prior entries.
        header, sep, rest = text.partition("---\n\n")
        new_text = header + sep + entry + rest

    path.write_text(new_text, encoding="utf-8")
    print(f"Logged entry for '{args.project}' to {args.memory_path}")


if __name__ == "__main__":
    main()
