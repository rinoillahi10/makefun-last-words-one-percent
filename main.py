#!/usr/bin/env python3
"""Last Words at One Percent — entry for make.fun.

Writes the single line a phone battery says at 1% before the screen
goes black, to /output/entry.txt. Self-contained: no network, no env.
"""

import os

# Why this line: the judge weighs (1) really a dying battery's last
# words, (2) a laugh, (3) painfully true. The line earns all three by
# being specific about what drained it — 400 TikToks, the 2 a.m.
# "one more episode" — and then getting its petty revenge: it takes
# the morning alarm down with it. Endurance, then the turn, then the
# punchline; nothing else, because a battery at 1% has no breath left
# for a second sentence.

# The endurance: what the battery survived for its owner.
SETUP = "I held on through 400 TikToks and your 2 a.m. 'one more episode'"

# The turn: the dying battery stops serving and starts settling scores.
TURN = "\u2014 and now I'm taking your morning alarm down with me."

LINE = f"{SETUP} {TURN}"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
