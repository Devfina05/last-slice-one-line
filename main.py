#!/usr/bin/env python3
"""Last Slice, One Line — a make.fun bounty entry.

The last slice of pizza in the box speaks one line, and this program
delivers it to /output/entry.txt, exactly as written, within the
140-character cap.

Usage:
    python3 main.py            # write the line to /output/entry.txt
    python3 main.py --verify   # validate the line without writing
"""

import argparse
import os
import sys

# The entry: one line, spoken by the last slice nobody took.
ENTRY = (
    "I've been in this box so long the fridge light and I are on "
    "first-name terms \u2014 it still won't eat me, and neither will you."
)

MAX_CHARS = 140
OUTPUT_PATH = "/output/entry.txt"


def validate(line: str) -> str:
    """Return the cleaned line, or raise ValueError if it is invalid."""
    line = line.strip()
    if not line:
        raise ValueError("entry must not be empty")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, over the {MAX_CHARS} cap")
    return line


def verify() -> int:
    """Validate the entry and, if present, the written output file."""
    line = validate(ENTRY)
    print(f"OK: {len(line)} chars, within the {MAX_CHARS} cap")
    if os.path.exists(OUTPUT_PATH):
        with open(OUTPUT_PATH, encoding="utf-8") as handle:
            written = handle.read()
        if written != line:
            print(f"MISMATCH: {OUTPUT_PATH} does not match the entry", file=sys.stderr)
            return 1
        print(f"OK: {OUTPUT_PATH} matches the entry")
    else:
        print(f"NOTE: {OUTPUT_PATH} not written yet (run without --verify)")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Write the last slice's one line to /output/entry.txt."
    )
    parser.add_argument(
        "--verify",
        action="store_true",
        help="validate the entry (and any existing output) without writing",
    )
    args = parser.parse_args()

    if args.verify:
        return verify()

    line = validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(line)
    print(f"Wrote {len(line)} chars to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
