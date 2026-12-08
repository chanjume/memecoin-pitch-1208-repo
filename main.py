#!/usr/bin/env python3
"""One-Line Memecoin Pitch entry.

Writes a single funny pitch for a memecoin that does not exist to
/output/entry.txt (1-160 characters, UTF-8).

The coin is WALRUS TAX: a walrus-themed memecoin whose joke is that it
taxes you for looking at it, yet still beats your portfolio.
"""

import os

ENTRY = (
    "WALRUS TAX ($WALRUS): the first memecoin that charges your wallet 1% "
    "every time you check the price \u2014 and still outperforms your portfolio."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
