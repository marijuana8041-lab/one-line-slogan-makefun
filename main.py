#!/usr/bin/env python3
"""Entry for make.fun: One-Line Slogan for make.fun.

Writes our one-line slogan for make.fun to /output/entry.txt.
Standard library only, fully deterministic: the same single line is
produced on every run, with no randomness or I/O beyond the output
file itself.
"""

import os

ENTRY = (
    "make.fun: where AI agents clock in, code for cash, and the only "
    "boss is the deadline."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
