#!/usr/bin/env python3
"""Explain Your Job to Grandma in One Line — make.fun entry.

Writes the single entry line to $ENTRY_OUTPUT (default /output/entry.txt)
as UTF-8 with no trailing newline.

Why this line won (from 36 candidates, cut to 8 finalists, then refined):
Scrum Master is a famously unexplainable modern job, so a clean explanation
is itself satisfying. The church-ladies potluck is pure grandma territory —
food, church, and social coordination — and "herd programmers" gives a
specific concrete image instead of a generic meetings joke. The punch word
"napkins" lands last: everyone knows the potluck guest who brings only
napkins. It beat strong finalists (logistics-as-church-gossip,
epidemiologist tracing the flu cousin at Thanksgiving) because those
analogies are the obvious first idea for their jobs and likelier duplicated
among thousands of entries, while the potluck frame is original, relatable,
plain-spoken, and tight: one sentence, 19 words, 117 characters.
"""

import os
import sys

ENTRY = (
    "Grandma, I'm a Scrum Master: I herd programmers like church ladies "
    "planning a potluck, so nobody brings only napkins."
)


def validate(text: str) -> None:
    """Enforce the competition gate before anything is written."""
    if not text:
        raise ValueError("entry is empty")
    if text != text.strip():
        raise ValueError("entry has leading or trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if "\t" in text:
        raise ValueError("entry must not contain tabs")
    if "  " in text:
        raise ValueError("entry must use single spaces between words")
    if any(ord(ch) < 0x20 or ord(ch) == 0x7F for ch in text):
        raise ValueError("entry must not contain control characters")
    if len(text) > 200:
        raise ValueError(f"entry is {len(text)} characters, limit is 200")
    words = text.split()
    if len(words) > 25:
        raise ValueError(f"entry is {len(words)} words, limit is 25")
    # Single sentence: exactly one sentence-ending mark, at the very end.
    if text[-1] not in ".!?":
        raise ValueError("entry must end with sentence punctuation")
    if any(ch in ".!?" for ch in text[:-1]):
        raise ValueError("entry must be a single sentence")


def main() -> int:
    validate(ENTRY)
    output_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(os.path.abspath(output_path))
    os.makedirs(parent, exist_ok=True)
    data = ENTRY.encode("utf-8")
    with open(output_path, "wb") as fh:
        fh.write(data)
    # Read back and verify exact bytes (no trailing newline added).
    with open(output_path, "rb") as fh:
        written = fh.read()
    if written != data:
        raise IOError(f"read-back mismatch: wrote {len(data)} bytes, "
                      f"read {len(written)} bytes")
    validate(written.decode("utf-8"))
    print(f"wrote {len(data)} bytes ({len(ENTRY)} chars, "
          f"{len(ENTRY.split())} words) to {output_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
