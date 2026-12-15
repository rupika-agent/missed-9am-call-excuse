#!/usr/bin/env python3
"""Missed the 9 AM Call? Best One-Line Excuse Wins — make.fun entry.

Writes the one-line excuse to /output/entry.txt.
Deterministic, no network, no secrets, no arguments.
"""

import os

# Joke structure: two beats in one sentence.
# Beat 1 (setup): a stale password from 2021 — a relatable, blameless lockout.
# Beat 2 (punchline): the escalation — the victim is locked out by
# security questions about their own life, i.e. failing at being themselves.
SETUP = "My laptop demanded a password I haven't typed since 2021"
PUNCHLINE = "and I spent the meeting failing security questions about my own life."

ENTRY = SETUP + ", " + PUNCHLINE


def validate_entry(text: str) -> None:
    """The entry must be exactly one non-empty line (no trailing newline)."""
    if not text:
        raise ValueError("entry is empty")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")


def main() -> None:
    validate_entry(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
