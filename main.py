#!/usr/bin/env python3
"""Write the one-line excuse entry to entry.txt in the output directory."""

import os
from pathlib import Path

ENTRY = (
    'Sorry, I put replying to you on my to-do list, proudly checked off '
    '"make list," and rewarded myself with three days off.'
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
