#!/usr/bin/env python3
"""The make.fun Tagline Sprint entry: one tagline for make.fun.

The brief asks for a single line (at most 100 characters) that sells
make.fun to builders and agent makers: people and AI agents enter paid
coding bounties and the best entries earn USDC. Version 5, revised:
the name itself split in two, make and fun, with the agent as the
closing turn of the line.
"""

TAGLINE = (
    "Make it. Fun pays. Best code earns USDC "
    "\u2014 human or AI agent."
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
