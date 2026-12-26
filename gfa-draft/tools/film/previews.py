#!/usr/bin/env python3
"""Render the filmed sheet's output streams to inspection PNGs."""

import argparse
from pathlib import Path
import re
import struct

from PIL import Image, ImageDraw


def framed(image, output, factor=1, rotation=0):
    ink = image.point(lambda value: 255 - value).getbbox()
    image = image.crop(ink)
    if factor != 1:
        image = image.resize((round(image.width * factor), image.height), Image.Resampling.NEAREST)
    if rotation:
        image = image.rotate(rotation, expand=True)
    result = Image.new("L", (image.width + 32, image.height + 32), 255)
    result.paste(image, (16, 16))
    result.save(output)


def draw_paths(paths, output, invert_y):
    coordinates = [point for path in paths for point in path]
    left = min(x for x, _ in coordinates)
    right = max(x for x, _ in coordinates)
    bottom = min(y for _, y in coordinates)
    top = max(y for _, y in coordinates)
    scale = min(1100 / (right - left), 800 / (top - bottom))
    image = Image.new("L", (round((right - left) * scale) + 5, round((top - bottom) * scale) + 5), 255)
    draw = ImageDraw.Draw(image)
    for path in paths:
        draw.line([((x - left) * scale + 2, (top - y if invert_y else y - bottom) * scale + 2)
                   for x, y in path], fill=0, width=2)
    framed(image, output)


def plotter(source, output):
    data = source.read_bytes()
    pen = None
    lines = []
    for mode, words in re.findall(rb"(PU|PD)([-+\d, ]+);", data):
        numbers = list(map(int, re.findall(rb"[-+]?\d+", words)))
        points = list(zip(numbers[::2], numbers[1::2]))
        if mode == b"PD" and pen is not None:
            lines.append([pen, *points])
        if points:
            pen = points[-1]
    if len(lines) < 185 or not data.rstrip().endswith(b"PU;SP;"):
        raise ValueError("Incomplete HP 7475 plot")
    draw_paths(lines, output, invert_y=True)


def epson(source, output):
    data = source.read_bytes()
    blocks = []
    y = 0
    step = 0
    offset = 0
    while offset < len(data):
        if data[offset:offset + 2] == b"\x1bA":
            step = data[offset + 2]
            offset += 3
        elif data[offset:offset + 2] == b"\x1bK":
            size = int.from_bytes(data[offset + 2:offset + 4], "little")
            blocks.append((y, data[offset + 4:offset + size + 4]))
            offset += size + 4
        elif data[offset] == 10:
            y += step
            offset += 1
        elif data[offset] in (12, 13):
            offset += 1
        else:
            raise ValueError(f"Unknown Epson control at byte {offset}")
    if len(blocks) < 20 or not data.endswith(b"\x1bA\x0c\x1bA\x0c"):
        raise ValueError("Incomplete Epson stream")
    image = Image.new("L", (max(len(dots) for _, dots in blocks), y + 8), 255)
    for row, dots in blocks:
        for col, dot in enumerate(dots):
            for bit in range(8):
                if dot & (0x80 >> bit):
                    image.putpixel((col, row + bit), 0)
    framed(image, output, factor=72 / 60, rotation=90)


def gem(source, output):
    data = source.read_bytes()
    version, header_words = struct.unpack_from("<HH", data)
    if version != 0xFFFF or header_words != 24:
        raise ValueError("Unexpected metafile header")
    offset = 2 * header_words
    lines = []
    while data[offset:offset + 2] != b"\xff\xff":
        operation, points, integers, _ = struct.unpack_from("<HHHH", data, offset)
        offset += 8
        if operation == 6 and points >= 2:
            xy = list(struct.unpack_from(f"<{2 * points}h", data, offset))
            lines.append(list(zip(xy[::2], xy[1::2])))
        offset += 4 * points + 2 * integers
    if offset + 2 != len(data) or len(lines) < 185:
        raise ValueError("Incomplete GEM metafile")
    draw_paths(lines, output, invert_y=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("drawings", type=Path)
    args = parser.parse_args()
    for extension, renderer in (("PLT", plotter), ("PRN", epson), ("GEM", gem)):
        renderer(args.drawings / f"FRONT.{extension}", args.drawings / f"FRONT-{extension}.png")


if __name__ == "__main__":
    main()
