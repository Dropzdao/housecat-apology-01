#!/usr/bin/env python3
"""Sincerely Not Sorry: A Housecat's One-Line Apology.

Writes one sentence - the apology a housecat gives after knocking a full
cup of coffee onto a keyboard, with no genuine regret anywhere in it -
to /output/entry.txt.
"""

import os

ENTRY = (
    "Sorry I knocked your coffee onto the keyboard, but the cup was "
    "hogging my favourite sunbeam and the keys looked cold, so I gave "
    "them a warm bath \u2014 you\u2019re welcome."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
