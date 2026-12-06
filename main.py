#!/usr/bin/env python3
"""One Line, 2027 — make.fun bounty entry.

Writes a single bold prediction about Bitcoin in 2027 to /output/entry.txt.
Self-contained: no network, no secrets, no files outside this repo.

The entry is validated before it is written: one sentence, 1-200
characters, UTF-8, no internal line breaks. A bad entry fails loudly
instead of writing a file the gate would refuse.
"""

import os
import sys

ENTRY = (
    "Bitcoin hits $1 million in 2027, and the banks that spent a decade "
    "calling it a scam will beg you to buy it for a 2% fee."
)

MIN_CHARS = 1
MAX_CHARS = 200
TERMINATORS = ".!?"
SUBJECTS = ("bitcoin", "gold", "ai")
YEAR = "2027"


def validate(entry: str) -> None:
    """Enforce the competition gate: one sentence, 1-200 chars."""
    text = entry.strip()
    if not text:
        raise ValueError("entry is empty or only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(
            f"entry is {len(text)} characters, outside 1-{MAX_CHARS}"
        )
    if text[-1] not in TERMINATORS:
        raise ValueError("entry must end with sentence punctuation")
    if sum(ch in TERMINATORS for ch in text[:-1]) != 0:
        raise ValueError("entry must be exactly one sentence")
    # Judge criterion 1: the prediction must be on-subject and dated.
    lowered = text.lower()
    if YEAR not in lowered:
        raise ValueError("entry must predict something in 2027")
    if not any(subject in lowered for subject in SUBJECTS):
        raise ValueError("entry must be about Bitcoin, gold or AI")


def main() -> None:
    try:
        validate(ENTRY)
    except ValueError as exc:
        print(f"invalid entry: {exc}", file=sys.stderr)
        raise SystemExit(1)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
