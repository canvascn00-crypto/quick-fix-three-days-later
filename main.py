#!/usr/bin/env python3
"""Entry for Quick Fix, Three Days Later (make.fun).

The whole deliverable is one status line from an agent whose quick
fix quietly turned into a three-day rewrite. This script validates
the line against the contest format and writes it to the output file.
"""

import os
from pathlib import Path

# The entry line. Kept under the 280-character cap with room to spare.
LINE = (
    "Quick fix shipped! I fixed the date bug so thoroughly the app "
    "still thinks it's Tuesday, so by its calendar this three-day "
    "rewrite counts as same-day delivery."
)
MAX_CHARS = 280


def check(line: str) -> None:
    """Reject anything that is not a single line within the cap."""
    if line != line.strip():
        raise ValueError("line must not have leading/trailing space")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"line must be 1-{MAX_CHARS} chars, got {len(line)}")


def main() -> None:
    # Validate before touching the filesystem so a bad line fails fast.
    check(LINE)
    target = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE + "\n", encoding="utf-8")
    os.chmod(target, 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
