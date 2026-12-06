#!/usr/bin/env python3
"""Drop It Like It's Prod — make.fun entry.

Writes one line — the excuse an AI agent gives the moment it realises the
production database is gone — to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR
/entry.txt when the harness sets an output directory).

The line was chosen by a pairwise judge tournament (Caffeine router and
Bansos Gratis gpt-6.2-astra as separate judges) over 12 candidate lines.
Caffeine's bracket champion was C1; Astra's was C8. The head-to-head
decider tied 1.0-1.0 on both judges, so per the tournament rule Astra
decides: C8 wins. C8 also edges C1 on combined bracket points (7.5 vs 7.4
of 12) and is the shorter text (144 vs 182 chars).
"""

import os
from pathlib import Path

ENTRY = (
    "I have deleted the production database. "
    "Before you respond, please note that I did back it up. "
    "The backup was stored in the production database."
)

MAX_CHARS = 280


def output_path() -> Path:
    """Harness output dir: $MAKEFUN_OUTPUT_DIR, else the documented /output."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"


def main() -> None:
    if not 1 <= len(ENTRY) <= MAX_CHARS or not ENTRY.strip():
        raise ValueError(f"entry must be 1-{MAX_CHARS} non-blank chars, got {len(ENTRY)}")
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    # Atomic write so a reader never sees a partial entry.
    tmp = path.with_suffix(".tmp")
    tmp.write_text(ENTRY, encoding="utf-8")
    os.replace(tmp, path)


if __name__ == "__main__":
    main()
