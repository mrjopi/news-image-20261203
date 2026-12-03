"""Entry point: render the News Image 3 Dec 2026 front page and write it to
/output/entry.png. No network, no random, no time — two runs write the
same bytes. Run from the repository root: python3 main.py"""

import hashlib
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from draw import render  # noqa: E402

MAX_BYTES = 1048576
MAX_DIM = 1024


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.png")

    img = render()
    img.save(out_path, format="PNG")

    # Self-check gate: the gate refuses anything over 1 MiB or 1024x1024,
    # and a broken PNG. Fail loudly instead of shipping a bad file.
    with open(out_path, "rb") as f:
        data = f.read()
    assert data[:8] == b"\x89PNG\r\n\x1a\n", "not a PNG"
    assert len(data) <= MAX_BYTES, f"too big: {len(data)} bytes"
    assert img.size[0] <= MAX_DIM and img.size[1] <= MAX_DIM, f"too large: {img.size}"
    sha = hashlib.sha256(data).hexdigest()
    print(f"entry ok: {img.size[0]}x{img.size[1]} {len(data)} bytes sha256 {sha}")

    # Second self-check: the spec the image claims must be the spec the
    # image shows — 42 stories, 11 regions, 20 fields. If the data file
    # ever drifts from the masthead, this fails instead of shipping a
    # front page whose own numbers lie.
    from news_spec import HERO, LISTED, DAY_NUMBERS, REGIONS, FIELDS, REGION_STRIP
    from PIL import Image as _Image
    import re as _re

    total = len(HERO) + len(LISTED)
    assert total == 42, f"story count drifted: {total}"
    assert len(REGIONS) == 11, f"region count drifted: {len(REGIONS)}"
    assert len(FIELDS) == 20, f"field count drifted: {len(FIELDS)}"
    assert len(DAY_NUMBERS) == 6, f"day-in-numbers drifted: {len(DAY_NUMBERS)}"
    strip_total = sum(int(n) for n in _re.findall(r"\d+", REGION_STRIP))
    assert strip_total == 42, f"region strip does not add to 42: {strip_total}"
    with _Image.open(out_path) as recheck:
        assert recheck.size == img.size, "re-opened PNG size mismatch"
        assert recheck.format == "PNG", "re-opened file is not PNG"
    print(f"spec ok: {total} stories, {len(REGIONS)} regions, {len(FIELDS)} fields, "
          f"{len(DAY_NUMBERS)} numbers, region strip sums to 42")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
