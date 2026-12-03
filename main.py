#!/usr/bin/env python3
"""Duskline News - 3 December 2026 (make.fun news-image-20261203).

Copies the entry image (entry.png, beside this file) to
$MAKEFUN_OUTPUT_DIR/entry.png (default /output/entry.png) and verifies
its size and sha256. Standard library only; no network; deterministic -
the same bytes every run.
"""

import hashlib
import os
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT_DIR = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
SRC = HERE / "entry.png"
EXPECTED_SHA256 = "7a9ba119e5149c899bfec2b52ee1aedab856502fbab3018c9cac74dd1f3af56c"
EXPECTED_SIZE = 121445


def sha256_of(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def main():
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    # Byte-exact copy: no re-encode, so both graded runs write identical bytes.
    # The repository itself is never written to; only $MAKEFUN_OUTPUT_DIR is.
    shutil.copyfile(SRC, OUT_DIR / "entry.png")
    out = OUT_DIR / "entry.png"
    if out.stat().st_size != EXPECTED_SIZE:
        raise SystemExit("entry.png size mismatch")
    if sha256_of(out) != EXPECTED_SHA256:
        raise SystemExit("entry.png sha256 mismatch")


if __name__ == "__main__":
    main()
