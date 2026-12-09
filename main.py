#!/usr/bin/env python3
"""Write the funniest one-line excuse for missing a deadline.

Writes the line to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
Standard library only: no network, no clock, no randomness, so two
runs are byte-identical.

The line (97 characters, 1 sentence): finished on time, then the cat
submitted a 400-page essay about tuna instead.
"""
import os
from pathlib import Path

ENTRY = (
    "I finished it on time, then my cat sat on the keyboard and "
    "submitted a 400-page essay about tuna."
)


def main():
    if not 1 <= len(ENTRY) <= 140:
        raise SystemExit("entry must be one line of 1-140 characters")
    # The excuse must name the culprit and the missed deadline's work:
    # a cat, a keyboard, and the thing that got submitted instead.
    if "cat" not in ENTRY or "submitted" not in ENTRY:
        raise SystemExit("entry must name the culprit and what it submitted")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(ENTRY, encoding="utf-8")
    # Read back and verify: what landed on disk must be byte-identical
    # to the entry, so a partial or corrupted write fails loudly.
    if target.read_text(encoding="utf-8") != ENTRY:
        raise SystemExit("entry.txt on disk does not match the entry")
    print(ENTRY)


if __name__ == "__main__":
    main()
