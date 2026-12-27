#!/usr/bin/env python3
"""Put the closed cut outlines of the Sheet Lightning pattern on a full-size A4 PDF."""

import argparse
import math
from pathlib import Path
import re

import cairo


POINTS_PER_MM = 72 / 25.4
PLOTTER_UNITS_PER_MM = 40


def plotter_strokes(path):
    strokes = []
    pen_down = False
    position = (0, 0)
    for command in path.read_text(encoding="ascii").strip().split(";"):
        operation = command[:2]
        if operation in {"PU", "PD"}:
            pen_down = operation == "PD"
        if operation not in {"PA", "PU", "PD"}:
            continue
        coordinates = [int(value) / PLOTTER_UNITS_PER_MM
                       for value in re.findall(r"-?\d+", command[2:])]
        for point in zip(coordinates[::2], coordinates[1::2]):
            if pen_down and point != position:
                if strokes and strokes[-1][-1] == position:
                    strokes[-1].append(point)
                else:
                    strokes.append([position, point])
            position = point
    return strokes


def place_outline(context, outline, left, top):
    leftmost = min(x for x, _ in outline)
    highest = max(y for _, y in outline)
    width = max(x for x, _ in outline) - leftmost
    height = highest - min(y for _, y in outline)
    if left + width > 200 or top + height > 267:
        raise ValueError(f"Outline exceeds the printable area ({width:g} × {height:g} mm)")
    context.new_path()
    for x, y in outline[:-1]:
        context.line_to(left + x - leftmost, top + highest - y)
    context.close_path()
    context.stroke()


def text(context, x, y, value, size=3, bold=False):
    weight = cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL
    context.select_font_face("DejaVu Sans", cairo.FONT_SLANT_NORMAL, weight)
    context.set_font_size(size)
    context.move_to(x, y)
    context.show_text(value)


def make_pdf(hpgl, output):
    outlines = [s for s in plotter_strokes(hpgl) if len(s) > 3 and s[0] == s[-1]]
    if len(outlines) != 3:
        raise ValueError("Expected three closed outlines (body, hole, spout)")
    body, hole, spout = outlines
    body_left = min(x for x, _ in body)
    body_top = max(y for _, y in body)
    hole_left = min(x for x, _ in hole) - body_left
    hole_top = body_top - max(y for _, y in hole)

    with cairo.PDFSurface(str(output), 210 * POINTS_PER_MM, 297 * POINTS_PER_MM) as pdf:
        pdf.set_metadata(cairo.PDF_METADATA_TITLE, "Seedling can paper pattern")
        cr = cairo.Context(pdf)
        cr.scale(POINTS_PER_MM, POINTS_PER_MM)
        cr.set_line_width(0.24)
        cr.set_source_rgb(0, 0, 0)
        text(cr, 10, 14, "Seedling can", 5, bold=True)
        text(cr, 10, 21, "Paper trial  |  Print at actual size and check the 100 mm rule.")
        text(cr, 10, 30, "Body  ·  upper rim", 3, bold=True)
        place_outline(cr, body, 10.75, 33)
        place_outline(cr, hole, 10.75 + hole_left, 33 + hole_top)
        text(cr, 10.75, 139, "Base edge", 2.7)
        text(cr, 78, 139, "Tape the short edges together after cutting the hole.", 2.7)
        text(cr, 10.75, 151, "Spout", 3, bold=True)
        place_outline(cr, spout, 10.75, 155)
        text(cr, 124, 151, "Optional base  ·  Ø60", 3, bold=True)
        cr.new_path()
        cr.arc(154, 187, 30, 0, math.tau)
        cr.stroke()
        text(cr, 124, 225, "Tape the seams edge to edge.")
        text(cr, 124, 231, "The wide end meets the hole.")
        text(cr, 124, 237, "Tape the base on from below.")
        text(cr, 124, 243, "Keep the paper trial dry.")
        text(cr, 10.75, 272, "Body and spout from Sheet Lightning 3.60. Base circle added for the paper trial.", 2.8)
        cr.move_to(10.75, 282)
        cr.line_to(110.75, 282)
        for index in range(11):
            x = 10.75 + index * 10
            cr.move_to(x, 282)
            cr.line_to(x, 278 if index % 5 == 0 else 280)
        cr.stroke()
        text(cr, 10.75, 287, "0", 2.7)
        text(cr, 102, 287, "100 mm", 2.7)
        cr.show_page()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("hpgl", type=Path)
    parser.add_argument("pdf", type=Path)
    arguments = parser.parse_args()
    make_pdf(arguments.hpgl, arguments.pdf)
