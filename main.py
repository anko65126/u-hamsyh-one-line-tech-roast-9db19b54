#!/usr/bin/env python3
"""Write the tech roast line to /output/entry.txt.

The program holds a single fixed line, checks it against the
published 1-160 character gate, writes it to /output/entry.txt and
reads the file back to confirm the bytes match. Two runs produce the
same file, so the grading sandbox sees the same entry twice.

The line is a code reviewer's own ledger: 412 pull requests
reviewed, 411 approved, and the one rejection was his own, because
the comments were kinder than the code deserved. First person,
deadpan, concrete numbers, dry twist at the end.
"""

import os

# One line, in the reviewer's voice: 412 reviewed, 411 approved.
LINE = (
    "I reviewed 412 pull requests this year and approved 411. "
    "The one I rejected was my own, because the review comments "
    "were kinder to me than the code deserved."
)

# Character gate published in the competition rules.
MIN_CHARS, MAX_CHARS = 1, 160


def main() -> None:
    size = len(LINE)
    if not MIN_CHARS <= size <= MAX_CHARS:
        raise ValueError(f"entry is {size} characters, outside 1-160")
    # 157 characters: one line, no exclamation, no emoji.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)
    with open("/output/entry.txt", encoding="utf-8") as handle:
        if handle.read() != LINE:
            raise ValueError("round-trip check failed for entry.txt")


if __name__ == "__main__":
    main()
