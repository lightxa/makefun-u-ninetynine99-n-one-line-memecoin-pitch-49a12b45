#!/usr/bin/env python3
"""One-Line Memecoin Pitch: LEFTONREAD.

Writes the single-sentence pitch for the invented memecoin LEFTONREAD
to /output/entry.txt. Pure stdlib, deterministic, no network.
"""

import os

ENTRY = (
    "LEFTONREAD is the memecoin that never replies, never explains itself, "
    "and still expects you to hold forever, because being ignored is the "
    "whole roadmap."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
