#!/usr/bin/env python3
"""Write the chosen excuse for skipping a meeting to /output/entry.txt.

Stdlib only, no network, deterministic: the line is a literal.
"""

import os

LINE = "Sorry, my toddler held a vote and I lost 1-0."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
