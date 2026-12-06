#!/usr/bin/env python3
"""One Line, 2027 — make.fun bounty entry.

Writes a single bold prediction about Bitcoin in 2027 to /output/entry.txt.
Self-contained: no network, no secrets, no files outside this repo.
"""

import os

ENTRY = (
    "Bitcoin hits $250,000 in 2027, and the banks that called it a scam "
    "will sell it to you with a smile and a 2% fee."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
