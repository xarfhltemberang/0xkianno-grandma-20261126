#!/usr/bin/env python3
"""One Word From Grandma — entry writer.

Writes the single word our grandma would text about AI to
/output/entry.txt, with no trailing newline.

The word is "Robit": the typo a grandma makes when she means "robot".
Warm, a little baffled, funny in one word, tied to machines, and fresh
— exactly what she would thumb out to a grandchild after hearing
about AI on the news. The program checks the word against the kit's
gate (1-30 characters, a single word, not only whitespace) before it
writes anything.
"""

import os

ENTRY = "Robit"
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # Gate check first: 1-30 chars, one word, not only whitespace.
    assert 1 <= len(ENTRY) <= 30, "entry must be 1-30 characters"
    assert ENTRY.split() == [ENTRY], "entry must be a single word"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    # No trailing newline: the entry is exactly one word.
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
