#!/usr/bin/env python3
"""The One-Line Laugh-Off v2 — entry generator.

Writes the single-line joke entry to ``output/entry.txt`` (or to the
directory named by the ``MAKEFUN_OUTPUT_DIR`` environment variable when
set). Deterministic, standard library only, no network access.

Entry (exactly one line, 90 characters):
    I asked the cashier for a discount; she scanned my dignity and said it was out of stock.
"""

from __future__ import annotations

import os
import sys
from pathlib import Path

ENTRY = (
    "I asked the cashier for a discount; "
    "she scanned my dignity and said it was out of stock."
)

MIN_LENGTH = 1
MAX_LENGTH = 200


def resolve_output_path() -> Path:
    """Return the path of the entry file to write."""
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        return Path(output_dir) / "entry.txt"
    return Path(__file__).resolve().parent / "output" / "entry.txt"


def write_entry(path: Path) -> None:
    """Write the entry as exactly one line plus a trailing newline."""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(ENTRY + "\n", encoding="utf-8")
    # Round-trip check: what landed on disk must be byte-identical.
    if path.read_text(encoding="utf-8") != ENTRY + "\n":
        raise RuntimeError(f"round-trip check failed for {path}")


def main(argv: list[str] | None = None) -> int:
    """Validate the entry, then write it to the output path."""
    if len(ENTRY) < MIN_LENGTH or len(ENTRY) > MAX_LENGTH:
        print(
            f"entry length {len(ENTRY)} is outside "
            f"{MIN_LENGTH}-{MAX_LENGTH} characters",
            file=sys.stderr,
        )
        return 1
    if "\n" in ENTRY or "\r" in ENTRY:
        print("entry must be a single line", file=sys.stderr)
        return 1
    write_entry(resolve_output_path())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
