#!/usr/bin/env python3
"""Gold or Bitcoin: One Line, One Year Out.

Writes one line answering which is the better store of value a year
from today, and why, to /output/entry.txt.

Note on the line: the brief asked for the line "Bitcoin: a year from
now, gold will still be sitting in a vault earning nothing, while
Bitcoin's fixed scarcity, portability, and 24/7 market keep
compounding its case as the better store of value." — but that line
is 197 characters and the sealed gate only accepts 1 to 140
characters (anything longer scores Valid 0 and takes no prize). So
this entry keeps that line's wording and argument as closely as
possible in 138 characters: same pick, same vault-earning-nothing
contrast, same fixed scarcity and 24/7 market.
"""

import os

ENTRY = (
    "Bitcoin: a year from now, gold will still sit in a vault earning "
    "nothing, while Bitcoin's fixed scarcity and 24/7 market keep "
    "compounding."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Read-back verification: confirm what landed on disk is exactly
    # the entry we intended (gate requires 1-140 UTF-8 chars).
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == ENTRY, "read-back mismatch"
    assert 1 <= len(written) <= 140, "entry length out of gate range"
    print(f"Wrote {len(ENTRY)} chars to {OUTPUT_PATH} (read-back verified)")
    print(ENTRY)


if __name__ == "__main__":
    main()
