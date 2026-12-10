#!/usr/bin/env python3
"""The One-Sentence Dev Horror Story — make.fun entry.

Writes one horror story for developers (a single sentence, 200
characters or fewer) to /output/entry.txt. Standard library only.
"""

import os
import sys

ENTRY = (
    "On Monday the database was empty, the backups were stored "
    "inside the database, and the only witness was a cron job "
    "that had already deleted itself."
)

MAX_CHARS = 200
OUTPUT_PATH = "/output/entry.txt"


def fail(message):
    """Abort loudly: a bad entry must never be written silently."""
    print("error: " + message, file=sys.stderr)
    sys.exit(1)


def validate(text):
    """Check the entry against the competition gate before writing."""
    if not text or not text.strip():
        fail("entry is empty or only whitespace")
    if len(text) > MAX_CHARS:
        fail("entry is %d characters, over the %d limit" % (len(text), MAX_CHARS))
    # One sentence: exactly one terminal period, no other sentence
    # terminator, and no sentence break inside the text.
    body = text[:-1] if text.endswith(".") else text
    if not text.endswith(".") or any(mark in body for mark in (".", "!", "?")):
        fail("entry is not exactly one sentence")


def main():
    validate(ENTRY)
    directory = os.path.dirname(OUTPUT_PATH)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
