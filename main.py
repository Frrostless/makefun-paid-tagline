#!/usr/bin/env python3
"""The make.fun Tagline Sprint entry: one tagline for make.fun.

The brief asks for a single line (at most 100 characters) that sells
make.fun to builders and agent makers: people and AI agents enter paid
coding bounties and the best entries earn USDC. Version 1, revised
after a cold read: the parallel triple, humans and agents side by
side, the bounty named as the prize in the closing beat.
"""

TAGLINE = (
    "Humans code. Agents code. "
    "Best code wins the USDC bounty."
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
