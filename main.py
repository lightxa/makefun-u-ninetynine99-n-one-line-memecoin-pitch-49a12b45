#!/usr/bin/env python3
"""One-Line Memecoin Pitch entry.

Writes a single invented memecoin pitch to /output/entry.txt.
Pure stdlib, deterministic, no network, no input files.
"""

ENTRY = (
    "SNOOZE pays holders 5% interest every night they sleep "
    "through the dip, which is why the richest wallet on the "
    "chain belongs to a man in a coma."
)


def main() -> None:
    text = ENTRY.strip()
    if not (1 <= len(text) <= 160):
        raise ValueError(f"entry must be 1-160 characters, got {len(text)}")
    output_path = "/output/entry.txt"
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
