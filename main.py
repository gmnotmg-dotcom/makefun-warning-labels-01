#!/usr/bin/env python3
"""Machine-Written Warning Labels, One Line Each.

Writes a single warning-label sentence to /output/entry.txt.
Deterministic, standard library only, no network, no input files.
"""

import os

ENTRY = (
    "WARNING: You have yanked this charging cable out by the cord 312 times, "
    "and it has asked us to inform you that it is now actively rooting for a blackout."
)


def main() -> None:
    # Self-check against the bounty gate: /output/entry.txt must be UTF-8
    # text of 1 to 200 characters, not only white space, one sentence.
    text = ENTRY.strip()
    if not (1 <= len(text) <= 200):
        raise ValueError(f"entry is {len(text)} chars, must be 1-200")
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("entry must be a single line")
    if text != ENTRY:
        raise ValueError("entry must not start or end with white space")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
