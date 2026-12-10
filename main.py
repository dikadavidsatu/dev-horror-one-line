#!/usr/bin/env python3
"""The One-Sentence Dev Horror Story.

Writes a single-sentence developer horror story (<=200 characters) to
/output/entry.txt. Standard library only, no network access.
"""

import os

ENTRY = (
    "On Friday at 5 pm I deployed straight to production, the rollback "
    "failed, and the only backup was a symlink to the very folder I had "
    "just deleted."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
