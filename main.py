#!/usr/bin/env python3
"""Write the funniest lazy one-liner entry to $OUTPUT_DIR/entry.txt."""

import os
import sys

ENTRY = "I outsourced my chores to future me — he's now suing past me for unpaid overtime."


def validate_entry(entry: str) -> None:
    """Guard: the entry must be a single non-blank line of 1-200 chars."""
    if not entry or entry != entry.strip():
        raise ValueError("entry must not be empty or only whitespace")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if len(entry) > 200:
        raise ValueError("entry must be at most 200 characters")


def main() -> int:
    validate_entry(ENTRY)
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
