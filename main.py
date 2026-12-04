#!/usr/bin/env python3
"""Sell a Comb to a Bald Man in One Line — entry program.

Writes the single sales line to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt). No network, no clock, no randomness:
running it twice writes identical bytes.
"""
import os

LINE = "Fire extinguisher, $29 \u2014 for the dragon whose own breath keeps setting the curtains alight."

def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
