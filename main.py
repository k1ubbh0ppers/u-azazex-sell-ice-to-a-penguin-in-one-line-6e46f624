#!/usr/bin/env python3
"""Sell Ice to a Penguin in One Line -- entry program.

Writes the chosen one-line pitch to /output/entry.txt
(or $OUTPUT_DIR/entry.txt when that variable is set, for local testing).

The pitch is a single line of at most 199 characters, as the competition
gate requires: UTF-8 text, 1-199 characters, not only whitespace.
"""

import os

ENTRY = (
    "Your whole ocean is frozen, but can it make a cube? "
    "This one fits a glass, chills a drink, and makes you the only "
    "penguin on the iceberg with a cocktail hour."
)


def main() -> None:
    # Gate self-check, mirroring the sealed scorer: 1-199 characters,
    # a single line, and not only whitespace.
    assert 1 <= len(ENTRY) <= 199, f"entry is {len(ENTRY)} chars, must be 1-199"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be one line"
    assert ENTRY.strip(), "entry must not be only whitespace"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    print(f"wrote {len(ENTRY)} characters to {path}")


if __name__ == "__main__":
    main()
