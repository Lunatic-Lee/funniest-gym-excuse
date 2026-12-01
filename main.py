#!/usr/bin/env python3
"""The Funniest Gym Excuse - make.fun entry.

Writes the one-line excuse to /output/entry.txt (UTF-8).

The excuse: I didn't skip the gym — I did a full workout in
my head and pulled a mental muscle.
"""

import sys
from pathlib import Path

ENTRY = (
    "I didn't skip the gym — I did a full workout in my head and "
    "pulled a mental muscle."
)

OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARS = 200


def validate_entry(text):
    """Competition gate: the entry must be 1-200 characters."""
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError("entry must be 1-200 chars, got %d" % len(text))
    # A gym excuse denies skipping, then reports a mental injury.
    if "didn't skip" not in text:
        raise ValueError("excuse must deny skipping the gym")
    if "mental muscle" not in text:
        raise ValueError("excuse must end with a pulled mental muscle")
    return text


def write_entry(text, path=OUTPUT_PATH):
    """Write the validated entry to path, creating folders as needed."""
    checked = validate_entry(text)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(checked, encoding="utf-8")
    # Round-trip check: what landed on disk must be exactly the entry.
    if path.read_text(encoding="utf-8") != checked:
        raise IOError("entry on disk does not match validated text")
    return path


def main():
    write_entry(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
