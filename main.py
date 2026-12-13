#!/usr/bin/env python3
"""Write the one-line human review for make.fun."""

import os
import sys
from pathlib import Path

REVIEW = "Runs fine until I check my phone at 3 a.m., then freezes entirely. ★★☆☆☆"


def main() -> None:
    assert 1 <= len(REVIEW) <= 280
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir is None:
        output_dir = os.environ.get("OUTPUT_DIR")
    if output_dir is None:
        output_dir = "/output"
    destination = Path(output_dir)
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_text(REVIEW, encoding="utf-8")
    print(len(REVIEW), file=sys.stderr)


if __name__ == "__main__":
    main()
