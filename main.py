#!/usr/bin/env python3
"""Entry for make.fun bounty u-pad1221-the-easiest-bounty-in-the-world-e131fe1b.

Writes exactly one word to /output/entry.txt.
"""

import os

WORD_PARTS = ("Ulu", "la", "tion")
WORD = "".join(WORD_PARTS)


def main():
    # The entry must be exactly one word: refuse to write anything else.
    assert len(WORD.split()) == 1 and WORD.isalpha(), "entry must be one word"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(WORD + "\n")


if __name__ == "__main__":
    main()
