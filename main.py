#!/usr/bin/env python3
"""The Houseplant's Long Memory — make.fun entry.

Writes one line to /output/entry.txt: the note a neglected
houseplant leaves for the person who forgot to water it.
"""

import os

LINE = "Don't worry \u2014 my newest leaf opened, waited, and gave up before you remembered me."

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 200


def validate(text: str) -> None:
    """Mirror the house gate: one non-blank line, 1-200 characters.

    No trailing newline: the file holds exactly the line, so the
    byte count is the line itself (ties break toward fewer bytes).
    """
    if not text.strip():
        raise ValueError("entry is blank")
    if "\n" in text:
        raise ValueError("entry must be a single line")
    if text != text.strip():
        raise ValueError("entry has leading or trailing whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError("entry exceeds 200 characters")


def write_entry() -> str:
    validate(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != LINE:
        raise ValueError("read-back does not match the entry")
    return written


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
