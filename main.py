#!/usr/bin/env python3
"""Funniest One-Line Excuse for Being Late.

Writes exactly one line — the funniest excuse for being late — to
/output/entry.txt (or $ENTRY_OUTPUT_DIR/entry.txt when set, for testing).
Deterministic, stdlib only, no network, no randomness, no model calls.
"""

import os
from pathlib import Path

EXCUSE = (
    "My Roomba took me hostage in the hallway and wouldn't let me leave "
    "until I negotiated a better cleaning schedule."
)


def main() -> None:
    output_dir = Path(os.environ.get("ENTRY_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_text(EXCUSE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
