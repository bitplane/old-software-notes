#!/usr/bin/env python3
"""Read FLO 2.0 one-plane FCSPic files and the supplied raw room screens."""

import argparse
import json
import struct
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class Bitmap:
    width: int
    height: int
    palette: tuple[tuple[int, int, int], ...]
    body: bytes
    aspect: tuple[int, int] | None = None
    origin: tuple[int, int] | None = None
    page: tuple[int, int] | None = None
    view_mode: int | None = None
    chunks: tuple[tuple[str, int], ...] = ()
    compression: int = 0

    @property
    def row_bytes(self) -> int:
        return 2 * ((self.width + 15) // 16)

    def index_rows(self):
        """Yield top-to-bottom rows of palette indices, excluding row padding."""
        for y in range(self.height):
            start = y * self.row_bytes
            row = self.body[start:start + self.row_bytes]
            yield bytes((row[x // 8] >> (7 - x % 8)) & 1 for x in range(self.width))

    def write_ppm(self, path: Path) -> None:
        colors = tuple(bytes(rgb) for rgb in self.palette[:2])
        with path.open("wb") as output:
            output.write(f"P6\n{self.width} {self.height}\n255\n".encode("ascii"))
            for row in self.index_rows():
                output.write(b"".join(colors[index] for index in row))


def decode_byterun1(body: bytes, row_bytes: int, height: int) -> bytes:
    cursor = 0
    pixels = bytearray()
    for y in range(height):
        end_of_row = (y + 1) * row_bytes
        while len(pixels) < end_of_row:
            if cursor == len(body):
                raise ValueError("truncated ByteRun1 row")
            code = body[cursor]
            cursor += 1
            if code == 128:
                continue
            if code < 128:
                count = code + 1
                if cursor + count > len(body):
                    raise ValueError("truncated ByteRun1 literal")
                run = body[cursor:cursor + count]
                cursor += count
            else:
                if cursor == len(body):
                    raise ValueError("truncated ByteRun1 repeat")
                run = bytes((body[cursor],)) * (257 - code)
                cursor += 1
            if len(pixels) + len(run) > end_of_row:
                raise ValueError("ByteRun1 run crosses a row boundary")
            pixels.extend(run)
    if any(code != 128 for code in body[cursor:]):
        raise ValueError("extra data follows the last ByteRun1 row")
    return bytes(pixels)


def read_fcspic(data: bytes) -> Bitmap:
    """Parse a one-plane, unmasked IFF ILBM drawing."""
    if len(data) < 12 or data[:4] != b"FORM" or data[8:12] != b"ILBM":
        raise ValueError("expected FORM ILBM")
    end = 8 + int.from_bytes(data[4:8], "big")
    if end != len(data):
        raise ValueError("FORM size does not match the file size")

    chunks = {}
    directory = []
    cursor = 12
    while cursor < end:
        if end - cursor < 8:
            raise ValueError("truncated chunk header")
        tag, size = struct.unpack_from(">4sI", data, cursor)
        start = cursor + 8
        cursor = start + size + (size & 1)
        if cursor > end:
            raise ValueError(f"truncated chunk {tag!r}")
        if tag in (b"BMHD", b"CMAP", b"BODY", b"CAMG") and tag in chunks:
            raise ValueError(f"duplicate chunk {tag!r}")
        chunks[tag] = data[start:start + size]
        directory.append((tag.decode("ascii", errors="replace"), size))

    header = chunks.get(b"BMHD", b"")
    color_map = chunks.get(b"CMAP", b"")
    body = chunks.get(b"BODY", b"")
    mode = chunks.get(b"CAMG")
    if len(header) != 20 or len(color_map) < 6 or len(color_map) % 3:
        raise ValueError("invalid BMHD or CMAP")
    if mode is not None and len(mode) != 4:
        raise ValueError("invalid CAMG")

    width, height, x, y, planes, masking, compression, _, _, xa, ya, pw, ph = (
        struct.unpack(">HHhhBBBBHBBhh", header)
    )
    if not width or not height or planes != 1 or masking != 0:
        raise ValueError("expected a nonempty ILBM with one unmasked plane")
    row_bytes = 2 * ((width + 15) // 16)
    if compression == 1:
        body = decode_byterun1(body, row_bytes, height)
    elif compression != 0:
        raise ValueError(f"unsupported ILBM compression {compression}")
    if len(body) != row_bytes * height:
        raise ValueError("BODY size does not match the bitmap dimensions")

    palette = tuple(tuple(color_map[i:i + 3]) for i in range(0, len(color_map), 3))
    return Bitmap(
        width, height, palette, body,
        aspect=(xa, ya), origin=(x, y), page=(pw, ph),
        view_mode=int.from_bytes(mode, "big") if mode is not None else None,
        chunks=tuple(directory), compression=compression,
    )


def read_room(data: bytes) -> Bitmap:
    """Read a 640 × 400 raw room screen, Cover, or Main7 resource."""
    if len(data) != 32_064:
        raise ValueError("expected 32,064 bytes for a raw FLO screen")
    body = data[:32_000]
    entries = struct.unpack(">32H", data[32_000:])
    palette = tuple(
        (((entry >> 8) & 15) * 17, ((entry >> 4) & 15) * 17, (entry & 15) * 17)
        for entry in entries
    )
    return Bitmap(640, 400, palette, body)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("drawing", type=Path)
    parser.add_argument("--room", action="store_true", help="input is a raw FLO screen")
    parser.add_argument("--ppm", type=Path, help="write the decoded bitmap as a PPM image")
    args = parser.parse_args()
    try:
        decode = read_room if args.room else read_fcspic
        bitmap = decode(args.drawing.read_bytes())
        if args.ppm is not None:
            bitmap.write_ppm(args.ppm)
    except (OSError, ValueError) as error:
        parser.exit(1, f"{error}\n")
    print(json.dumps({
        "width": bitmap.width,
        "height": bitmap.height,
        "row_bytes": bitmap.row_bytes,
        "palette": bitmap.palette,
        "aspect": bitmap.aspect,
        "origin": bitmap.origin,
        "page": bitmap.page,
        "view_mode": bitmap.view_mode,
        "compression": bitmap.compression,
        "chunks": bitmap.chunks,
    }, indent=2))


if __name__ == "__main__":
    main()
