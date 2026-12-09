#!/usr/bin/env python3
"""Your Cat's One-Line Review of Your Life Choices.

Writes exactly one line — the cat's verdict — to entry.txt.
Deterministic, stdlib only, no network.
"""

import os
import sys

LINE = (
    "She dated a man named Derek for eight months and he never once "
    "shared his tuna sandwich \u2014 I sat on his side of the bed after "
    "he left and it was already cold."
)


def output_dir():
    if len(sys.argv) > 2 and sys.argv[1] == "--output-dir":
        return sys.argv[2]
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def write_entry(out_dir):
    """Write the cat's one-line review to <out_dir>/entry.txt."""
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    return path


def main():
    path = write_entry(output_dir())
    print("wrote", path)


if __name__ == "__main__":
    main()
