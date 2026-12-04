#!/usr/bin/env python3
"""Entry for make.fun's "The One-Sentence Office Joke-Off" bounty.

Writes one original office-life joke, exactly one sentence, to
/output/entry.txt.
"""

import os

ENTRY = "Our daily stand-up lasts longer than the chairs we never sit in, which is probably why nobody here stands up for anything anymore."
# The punchline turns on "stand up": the meeting where everyone stands,
# versus standing up for something — the longer the meeting, the less spine left.


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
