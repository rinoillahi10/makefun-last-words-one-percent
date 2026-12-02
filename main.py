#!/usr/bin/env python3
"""Last Words at One Percent — entry for make.fun.

Writes the single line a phone battery says at 1% before the screen
goes black, to /output/entry.txt. Self-contained: no network, no env.
"""

import os

LINE = (
    "I held on through 400 TikToks and your 2 a.m. 'one more episode' "
    "\u2014 and now I'm taking your morning alarm down with me."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
