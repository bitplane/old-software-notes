#!/usr/bin/env python3
"""Render the film's HP 7475 spool with substitute plotter lettering."""
import argparse
import math
from pathlib import Path
import re

from PIL import Image, ImageDraw, ImageFont


def preview(data):
    commands = re.sub(r"\x1b\.[^:]+:", "", data.decode("ascii")).replace("\r", "").replace("\n", "")
    tokens = re.findall(r"LB[^\x03]*\x03|[^;]+(?=;|$)", commands)
    x0, y0, x1, y1 = map(int, next(t for t in tokens if t.startswith("IP"))[2:].split(","))
    scale = min(1250 / (x1 - x0), 940 / (y1 - y0))
    page = Image.new("RGB", (round((x1 - x0) * scale) + 31, round((y1 - y0) * scale) + 31), "white")
    draw = ImageDraw.Draw(page)
    pen = False
    x = y = 0
    w_cm = h_cm = .5
    angle = 0

    def screen(px, py):
        return round((px - x0) * scale) + 15, round((y1 - py) * scale) + 15

    for token in tokens:
        cmd, args = token[:2], token[2:]
        if cmd == "LB":
            label = args[:-1]
            glyph_width = max(1, round(w_cm * 400 * scale))
            glyph_height = max(1, round(h_cm * 400 * scale))
            advance = max(1, round(glyph_width * 1.5))
            stamp = Image.new("L", (advance * len(label), glyph_height), 0)
            font = ImageFont.truetype("DejaVuSansMono.ttf", 48)
            for i, letter in enumerate(label):
                if letter == " ":
                    continue
                box = font.getbbox(letter)
                glyph = Image.new("L", (box[2] - box[0], box[3] - box[1]), 0)
                ImageDraw.Draw(glyph).text((-box[0], -box[1]), letter, fill=255, font=font)
                stamp.paste(glyph.resize((glyph_width, glyph_height), Image.Resampling.LANCZOS),
                            (i * advance, 0))
            px, py = screen(x, y)
            if abs(angle - 90) < .01:
                stamp = stamp.transpose(Image.Transpose.ROTATE_90)
                page.paste("black", (px - stamp.width, py - stamp.height), stamp)
            else:
                page.paste("black", (px, py - stamp.height), stamp)
        elif cmd == "SI":
            w_cm, h_cm = map(float, args.split(","))
        elif cmd == "DI":
            dx, dy = map(float, args.split(","))
            angle = math.degrees(math.atan2(dy, dx))
        elif cmd == "PA":
            nx, ny = map(int, args.split(","))
            if pen:
                draw.line([screen(x, y), screen(nx, ny)], fill="black", width=2)
            x, y = nx, ny
        elif cmd == "CI":
            radius = int(args.split(",")[0])
            draw.ellipse([screen(x - radius, y + radius), screen(x + radius, y - radius)],
                         outline="black", width=2)
        elif cmd in ("PU", "PD"):
            pen = cmd == "PD"
        elif cmd not in ("DF", "IP", "VS", "IW", "LT", "SP"):
            raise ValueError(f"Unexpected plot command {token!r}")
    return page


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("spool", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    preview(args.spool.read_bytes()).save(args.output)


if __name__ == "__main__":
    main()
