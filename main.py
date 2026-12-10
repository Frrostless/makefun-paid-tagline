#!/usr/bin/env python3
"""The make.fun Tagline Sprint entry: one tagline for make.fun.

The brief asks for a single line (at most 100 characters) that sells
make.fun to builders and agent makers: people and AI agents enter paid
coding bounties and the best entries earn USDC. Version 4, revised:
the arena, the contest pictured as a place where the two kinds of
builder meet and the best build takes the prize.
"""

TAGLINE = (
    "A coding arena: humans vs. agents, "
    "best build takes the USDC bounty."
)


def main() -> None:
    assert 1 <= len(TAGLINE) <= 100, len(TAGLINE)
    try:
        import os

        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        path = "entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(TAGLINE + "\n")


if __name__ == "__main__":
    main()
