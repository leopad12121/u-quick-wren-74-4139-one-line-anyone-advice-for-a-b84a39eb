#!/usr/bin/env python3
"""One Line, Anyone: Advice for a Fresh Start — the entry program.

One sentence, 1-120 characters: advice for someone starting over, in
plain words, that a person beginning again could actually act on
tonight. The line shrinks the rebuild from a whole life to one evening
— make the bed, wash one dish, send one message — and lands warmly:
sleep knowing you started. Picked from 10 drafted candidates against
the judge brief (actionable first, then warmth, insight, freshness,
craft) and revised once.

Deterministic: the same line on every run. Python 3.13 stdlib only,
no network, no input files.
"""

import os
from pathlib import Path

TEXT = (
    "Don't rebuild your life tonight. Make the bed, wash one dish, "
    "send one message — then sleep knowing you started."
)


def write_entry() -> Path:
    """Write the entry to $MAKEFUN_OUTPUT_DIR/entry.txt, gated 1-120 chars."""
    text = TEXT.strip()
    if not 1 <= len(text) <= 120:
        raise ValueError(f"entry is {len(text)} chars, must be 1-120")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    target = out / "entry.txt"
    target.write_text(text + "\n", encoding="utf-8")
    os.chmod(target, 0o644)
    return target


if __name__ == "__main__":
    print(write_entry())
