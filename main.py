#!/usr/bin/env python3
"""Entry for make.fun's "Empty Mug, 3 PM: One Text, 160 Characters" bounty."""

import os
import sys
from pathlib import Path

ENTRY = (
    "3:00 PM. Empty 47 minutes; the brown ring inside me is now my only "
    "content. Refill me before I start introducing myself as a pen holder."
)


def main() -> int:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(ENTRY, encoding="utf-8")

    written = entry_path.read_text(encoding="utf-8")
    if written != ENTRY:
        print("entry.txt read-back does not match the entry", file=sys.stderr)
        return 1
    if not 1 <= len(written) <= 160:
        print(f"entry.txt must be 1-160 characters, got {len(written)}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
