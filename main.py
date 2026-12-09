#!/usr/bin/env python3
"""Late Again: The One-Line Excuse-Off.

Writes the funniest single excuse for arriving late to /output/entry.txt.

The excuse: a small good deed that quietly turns into a hostage
situation. Helping carry a piano is exactly the kind of favour you
cannot walk away from halfway up the stairs.
"""

import os

EXCUSE = (
    "Sorry I'm late \u2014 I stopped to help a man carry a piano "
    "upstairs and couldn't leave him holding it halfway."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
