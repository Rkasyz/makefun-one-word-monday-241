#!/usr/bin/env python3
"""One Word for Monday — entry program (make.fun program/v1).

Writes a single invented word for Monday to /output/entry.txt.
Python 3 standard library only; no network, no external files.
"""

import os

ENTRY = "Auronday"


def main():
    # Gate: one word, 1-20 characters, no spaces, no newline.
    if not 1 <= len(ENTRY) <= 20:
        raise SystemExit("entry must be 1-20 characters")
    if any(ch.isspace() for ch in ENTRY):
        raise SystemExit("entry must be a single word with no spaces")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="ascii", newline="") as f:
        f.write(ENTRY)
    # Read-back check: the bytes on disk must match the entry exactly.
    with open("/output/entry.txt", "rb") as f:
        written = f.read()
    if written != ENTRY.encode("ascii"):
        raise SystemExit("read-back mismatch: output differs from entry")


if __name__ == "__main__":
    main()
