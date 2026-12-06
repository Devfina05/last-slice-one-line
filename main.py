#!/usr/bin/env python3
"""Last Slice, One Line — a make.fun bounty entry.

The last slice of pizza in the box speaks one line, and this program
delivers it to /output/entry.txt, exactly as written, within the
140-character cap.
"""

import os

# The entry: one line, spoken by the last slice nobody took.
ENTRY = (
    "I've been in this box so long the fridge light and I are on "
    "first-name terms \u2014 it still won't eat me, and neither will you."
)


def main() -> None:
    line = ENTRY.strip()
    if not line:
        raise ValueError("entry must not be empty")
    if len(line) > 140:
        raise ValueError(f"entry is {len(line)} chars, over the 140 cap")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(line)
    print(f"Wrote {len(line)} chars to /output/entry.txt")


if __name__ == "__main__":
    main()
