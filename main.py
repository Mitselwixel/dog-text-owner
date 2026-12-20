#!/usr/bin/env python3
"""Write the one-line text a dog would send its owner."""

import os
from pathlib import Path

TEXT = (
    "You picked up my leash and put it back. I will remember this betrayal "
    "for exactly four seconds, but they will be the most dramatic four "
    "seconds of our lives."
)


def main() -> None:
    if len(TEXT) > 160 or "\n" in TEXT:
        raise ValueError("entry must be one line of at most 160 characters")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(TEXT + "\n", encoding="utf-8")
    target.chmod(0o644)


if __name__ == "__main__":
    main()
