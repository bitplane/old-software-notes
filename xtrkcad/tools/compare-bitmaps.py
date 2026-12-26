#!/usr/bin/env python3
"""Compare the reader's geometry to one of the native fixture bitmaps."""
import argparse
from pathlib import Path

from PIL import Image, ImageDraw, ImageOps
from xtrkcad import draw_paths, read_layout


def ink(image):
    width, height = image.size
    pixels = image.load()
    return {(x, y) for y in range(height) for x in range(width) if min(pixels[x, y]) < 220}


def compare(layout_path, bitmap_path, radius, figure):
    layout = read_layout(layout_path)
    with Image.open(bitmap_path) as source:
        native = source.convert("RGB")
    width, height = native.size
    dpi = width / layout["room"]["width"]
    predicted = Image.new("RGB", native.size, "white")
    draw = ImageDraw.Draw(predicted)
    for obj in layout["objects"]:
        if not layout["visibility_mask"] & (1 << obj["layer"]):
            continue
        for points, color, _ in draw_paths(obj):
            pixels = [(round(x * dpi), height - 1 - round(y * dpi)) for x, y in points]
            draw.line(pixels, fill=f"#{color:06x}", width=1)

    image_ink, predicted_ink = ink(native), ink(predicted)
    offsets = [(x, y) for x in range(-radius, radius + 1) for y in range(-radius, radius + 1)
               if x * x + y * y <= radius * radius]
    nearby = sum(any((x + dx, y + dy) in image_ink for dx, dy in offsets) for x, y in predicted_ink)
    print(f"{layout_path.name}: {nearby}/{len(predicted_ink)} geometry pixels within {radius} px")

    bounds = ImageOps.invert(predicted).getbbox()
    if figure is None or bounds is None:
        return
    left, top, right, bottom = bounds
    bounds = (max(0, left - 10), max(0, top - 10), min(width, right + 10), min(height, bottom + 10))
    first = native.crop(bounds)
    second = predicted.crop(bounds)
    zoom = max(1, min(6, 450 // first.width))
    size = first.width * zoom, first.height * zoom
    combined = Image.new("RGB", (size[0] * 2 + 23, size[1] + 20), "#eeeeee")
    combined.paste(first.resize(size, Image.Resampling.NEAREST), (6, 16))
    combined.paste(second.resize(size, Image.Resampling.NEAREST), (size[0] + 17, 16))
    caption = ImageDraw.Draw(combined)
    caption.text((6, 1), "XTrkCad bitmap", fill="black")
    caption.text((size[0] + 17, 1), "Reader geometry", fill="black")
    combined.save(figure)


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("layout", type=Path)
    cli.add_argument("bitmap", type=Path)
    cli.add_argument("--radius", type=int, default=2)
    cli.add_argument("--figure", type=Path)
    args = cli.parse_args()
    compare(args.layout, args.bitmap, args.radius, args.figure)


if __name__ == "__main__":
    main()
