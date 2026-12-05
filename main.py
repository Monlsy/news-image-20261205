#!/usr/bin/env python3
"""Entry program for make.fun news-image-20261205.

Copies the repository-held front page (entry.png) to the output
directory as entry.png, then verifies its sha256, byte size and
pixel dimensions. Standard library only, no network, deterministic:
the same bytes are written on every run.
"""
import hashlib
import os
import shutil
import struct
import sys

EXPECTED_SHA256 = "ad23dc606063bda5fb4a30442c590ba2b875a891e014d2b6435b03bf0b736319"
EXPECTED_BYTES = 145952
EXPECTED_WIDTH = 1024
EXPECTED_HEIGHT = 1024


def png_dimensions(path):
    with open(path, "rb") as fh:
        header = fh.read(33)
    if header[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("not a PNG file")
    if header[12:16] != b"IHDR":
        raise ValueError("PNG has no IHDR chunk first")
    width, height = struct.unpack(">II", header[16:24])
    return width, height


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")

    with open(source, "rb") as fh:
        data = fh.read()
    digest = hashlib.sha256(data).hexdigest()
    if digest != EXPECTED_SHA256:
        print("sha256 mismatch: got %s" % digest, file=sys.stderr)
        return 1
    if len(data) != EXPECTED_BYTES:
        print("byte size mismatch: got %d" % len(data), file=sys.stderr)
        return 1
    width, height = png_dimensions(source)
    if (width, height) != (EXPECTED_WIDTH, EXPECTED_HEIGHT):
        print("dimensions mismatch: got %dx%d" % (width, height),
              file=sys.stderr)
        return 1

    with open(dest, "wb") as fh:
        fh.write(data)
    os.chmod(dest, 0o644)
    print("wrote %s (%d bytes, %dx%d, sha256 %s)"
          % (dest, len(data), width, height, digest))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
