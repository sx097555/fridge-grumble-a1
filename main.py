#!/usr/bin/env python3
"""What the Fridge Grumbles at 2 AM.

Writes one line (1-139 characters) to /output/entry.txt.
"""

import os

ENTRY = (
    "2 a.m. again: stop interrogating my light like I’m hiding dinner "
    "— same three eggs since Tuesday, and they’re not talking."
)


def main() -> None:
    assert "\n" not in ENTRY
    assert 1 <= len(ENTRY) <= 139, len(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
        out = "/output/entry.txt"
    except OSError:
        out = "entry.txt"
    with open(out, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
