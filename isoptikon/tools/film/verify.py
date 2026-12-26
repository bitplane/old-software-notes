#!/usr/bin/env python3
"""Check the saved guard geometry and report the picture export headers."""
from collections import Counter
from math import dist, isclose, pi, atan2
import argparse
import os
from pathlib import Path
import re
import runpy
import socket
import struct

ROOT = Path(__file__).resolve().parent.parent
REPO = Path(os.environ.get("ISO_REPO", ROOT.parent / "oldcad-data"))
READER = REPO / "programs/isoptikon/notes/tools/isoptikon.py"

def same(point, target):
    assert dist(point, target) < 1e-8, (point, target)

def eq(value, target):
    assert isclose(value, target, abs_tol=1e-8), (value, target)

def drawing(path):
    read = runpy.run_path(str(READER))["read"]
    shapes = read(path.read_bytes())
    grouped = {}
    for shape in shapes:
        grouped.setdefault(shape["class"], []).append(shape)
        assert shape["active"] == 0, shape
    counts = Counter(shape["class"] for shape in shapes)
    expected = Counter(CAxes=1, CRectObj=1, CCircleObj=7, CSegmentObj=6,
                       CArcObj=5, CTextObj=2)
    assert counts == expected, counts
    sheet = grouped["CAxes"][0]
    assert sheet["unit"] == (40, 40) and sheet["size"] == (710, 440), sheet
    assert sheet["origin"] == (370, 221) and sheet["show"] == 0, sheet
    corners = grouped["CRectObj"][0]["points"]
    assert set(corners) == {(-6.5, -4.5), (-6.5, 4.5), (6.5, -4.5), (6.5, 4.5)}
    for circle, center, radius in zip(
        grouped["CCircleObj"],
        [(-5.5, 3.5), (5.5, 3.5), (5.5, -3.5), (-5.5, -3.5),
         (-3, .4), (1, -2.6), (1, 3.4)],
        [.3, .3, .3, .3, .3, .4, .4],
        strict=True,
    ):
        same(circle["points"][0], center)
        eq(circle["radius"], radius)
    pivot, low, mid, high = (-3., .4), (1., -2.6), (2., .4), (1., 3.4)
    for segment, endpoints in zip(
        grouped["CSegmentObj"],
        [(pivot, low), (pivot, mid), (pivot, high),
         ((1.5, .4), (2.5, .4)), ((1.4, .3), (1.6, .5)), ((2.4, .3), (2.6, .5))],
        strict=True,
    ):
        for point, target in zip(segment["points"], endpoints, strict=True):
            same(point, target)
    for arc, (center, start, end, inside, radius, sweep) in zip(
        grouped["CArcObj"],
        [(pivot, low, high, mid, 5., 2*atan2(3, 4)),
         (pivot, (.6, -2.3), (.6, 3.1), (1.5, .4), 4.5, 2*atan2(3, 4)),
         (pivot, (1.4, -2.9), (1.4, 3.7), (2.5, .4), 5.5, 2*atan2(3, 4)),
         (high, (1.4, 3.7), (.6, 3.1), (.7, 3.8), .5, pi),
         (low, (.6, -2.3), (1.4, -2.9), (.7, -3.), .5, pi)],
        strict=True,
    ):
        for point, target in zip(arc["points"], (center, start, end, inside), strict=True):
            same(point, target)
        eq(arc["radius"], radius)
        eq(abs(arc["sweep"]), sweep)
    labels = [(text["text"], text["size"]) for text in grouped["CTextObj"]]
    assert labels == [("10 mm", 26), ("TREADLE GUARD", 16)], labels
    print(path.name, counts, labels)

def private_text(path):
    data = path.read_bytes()
    forbidden = [
        "/home/", "/data/", "\\home\\", "\\users\\", "film-out", socket.gethostname(),
        os.environ.get("USER", ""),
    ]
    for item in filter(None, forbidden):
        for encoding in ("ascii", "utf-16le"):
            assert item.lower().encode(encoding) not in data.lower(), path.name
    printable = re.findall(rb"[ -~]{4,}", data)
    return printable

def emf(path):
    data = path.read_bytes()
    assert data[40:44] == b" EMF"
    length, records = struct.unpack_from("<II", data, 48)
    assert length == len(data)
    desc_count, desc_offset = struct.unpack_from("<II", data, 60)
    description = data[desc_offset:desc_offset + 2 * desc_count].decode("utf-16le", "replace")
    assert description.rstrip("\x00") == "Isoptikon EMF 1.2.3", repr(description)
    pos = 0
    count = 0
    types = Counter()
    while pos < length:
        tag, size = struct.unpack_from("<II", data, pos)
        assert size >= 8 and size % 4 == 0
        pos += size
        count += 1
        types[tag] += 1
    assert pos == length and count == records and tag == 14
    print(path.name, length, records, "description", repr(description), "records", sorted(types))

def bmp(path):
    data = path.read_bytes()
    assert data[:2] == b"BM"
    length, = struct.unpack_from("<I", data, 2)
    assert length == len(data)
    offset, hdr, wide, tall, planes, bpp, compression = struct.unpack_from("<IIiiHHI", data, 10)
    assert offset >= 54 and hdr == 40 and wide > 0 and tall != 0 and planes == 1 and bpp in {8, 24, 32}
    assert len(data) - offset >= ((wide*bpp + 31) // 32) * 4 * abs(tall)
    print(path.name, length, f"{wide} by {tall}", f"{bpp} bpp", "compression", compression)

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("file", type=Path, nargs="+")
    parser.add_argument("--list-strings", action="store_true")
    args = parser.parse_args()
    for path in args.file:
        strings = private_text(path)
        {".iso": drawing, ".emf": emf, ".bmp": bmp}[path.suffix.lower()](path)
        if args.list_strings:
            print(path.name, strings)
