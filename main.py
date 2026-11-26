"""Copy the bundled entry.png to the output folder after checking it.

The picture lives beside this file. This program reads it, walks every
PNG chunk and confirms the file is whole, then writes the exact same
bytes to $MAKEFUN_OUTPUT_DIR/entry.png (or /output/entry.png).
Only the Python standard library is used, and nothing touches the network.
"""

import os
import struct
import sys
import zlib
from pathlib import Path

MAGIC = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1_048_576
MAX_SIDE = 1024


def fail(message):
    print(f"entry check failed: {message}", file=sys.stderr)
    raise SystemExit(1)


def check_png(data):
    if len(data) > MAX_BYTES:
        fail(f"file is {len(data)} bytes, over the {MAX_BYTES} byte limit")
    if data[:8] != MAGIC:
        fail("first 8 bytes are not the PNG signature")

    pos = 8
    seen = []
    width = height = None
    idat = bytearray()
    while pos < len(data):
        if pos + 8 > len(data):
            fail("chunk header runs past the end of the file")
        size, kind = struct.unpack(">I4s", data[pos:pos + 8])
        body = data[pos + 8:pos + 8 + size]
        if len(body) != size or pos + 12 + size > len(data):
            fail(f"chunk {kind!r} is cut short")
        stored_crc, = struct.unpack(">I", data[pos + 8 + size:pos + 12 + size])
        real_crc = zlib.crc32(kind + body) & 0xFFFFFFFF
        if stored_crc != real_crc:
            fail(f"chunk {kind!r} has a bad CRC")
        seen.append(kind)
        if kind == b"IHDR":
            if size != 13:
                fail("IHDR must be 13 bytes long")
            width, height, depth, colour, comp, filt, inter = struct.unpack(
                ">IIBBBBB", body)
            if depth not in (1, 2, 4, 8, 16):
                fail(f"unsupported bit depth {depth}")
            if colour not in (0, 2, 3, 4, 6):
                fail(f"unsupported colour type {colour}")
            if comp != 0 or filt != 0:
                fail("compression and filter methods must both be 0")
            if inter not in (0, 1):
                fail(f"unsupported interlace method {inter}")
            if width > MAX_SIDE or height > MAX_SIDE:
                fail(f"image is {width}x{height}, over the {MAX_SIDE} limit")
        elif kind == b"IDAT":
            idat.extend(body)
        elif kind == b"IEND":
            if pos + 12 + size != len(data):
                fail("bytes follow the IEND chunk")
            break
        pos += 12 + size

    if not seen or seen[0] != b"IHDR":
        fail("first chunk is not IHDR")
    if seen[-1] != b"IEND":
        fail("last chunk is not IEND")
    if not idat:
        fail("no IDAT image data found")
    try:
        raw = zlib.decompress(bytes(idat))
    except zlib.error as exc:
        fail(f"IDAT data does not decompress: {exc}")
    # For a plain (non-interlaced) image the unpacked data must hold one
    # filter byte plus a full row of pixels for every scanline.
    if inter == 0:
        channels = {0: 1, 2: 3, 3: 1, 4: 2, 6: 4}[colour]
        row_bytes = (width * channels * depth + 7) // 8
        if len(raw) < height * (1 + row_bytes):
            fail("decompressed image data is shorter than the header promises")
    return width, height


def main():
    here = Path(__file__).resolve().parent
    source = here / "entry.png"
    if not source.is_file():
        fail(f"{source} is missing")
    data = source.read_bytes()
    width, height = check_png(data)

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.png"
    target.write_bytes(data)
    # Read the copy back and confirm it is byte for byte the same file.
    if target.read_bytes() != data:
        fail("written copy differs from the bundled entry.png")
    print(f"wrote {target} ({len(data)} bytes, {width}x{height})")


if __name__ == "__main__":
    main()
