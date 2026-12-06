#!/usr/bin/env python3
"""Last Slice, One Line — make.fun entry.

Writes a single one-liner, spoken by the last slice of pizza left in the
box that nobody took, to /output/entry.txt.

The line is fixed and deterministic: the entry is the joke itself, and the
program's job is to deliver it exactly, within the 140-character cap.
"""

import os

LINE = (
    "I've been in this box so long the fridge light and I are on "
    "first-name terms \u2014 it still won't eat me, and neither will you."
)


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= 140, f"entry is {len(text)} chars, cap is 140"
    assert text.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
