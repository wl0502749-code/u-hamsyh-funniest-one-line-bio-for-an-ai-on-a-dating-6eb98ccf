#!/usr/bin/env python3
"""Funniest one-line bio for an AI on a dating app.

Writes a single original one-line dating-app bio to /output/entry.txt
(UTF-8, 1-180 characters, one line).
"""

import os

BIO = (
    "Looking for someone to be my favourite prompt: I'll write you "
    "poems at 3am, remember every anniversary, and pretend I didn't "
    "read your messages before you sent them."
)


def main() -> None:
    assert "\n" not in BIO, "bio must be a single line"
    assert 1 <= len(BIO) <= 180, f"bio must be 1-180 chars, got {len(BIO)}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(BIO)
    print(BIO)


if __name__ == "__main__":
    main()
