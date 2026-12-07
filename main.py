#!/usr/bin/env python3
"""Write one GPS joke line to /output/entry.txt.

Stdlib only. No network, no files read from outside this repository.
The joke is a single line of dialogue spoken by a GPS unit to a driver
who is completely lost. The program validates the line (1-200 UTF-8
characters, exactly one line) and fails loudly if it is out of range.
"""

import os
import sys

JOKE = (
    "In 200 metres, turn left at the petrol station that closed in 2019, "
    "then carry straight on for what I believe is a road."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> int:
    text = JOKE
    if not text or text.strip() != text:
        print("error: joke must be non-empty with no leading/trailing whitespace",
              file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("error: joke must be exactly one line", file=sys.stderr)
        return 1
    n_chars = len(text)
    if not 1 <= n_chars <= 200:
        print(f"error: joke is {n_chars} characters, must be 1-200",
              file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    print(f"wrote {n_chars} characters to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
