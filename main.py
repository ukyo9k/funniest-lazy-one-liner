#!/usr/bin/env python3
"""The Funniest Lazy One-Liner -- make.fun entry.

Writes one original one-liner about being lazy to /output/entry.txt.
Python 3 standard library only; no network, no input files, no secrets.
"""

import os

LINE = "I outsourced my chores to future me \u2014 he's now suing past me for unpaid overtime."


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
