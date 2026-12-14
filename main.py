#!/usr/bin/env python3
"""Loaf Achieved: A Flour-Dusted Robot's First Sourdough.

One picture: a tiny, earnest kitchen robot that has clearly lost a
fight with a bag of flour — apron and face dusted white, one glowing
eye squinting with pride — hoists a hilariously lopsided sourdough
loaf that leans like it might slide off the board.

The artwork ships beside this file as loaf.png (1024x1024, palette
PNG under the 1 MiB gate). This program delivers it, byte for byte,
to $MAKEFUN_OUTPUT_DIR/entry.png (default /output/entry.png).
Deterministic, standard library only, no network.
"""
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "loaf.png")


PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1024 * 1024  # the gate: at most 1 MiB, 1024x1024


def main():
    # Fail loudly rather than deliver a broken picture: the shipped
    # artwork must be a whole PNG inside the size gate before copying.
    with open(SOURCE, "rb") as src:
        magic = src.read(len(PNG_MAGIC))
    size = os.path.getsize(SOURCE)
    if magic != PNG_MAGIC or not (0 < size <= MAX_BYTES):
        print(f"loaf.png is not a deliverable PNG ({size} bytes)",
              file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")
    with open(SOURCE, "rb") as src, open(dest, "wb") as dst:
        shutil.copyfileobj(src, dst)
    return 0


if __name__ == "__main__":
    sys.exit(main())
