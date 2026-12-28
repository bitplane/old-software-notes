#!/usr/bin/env python3
"""Verify the saved calls and make pictures of the captured printer output."""
import argparse
import csv
from io import StringIO
from pathlib import Path
import shutil

from PIL import Image, ImageDraw, ImageFont

CALLS = [
    (0., 0.), (90., 240.), (0., 120.), (323.1303, 100.), (270., 180.),
]
REMARKS = ["Gate post", "South fence", "East fence", "Stone wall",
           "North fence", "Back to gate"]

def check_plot(path, distance, expected_north):
    text = path.read_bytes().decode("cp437")
    lines = text.splitlines()
    assert len(lines) == 28, path
    assert lines[0].startswith('"Data for DEEDPLT0. ver DPN021+0"'), path
    assert lines[1].endswith(" for Sue Dough Nim."), path
    assert lines[5].endswith("Mill yard fence"), path
    assert "N 36/52/11 W" in lines[17], path
    assert lines[7::4] == REMARKS, path
    for index, (row, expected) in enumerate(zip(lines[4::4], CALLS + [(180., distance)])):
        to, origin, direction, length = next(csv.reader(StringIO(row)))
        assert to == f"{index:02d}" and origin == f"{max(0, index - 1):02d}", path
        assert (float(direction), float(length)) == expected, path
    _, _, north, east = map(float, lines[26].split(","))
    assert abs(north - expected_north) < .001 and abs(east) < .001, path

def text_report(path):
    font = ImageFont.truetype("DejaVuSansMono.ttf", size=20)
    text = path.read_bytes().decode("cp437").rstrip("\r\n\x0c")
    lines = text.splitlines()
    width = round(max(font.getlength(line) for line in lines)) + 48
    image = Image.new("RGB", (width, len(lines) * 27 + 48), "white")
    draw = ImageDraw.Draw(image)
    for row, line in enumerate(lines):
        draw.text((24, 24 + row * 27), line, fill="black", font=font)
    image.save(path.with_suffix(".png"))

def raster_report(path):
    data = path.read_bytes()
    assert data.startswith(b"\x1b@\x1bA\x08\r\n")
    assert data.endswith(b"\r\x1b@\x0c")
    offset = 7
    strips = []
    while data[offset:offset + 2] == b"\x1bK":
        width = int.from_bytes(data[offset + 2:offset + 4], "little")
        assert width == 480, width
        start = offset + 4
        strips.append(data[start:start + width])
        offset = start + width
        if data[offset:offset + 2] == b"\r\n":
            offset += 2
    assert len(strips) == 80 and data[offset:] == b"\r\x1b@\x0c"
    raster = Image.new("1", (480, len(strips) * 8), 1)
    for strip, columns in enumerate(strips):
        for x, bits in enumerate(columns):
            for bit in range(8):
                if bits & (0x80 >> bit):
                    raster.putpixel((x, strip * 8 + bit), 0)
    raster.save(path.with_suffix(".png"))

def make_testdata(take, dest):
    dest.mkdir(parents=True, exist_ok=True)
    for name, distance, north, screenshot in [
        ("MILLGAP", 180., 20., "gap-reopened.png"),
        ("MILLYARD", 200., 0., "yard-reopened.png"),
    ]:
        source = take / "dos" / f"{name}.PLT"
        check_plot(source, distance, north)
        shutil.copyfile(source, dest / source.name)
        shutil.copyfile(take / "shots" / screenshot, dest / f"{name}.png")
    for name, render in [
        ("MILLYARD-CALLS.PRN", text_report),
        ("MILLYARD-COORDS.PRN", text_report),
        ("MILLYARD-MAP.PRN", raster_report),
    ]:
        result = dest / name
        shutil.copyfile(take / name, result)
        render(result)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("take", type=Path)
    parser.add_argument("testdata", type=Path)
    args = parser.parse_args()
    make_testdata(args.take, args.testdata)
