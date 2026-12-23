#!/usr/bin/env python3
"""Late Again: The One-Line Excuse Contest entry.

Writes one funny one-line excuse for being late (<=160 chars) to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
"""
import os

EXCUSE = "My alarm and I are in a committed relationship; the snooze button is just the third wheel."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(EXCUSE)

if __name__ == "__main__":
    main()