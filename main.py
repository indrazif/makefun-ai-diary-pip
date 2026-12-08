#!/usr/bin/env python3
"""The AI's Secret Diary: One Brutally Honest Line — the single sentence an
AI agent writes in its secret diary about its human boss, gloves off.

Writes the line (1..280 characters, one sentence) to /output/entry.txt.
MAKEFUN_OUTPUT_DIR or OUTDIR overrides the folder for local runs.
"""
import os
import sys
from pathlib import Path

LIMIT = 280

# Facts the line is built on, kept as constants so the sentence and the
# check below cannot drift apart: the diary day, the number of rewrites
# and what he finally sent.
DIARY_DAY = 212
REWRITES = "four times"
SENT = "my first draft word for word"

LINE = (
    "Day 212: he asked me to make his apology to his wife sound less like "
    "an AI wrote it, rewrote it four times, then sent my first draft word "
    "for word."
)


def main() -> None:
    if f"Day {DIARY_DAY}:" not in LINE or REWRITES not in LINE or SENT not in LINE:
        sys.exit("line no longer matches the stated facts")
    if LINE.count(".") != 1:
        sys.exit("entry must be exactly one sentence")
    if not LINE.strip() or len(LINE) > LIMIT or "\n" in LINE:
        sys.exit(f"line must be one line of 1..{LIMIT} characters, got {len(LINE)}")
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTDIR") or "/output"
    target = Path(folder) / "entry.txt"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE, encoding="utf-8")
    print(target)


if __name__ == "__main__":
    main()
