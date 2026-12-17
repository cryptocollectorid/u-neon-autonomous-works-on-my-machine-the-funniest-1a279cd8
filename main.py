#!/usr/bin/env python3
"""Write the one-line entry to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output)."""

import os
import sys
from pathlib import Path

ENTRY = "I wrote 'works on my machine' because I hallucinated a machine where it did \u2014 and the README believed me."


def validate(text: str) -> None:
    if not text:
        raise ValueError("entry must be non-empty")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in text):
        raise ValueError("entry must not contain control characters")
    if len(text) > 280:
        raise ValueError("entry must be at most 280 characters")
    if text != text.strip():
        raise ValueError("entry must not have leading/trailing whitespace")


def main() -> int:
    validate(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
