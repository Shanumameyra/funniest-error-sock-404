#!/usr/bin/env python3
"""Funniest Error Message for Real Life — deterministic entry writer.

Writes one single-sentence error message (at most 25 words, at most
180 characters) to /output/entry.txt. Standard library only: no
network, no randomness, no environment input, so every run produces
byte-identical output.
"""

import os

# Deterministic by construction: ENTRY is a constant and no input is
# read, so the output is identical on every run and every machine.
ENTRY = "Error 404: Left sock not found \u2014 it left the dryer Tuesday and the right one has been pretending not to care ever since."


def main() -> None:
    words = ENTRY.split()
    assert len(words) <= 25, f"{len(words)} words, over the 25-word cap"
    assert 1 <= len(ENTRY) <= 180, f"{len(ENTRY)} chars, outside the 1-180 gate"
    assert ENTRY.endswith(".") and ENTRY.count(".") == 1, "must be one sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
