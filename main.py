#!/usr/bin/env python3
"""The Self-Checkout Is Judging You.

One funny line in the voice of a smug self-checkout machine.
Writes exactly one line to entry.txt in MAKEFUN_OUTPUT_DIR.
Standard library only; fully deterministic.
The line is 108 characters, inside the 1-200 character gate.
"""

import os

LINE = (
    "Twelve yoghurts, one banana, zero plans. "
    "I have scanned your entire personality and it fits in a single bag."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
