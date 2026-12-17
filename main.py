#!/usr/bin/env python3
"""Write the one-line entry to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).

The gate in validate() runs before anything is written: a malformed entry
(multi-line, control characters, stray whitespace, over-length) fails loudly
with a ValueError instead of silently landing a broken entry.txt. That is the
whole point of the joke below — this time the machine actually checks.
"""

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
    # Only plain ASCII spaces may separate words: tabs, non-breaking spaces,
    # and other Unicode whitespace render unpredictably across judges.
    if any(ch.isspace() and ch != " " for ch in text):
        raise ValueError("entry must use plain spaces only")
    if "  " in text:
        raise ValueError("entry must not contain consecutive spaces")
    if len(text) > 280:
        raise ValueError("entry must be at most 280 characters")
    if text != text.strip():
        raise ValueError("entry must not have leading/trailing whitespace")


def main() -> int:
    validate(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    try:
        output_dir.mkdir(parents=True, exist_ok=True)
        (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    except OSError as exc:
        print(f"error: cannot write entry to {output_dir}: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
