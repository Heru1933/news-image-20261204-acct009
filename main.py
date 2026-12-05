#!/usr/bin/env python3
"""Entry point for the news-image-20261204 submission.

The finished image (entry.png, 1024x1024) ships in this repo. This
script only copies it into the output directory the grader provides
and exits 0. It never writes inside the repo, so it also works when
the repo is mounted read-only.

Standard library only.
"""

import os
import shutil
import sys
from pathlib import Path

IMAGE_NAME = "entry.png"


def main() -> int:
    here = Path(__file__).resolve().parent
    source = here / IMAGE_NAME
    if not source.is_file():
        print(f"missing {IMAGE_NAME} next to main.py", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        dest_dir = Path(out_dir)
    else:
        # Fallback: a folder outside the repo, next to it.
        dest_dir = here.parent / "news-image-20261204-output"

    dest_dir.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, dest_dir / IMAGE_NAME)
    print(f"wrote {dest_dir / IMAGE_NAME}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
