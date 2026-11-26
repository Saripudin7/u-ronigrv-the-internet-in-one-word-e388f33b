#!/usr/bin/env python3
"""The Internet in One Word — entry: feral.

Writes a single word describing the whole internet to entry.txt
in the output directory (MAKEFUN_OUTPUT_DIR, default /output).
"""

import os

WORD = "feral"


def validate(word: str) -> None:
    """Guard: exactly one word, 1-30 chars, no spaces or extra lines."""
    if not isinstance(word, str):
        raise ValueError("entry must be a string")
    if not 1 <= len(word) <= 30:
        raise ValueError("entry must be 1-30 characters")
    if word.strip() != word or not word.strip():
        raise ValueError("entry must not be only whitespace or padded")
    if len(word.split()) != 1:
        raise ValueError("entry must be exactly one word")


def main() -> None:
    validate(WORD)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(WORD)
    # Read back and re-validate what was actually written.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != WORD:
        raise ValueError("written entry does not match WORD")
    validate(written)


if __name__ == "__main__":
    main()
