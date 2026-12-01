#!/usr/bin/env python3
"""Placard from 3026: a single-sentence museum wall card from the year
3026 explaining an ordinary 2026 household object to future archaeologists.

Writes one deadpan, specific, single-sentence placard to entry.txt.
"""

import os

# The placard: a television remote control, described in the flat, faintly
# bored voice of a real museum label. The joke is in the particulars --
# fifty buttons, three ever pressed, lost inside the very sofa it lived on.
ENTRY = (
    "Television remote control, 2026: a plastic slab bearing fifty "
    "buttons, of which its owners pressed three, kept on the arm of "
    "the sofa and lost inside the sofa at least once a week."
)


def output_dir():
    """Resolve the output directory, preferring MAKEFUN_OUTPUT_DIR."""
    for var in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        value = os.environ.get(var)
        if value:
            return value
    return "/output"


def main():
    out_dir = output_dir()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
