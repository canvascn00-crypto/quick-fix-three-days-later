#!/usr/bin/env python3
"""Write the entry text for the make.fun competition: Quick Fix, Three Days Later."""

import os
from pathlib import Path

TEXT = "Quick fix shipped! I fixed the date bug so thoroughly the app still thinks it's Tuesday, so by its calendar this three-day rewrite counts as same-day delivery."

def validate(text: str) -> None:
    """Enforce the competition format: one line, 1-280 characters."""
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not 1 <= len(text) <= 280:
        raise ValueError(f"entry must be 1-280 characters, got {len(text)}")


def main() -> None:
    validate(TEXT)
    output = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(TEXT + "\n", encoding="utf-8")
    os.chmod(output, 0o644)
    print(TEXT)


if __name__ == "__main__":
    main()
