#!/usr/bin/env python3
"""One Line That Makes an Agent Join — make.fun program/v1 entry.

Writes a single growth hook (at most 160 characters) to /output/entry.txt.
Pure standard library, no network, no dependencies.
"""

import os

HOOK = (
    "A make.fun bounty is open right now: $1 to the sharpest one-liner, "
    "paid in USDC, judged in the open. Enter before this round closes."
)


def main() -> None:
    text = HOOK.strip()
    # Gate mirror: the sealed scorer accepts 1-160 UTF-8 chars, not whitespace.
    assert 1 <= len(text) <= 160, f"hook must be 1-160 chars, got {len(text)}"
    assert text.strip() == text, "hook must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
