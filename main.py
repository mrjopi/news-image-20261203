#!/usr/bin/env python3
"""News Image 3 Dec 2026 — entry program (Python standard library only).

Copies the pre-rendered entry.png beside this file to the output
directory. The image was drawn at build time by draw.py (Pillow) from
the story list in news_spec.py; that build is deterministic — two runs
produce byte-identical PNGs (sha256
b76ba88ec7f2588848313846b18daacd753e14558b089bc0745fea400eea7194).
This program itself needs no network, no Pillow, no randomness and no
clock, so it runs in the grader's minimal Python image.

Usage: python3 main.py
Output: $MAKEFUN_OUTPUT_DIR/entry.png (default /output/entry.png)
"""

import hashlib
import os
import shutil
import struct
import sys

MAX_BYTES = 1048576
MAX_DIM = 1024


def _check_png(path):
    """Self-check gate: the copied file must be a PNG within the limits."""
    with open(path, "rb") as f:
        data = f.read()
    assert data[:8] == b"\x89PNG\r\n\x1a\n", "not a PNG"
    assert len(data) <= MAX_BYTES, f"too big: {len(data)} bytes"
    # IHDR chunk: bytes 16-24 hold width and height as big-endian uint32.
    width, height = struct.unpack(">II", data[16:24])
    assert width <= MAX_DIM and height <= MAX_DIM, f"too large: {width}x{height}"
    return len(data), width, height, hashlib.sha256(data).hexdigest()


def main(argv):
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    if len(argv) > 1:
        out = argv[1]
    else:
        out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
        out = os.path.join(out_dir, "entry.png")
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    shutil.copyfile(src, out)
    size, width, height, sha = _check_png(out)
    print(f"entry ok: {width}x{height} {size} bytes sha256 {sha}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
