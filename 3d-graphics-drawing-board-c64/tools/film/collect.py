#!/usr/bin/env python3
"""Collect the new disk files and render the Koala, MPS-801 and 1520 outputs."""
from pathlib import Path
import re
import shutil
import sys

from PIL import Image, ImageDraw

work, destination = map(Path, sys.argv[1:3])
destination.mkdir(parents=True, exist_ok=True)
files = {
    b"\xd1WELL LEVEL": "well-level.seq",
    b"\xd1YARD WELL": "yard-well.seq",
    b"\xd7WELL ROOF": "well-roof.seq",
    b"<WELL VIEW": "well-view.seq",
    b"\x81PIC B WELL": "well-koala.prg",
}
sectors = (21,) * 17 + (19,) * 7 + (18,) * 6 + (17,) * 5


def offset(track, sector):
    if not 1 <= track <= len(sectors) or not 0 <= sector < sectors[track - 1]:
        raise ValueError(f"Invalid 1541 sector {track},{sector}")
    return (sum(sectors[:track - 1]) + sector) * 256


def chain(disk, start):
    used = set()
    pointer = tuple(start)
    while pointer[0]:
        if pointer in used:
            raise ValueError(f"Circular sector chain at {pointer}")
        used.add(pointer)
        start = offset(*pointer)
        block = disk[start:start + 256]
        yield pointer, block
        pointer = tuple(block[:2])


def directory(disk):
    for _, block in chain(disk, (18, 1)):
        for slot in range(8):
            entry = block[32 * slot + 2:32 * (slot + 1)]
            if entry[0] & 0x80:
                yield bytes(entry[3:19]).rstrip(b"\xa0 "), entry


def unpack(disk, entry):
    return b"".join(
        block[2:] if block[0] else block[2:block[1] + 1]
        for _, block in chain(disk, entry[1:3])
    )


def work_disk(original, entries):
    """Copy just the selected files to a fresh 35-track image, preserving PETSCII."""
    clean = bytearray(256 * sum(sectors))
    bam = offset(18, 0)
    clean[bam:bam + 4] = bytes((18, 1, 0x41, 0))
    clean[bam + 144:bam + 171] = b"YARD WELL".ljust(16, b"\xa0") + b"\xa0\xa0YW\xa02A\xa0\xa0\xa0\xa0"
    catalog = offset(18, 1)
    clean[catalog:catalog + 2] = b"\0\xff"
    used = {(18, 0), (18, 1)}
    for slot, entry in enumerate(entries):
        slot_start = catalog + 32 * slot + 2
        clean[slot_start:slot_start + 30] = entry
        for pointer, block in chain(original, entry[1:3]):
            if pointer in used:
                raise ValueError(f"Shared sector in drawing files at {pointer}")
            used.add(pointer)
            start = offset(*pointer)
            clean[start:start + 256] = block
    for track, count in enumerate(sectors, 1):
        free = sum(1 << sector for sector in range(count) if (track, sector) not in used)
        start = bam + 4 * track
        clean[start:start + 4] = bytes((free.bit_count(),)) + free.to_bytes(3, "little")
    assert len(clean) == 174848
    return clean


disk = (work / "session.d64").read_bytes()
entries = dict(directory(disk))
if missing := files.keys() - entries.keys():
    raise SystemExit(f"Drawing disk is missing {sorted(missing)}. Directory: {list(entries)}")
for name, filename in files.items():
    (destination / filename).write_bytes(unpack(disk, entries[name]))

clean = work_disk(disk, [entries[name] for name in files])
for name, entry in directory(clean):
    assert unpack(clean, entry) == (destination / files[name]).read_bytes()
(destination / "yard-well.d64").write_bytes(clean)

for name in ("well-level", "yard-well", "well-roof", "well-view"):
    with Image.open(work / "shots" / f"{name}-cold.png") as native:
        native.resize((1080, 816), Image.Resampling.NEAREST).save(destination / f"{name}.png")


def koala_picture(path):
    data = path.read_bytes()
    assert len(data) == 10003 and data[:2] == b"\0\x60"
    pixels = bytearray(320 * 200)
    for tile, (screen, color) in enumerate(zip(data[8002:9002], data[9002:10002])):
        colors = (data[-1] & 15, screen >> 4, screen & 15, color & 15)
        y, x = divmod(tile, 40)
        for row, bits in enumerate(data[2 + 8 * tile:10 + 8 * tile]):
            start = (y * 8 + row) * 320 + x * 8
            for pixel in range(4):
                pixels[start + 2 * pixel:start + 2 * pixel + 2] = bytes(
                    (colors[(bits >> (6 - 2 * pixel)) & 3],)
                ) * 2
    picture = Image.frombytes("P", (320, 200), bytes(pixels))
    with Image.open(work / "shots/yard-well-cold.png") as native:
        picture.putpalette(native.getpalette())
    return picture


def printer_picture(path):
    raw = path.read_bytes()
    rows = [bytes(value for value in line if value & 128) for line in raw.split(b"\r")]
    rows = [row for row in rows if row]
    if not rows or {len(row) for row in rows} != {288}:
        raise ValueError("Expected 288 dots per line from the MPS-801")
    picture = Image.new("L", (288, len(rows) * 7), 255)
    for band, values in enumerate(rows):
        for x, column in enumerate(values):
            for bit in range(7):
                if column & (1 << bit):
                    picture.putpixel((x, band * 7 + bit), 0)
    return picture


def mps802_picture(path):
    raw = path.read_bytes()
    if not raw.startswith(b"\x14"):
        raise ValueError("Missing MPS-802 initialization byte")
    picture = Image.new("L", (288, 192), 255)
    position = 1
    for tile_y in range(24):
        for tile_x in range(36):
            glyph = position + tile_x
            if raw[position:glyph] != b" " * tile_x or raw[glyph + 8:glyph + 10] != b"\xfe\x8d":
                raise ValueError(f"Bad MPS-802 tile at {tile_x},{tile_y}")
            for x, column in enumerate(raw[glyph:glyph + 8]):
                for y in range(8):
                    if column & (0x80 >> y):
                        picture.putpixel((tile_x * 8 + x, tile_y * 8 + y), 0)
            position = glyph + 10
        if raw[position:position + 37] != b" " * 36 + b"\r":
            raise ValueError(f"Bad MPS-802 line ending at row {tile_y}")
        position += 37
    if position != len(raw):
        raise ValueError("Unexpected data after MPS-802 picture")
    return picture


def plotter_picture(path):
    commands = re.findall(rb"([RJ])(-?\d+)\s+(-?\d+)", path.read_bytes())
    points = [(kind, int(x), int(y)) for kind, x, y in commands]
    left, right = min(p[1] for p in points), max(p[1] for p in points)
    bottom, top = min(p[2] for p in points), max(p[2] for p in points)
    picture = Image.new("L", ((right - left) * 4 + 33, (top - bottom) * 4 + 33), 255)
    draw = ImageDraw.Draw(picture)
    previous = None
    for kind, x, y in points:
        point = 16 + (x - left) * 4, 16 + (top - y) * 4
        if kind == b"J":
            assert previous is not None
            draw.line((previous, point), fill=0, width=2)
        previous = point
    return picture


koala_picture(destination / "well-koala.prg").resize(
    (960, 600), Image.Resampling.NEAREST
).save(destination / "well-koala.png")
for name, render in (
    ("well-mps801", printer_picture), ("well-mps802", mps802_picture), ("well-1520", plotter_picture)
):
    raw_path = destination / f"{name}.bin"
    shutil.copyfile(work / raw_path.name, raw_path)
    render(raw_path).save(destination / f"{name}.png")
