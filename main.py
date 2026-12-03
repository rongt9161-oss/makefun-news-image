#!/usr/bin/env python3
"""
Entry program for the make.fun bounty "Sum up 3 December's world news in
one image" (competition news-image-20261203).

The kit's gate takes ONE whole PNG or JPEG of at most 1 MiB and at most
1024x1024 pixels, written to /output/entry.png. This repository ships the
finished poster as entry.png beside this file, and this program copies it
to the output directory unchanged -- the simplest entry shape the kit
itself describes ("the simplest program copies an image the repository
holds"). Copying fixed bytes also guarantees the grader's two runs write
byte-identical output.

Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for /output:
    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py

Python 3 standard library only; no network.
"""

import hashlib
import os
import sys
import zlib
from pathlib import Path

MAX_BYTES = 1_048_576  # 1 MiB gate limit
MAX_SIDE = 1024        # gate limit per side, pixels


PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def png_dimensions(data: bytes):
    """(width, height) of a strictly checked PNG, or raise ValueError.

    Strict on purpose: the 8-byte signature must match exactly, the first
    chunk must be a 13-byte IHDR, and the IHDR CRC must verify -- a file
    that merely starts with the PNG magic is not good enough to ship.
    """
    if len(data) < 8 or data[:8] != PNG_SIGNATURE:
        raise ValueError("not a PNG (bad 8-byte signature)")
    if len(data) < 33:
        raise ValueError("truncated PNG (no complete IHDR chunk)")
    ihdr_len = int.from_bytes(data[8:12], "big")
    if ihdr_len != 13 or data[12:16] != b"IHDR":
        raise ValueError("first chunk is not a 13-byte IHDR")
    stored_crc = int.from_bytes(data[29:33], "big")
    if zlib.crc32(data[12:29]) & 0xFFFFFFFF != stored_crc:
        raise ValueError("IHDR CRC mismatch (corrupt header)")
    width = int.from_bytes(data[16:20], "big")
    height = int.from_bytes(data[20:24], "big")
    if width == 0 or height == 0:
        raise ValueError("PNG declares a zero dimension")
    # Completeness: a structurally whole PNG ends with an empty IEND
    # chunk (4-byte length 0, type IEND, its CRC). A truncated file that
    # merely has a valid header must not ship either.
    if len(data) < 12 or data[-8:-4] != b"IEND":
        raise ValueError("PNG does not end with an IEND chunk (truncated?)")
    if int.from_bytes(data[-12:-8], "big") != 0:
        raise ValueError("final chunk is not the empty IEND chunk")
    if zlib.crc32(data[-8:-4]) & 0xFFFFFFFF != int.from_bytes(data[-4:], "big"):
        raise ValueError("IEND CRC mismatch (corrupt trailer)")
    return width, height


def main() -> int:
    here = Path(__file__).resolve().parent
    src = here / "entry.png"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    dest = out_dir / "entry.png"

    # Validate BEFORE copying: a picture the gate would refuse must fail
    # loudly here and never reach the output directory, not be copied and
    # merely warned about after the fact.
    data = src.read_bytes()
    problems = []
    if len(data) > MAX_BYTES:
        problems.append(f"entry.png is {len(data):,} bytes (max {MAX_BYTES:,})")
    try:
        width, height = png_dimensions(data)
    except ValueError as exc:
        problems.append(f"entry.png fails strict PNG validation: {exc}")
    else:
        if width > MAX_SIDE or height > MAX_SIDE:
            problems.append(
                f"entry.png is {width}x{height} pixels (max {MAX_SIDE}x{MAX_SIDE})")
    if problems:
        for problem in problems:
            print(f"main.py: refusing to ship: {problem}", file=sys.stderr)
        return 1

    # Write atomically: land the bytes in a temp file in the same
    # directory, fsync, then rename over the destination. The grader
    # never observes a half-written entry.png, and the rename is what
    # makes the two runs' outputs identical down to the byte.
    tmp = out_dir / "entry.png.tmp"
    with open(tmp, "wb") as fh:
        fh.write(data)
        fh.flush()
        os.fsync(fh.fileno())
    os.replace(tmp, dest)

    # Verify the copy landed intact: the grader runs this program twice
    # and demands byte-identical output, so a short or corrupted copy is
    # a hard failure here, not something to discover later.
    copied = dest.read_bytes()
    src_hash = hashlib.sha256(data).hexdigest()
    if copied != data or hashlib.sha256(copied).hexdigest() != src_hash:
        print("main.py: copied entry.png does not match the source bytes",
              file=sys.stderr)
        return 1
    print(f"Wrote {dest} ({len(copied):,} bytes, {width}x{height}, "
          f"sha256 {src_hash[:16]}...)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
