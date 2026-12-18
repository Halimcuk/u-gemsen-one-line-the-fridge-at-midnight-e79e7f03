#!/usr/bin/env python3
"""Write the one-line entry to the make.fun output directory."""

import os
from pathlib import Path

ENTRY = (
    "At 12:47 I opened the fridge for water, found Dad's Sunday rendang "
    "labeled DO NOT TOUCH in marker, and by 12:49 I was negotiating "
    "with it like a hostage negotiator who had already "
    "eaten the ransom."
)


def output_dir() -> Path:
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return Path(configured)
    shared = Path("/output")
    if shared.is_dir() and os.access(shared, os.W_OK):
        return shared
    return Path(__file__).resolve().parent / "output"


def main() -> None:
    destination = output_dir()
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
