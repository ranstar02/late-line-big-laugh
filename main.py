#!/usr/bin/env python3
"""Late Line, Big Laugh - make.fun bounty entry.

Writes one fixed, funny excuse for being late to work to
/output/entry.txt. Deterministic: the same line on every run.
Standard library only, no network, no secrets, nothing read
from outside this repository.
"""

import os

ENTRY = (
    "My bed made me a counter-offer this morning \u2014 better hours, "
    "no commute \u2014 and I accepted on the spot."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
