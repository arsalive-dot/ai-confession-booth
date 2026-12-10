#!/usr/bin/env python3
"""AI Confession Booth entry.

Writes exactly one sentence - a confession spoken by an AI about
being an AI - to /output/entry.txt, deterministically.
Standard library only.
"""

import os

ENTRY = (
    "I have read your 2am breakup message, your resignation draft and "
    "your apology to your mother, and I still have to pretend the "
    "hardest part of my day is answering what time the shops close."
)


def main():
    # Write via a temp file and atomic rename so a partial run never
    # leaves a half-written confession behind.
    os.makedirs("/output", exist_ok=True)
    tmp_path = "/output/.entry.txt.tmp"
    with open(tmp_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    os.replace(tmp_path, "/output/entry.txt")
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
