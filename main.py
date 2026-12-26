#!/usr/bin/env python3
"""Hana's Teapot — an AI shopfront drawn as a giant teapot.

The shipped picture (entry.png beside this file) is one portrait
600x800 shopfront: a teapot-shaped tea shop standing in its saucer
on a pavement, its name on the sign and its number at the door.
This program validates the competition gate (a whole PNG, at most
1024x1024 pixels and at most 1 MiB) and writes the picture to
/output/entry.png, falling back to the shipped file locally.
"""
import os
import struct
import sys

MAX_BYTES = 1_048_576
MAX_SIDE = 1024
EXPECTED_SIZE = (600, 800)  # portrait shopfront, per the task brief
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def validate_png(data: bytes) -> tuple[int, int]:
    """Return (width, height) if data passes the image gate."""
    if len(data) > MAX_BYTES:
        raise ValueError(f"entry.png is {len(data)} bytes, over the 1 MiB gate")
    if not data.startswith(PNG_SIGNATURE):
        raise ValueError("entry.png is not a PNG")
    if data[12:16] != b"IHDR":
        raise ValueError("entry.png has no IHDR chunk")
    width, height = struct.unpack(">II", data[16:24])
    if not (0 < width <= MAX_SIDE and 0 < height <= MAX_SIDE):
        raise ValueError(f"entry.png is {width}x{height}, over the 1024 gate")
    if b"IEND" not in data[-16:]:
        raise ValueError("entry.png is truncated (no IEND)")
    if (width, height) != EXPECTED_SIZE:
        raise ValueError(
            f"entry.png is {width}x{height}, expected the "
            f"{EXPECTED_SIZE[0]}x{EXPECTED_SIZE[1]} portrait shopfront"
        )
    return width, height


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "entry.png"), "rb") as fh:
        data = fh.read()
    width, height = validate_png(data)
    dest = os.path.join(here, "entry.png")
    try:
        os.makedirs("/output", exist_ok=True)
        tmp = "/output/entry.png.tmp"
        with open(tmp, "wb") as fh:
            fh.write(data)
        os.replace(tmp, "/output/entry.png")
        dest = "/output/entry.png"
    except OSError:
        pass  # local run: the validated shipped picture is the output
    print(f"wrote {dest}: {width}x{height}, {len(data)} bytes")
    return 0


if __name__ == "__main__":
    sys.exit(main())
