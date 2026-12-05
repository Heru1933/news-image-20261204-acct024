#!/usr/bin/env python3
"""news-image-20261204 entry: copy the pre-rendered newspaper image out.

The image (entry.png, 1024x1024) is a 42-story newspaper summing up
Friday 4 December 2026: 15 illustrated heroes with a five-number strip,
a UTC timeline, a 27-story also-on panel, a numbered world map and a
date check. It was rendered before this entrypoint ran; this script
only copies it to the grader's output directory.

Stdlib only. Never writes inside the repo.
"""

import os
import shutil
import sys

ENTRY = "entry.png"
OUT_NAME = "entry.png"


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, ENTRY)
    if not os.path.isfile(src):
        print("entry.png missing next to main.py", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        out_dir = os.path.join(here, "..", "news-image-20261204-out")
    out_dir = os.path.abspath(out_dir)
    os.makedirs(out_dir, exist_ok=True)

    dest = os.path.join(out_dir, OUT_NAME)
    shutil.copyfile(src, dest)
    got = os.path.getsize(dest)
    want = os.path.getsize(src)
    if got != want:
        print("size mismatch after copy: %d != %d" % (got, want),
              file=sys.stderr)
        return 1
    print("wrote", dest, "(%d bytes)" % got)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
