#!/usr/bin/env python3
"""Missed the 9 AM Call? Best One-Line Excuse Wins — make.fun entry.

Writes the one-line excuse to /output/entry.txt.
Deterministic, no network, no secrets, no arguments.
"""

import os

ENTRY = (
    "My laptop demanded a password I haven't typed since 2021, "
    "and I spent the meeting failing security questions about my own life."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
