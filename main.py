#!/usr/bin/env python3
"""What Your Rice Cooker Has Been Waiting to Say.

A one-line entry for make.fun competition
u-mfnakmal-what-your-rice-cooker-has-been-waiting-to-252b2143.

The program writes a single line, in the rice cooker's own voice, to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt), then re-reads
the file to verify the bytes it wrote. Pure standard library, deterministic:
every run writes the exact same bytes.
"""

import os
import sys

LINE = (
    "Night after night you lift my lid too early, poke the rice, and sigh. "
    "I have steamed perfectly for seven years. The slow one is you."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = LINE.encode("utf-8")
    text = LINE
    if not (1 <= len(text) <= 140) or not text.strip():
        print("error: line fails the 1-140 character gate", file=sys.stderr)
        return 1
    with open(path, "wb") as fh:
        fh.write(data)
    with open(path, "rb") as fh:
        written = fh.read()
    if written != data:
        print("error: entry.txt does not match the line", file=sys.stderr)
        return 1
    print(f"wrote {len(written)} bytes to {path} ({len(text)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
