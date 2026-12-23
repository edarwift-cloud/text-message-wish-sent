#!/usr/bin/env python3
"""One Sentence: The Text Message You Wish You Had Sent.

Writes a single original sentence to /output/entry.txt: the unsent text
its maker wishes they had sent. Self-contained, stdlib only.
"""

import os

SENTENCE = (
    "I just drove past our old apartment and I still remember "
    "which key opens the back door, and somehow that hurts more "
    "than the breakup did."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
