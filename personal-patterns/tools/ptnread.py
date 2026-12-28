#!/usr/bin/env python3
"""Read Personal Patterns 4 Deluxe drawings (.ptn) and draw them as SVG.

usage: python3 -I ptnread.py FILE.ptn... [--svg DIR] [--png DIR] [--points]

--png needs Pillow; everything else is standard library.

See ../format.md.  Coordinates are inches.  In files whose second line is
"Front" y points up; in files whose second line is "Back" y points down.
"""
import os
import sys

MAGIC = 'Personal Patterns 5 Points'
BREAK = (-999.0, -999.0)


def read_ptn(data):
    """Return (orientation, polylines, empty_groups).

    orientation is line 2 ('Front' or 'Back'); polylines is a list of lists of
    (x, y) exactly as stored; empty_groups counts separators with no points
    after them (left behind by deleting and by Undo).
    """
    lines = data.decode('cp1252').split('\r\n')
    if lines and lines[-1] == '':
        lines.pop()
    if len(lines) < 2 or lines[0] != MAGIC:
        raise ValueError('not a Personal Patterns points file')
    side = lines[1]
    if side not in ('Front', 'Back'):
        raise ValueError('unknown second line %r' % side)
    values = [float(v) for v in lines[2:]]
    if len(values) % 2:
        raise ValueError('odd number of coordinates')
    groups = []
    for point in zip(values[0::2], values[1::2]):
        if point == BREAK:
            groups.append([])
        elif groups:
            groups[-1].append(point)
        else:
            raise ValueError('point before the first separator')
    polylines = [g for g in groups if g]
    return side, polylines, len(groups) - len(polylines)


def layout(side, polylines, px_per_inch=20, margin=1.0):
    """Page coordinates as the program shows the drawing (y down the page)."""
    sign = -1.0 if side == 'Front' else 1.0
    pts = [[(x, sign * y) for x, y in line] for line in polylines]
    flat = [p for line in pts for p in line] or [(0.0, 0.0)]
    x0 = min(p[0] for p in flat) - margin
    y0 = min(p[1] for p in flat) - margin
    size = (round((max(p[0] for p in flat) + margin - x0) * px_per_inch),
            round((max(p[1] for p in flat) + margin - y0) * px_per_inch))
    return size, [[((x - x0) * px_per_inch, (y - y0) * px_per_inch)
                   for x, y in line] for line in pts]


def to_svg(side, polylines):
    """SVG text. The small squares are nodes."""
    (w, h), pts = layout(side, polylines)
    out = ['<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d">' % (w, h),
           '<rect width="%d" height="%d" fill="white"/>' % (w, h)]
    for line in pts:
        if len(line) > 1:
            out.append('<polyline fill="none" stroke="black" points="%s"/>'
                       % ' '.join('%.2f,%.2f' % p for p in line))
        for x, y in line:
            out.append('<rect x="%.2f" y="%.2f" width="3" height="3" '
                       'fill="none" stroke="black"/>' % (x - 1.5, y - 1.5))
    out.append('</svg>')
    return '\n'.join(out) + '\n'


def to_png(side, polylines, path):
    from PIL import Image, ImageDraw
    size, pts = layout(side, polylines)
    image = Image.new('L', size, 255)
    draw = ImageDraw.Draw(image)
    for line in pts:
        if len(line) > 1:
            draw.line(line, fill=0, width=1)
        for x, y in line:
            draw.rectangle((x - 2, y - 2, x + 2, y + 2), outline=0)
    image.save(path)


def main(args):
    svg_dir = png_dir = None
    points = False
    files = []
    it = iter(args)
    for a in it:
        if a == '--svg':
            svg_dir = next(it)
        elif a == '--png':
            png_dir = next(it)
        elif a == '--points':
            points = True
        else:
            files.append(a)
    if not files:
        sys.exit(__doc__)
    for path in files:
        with open(path, 'rb') as f:
            side, polylines, empty = read_ptn(f.read())
        flat = [p for line in polylines for p in line]
        name = os.path.basename(path)
        print('%s: %s, %d polylines, %d points, %d empty groups' %
              (name, side, len(polylines), len(flat), empty))
        if flat:
            print('  x %g to %g, y %g to %g' %
                  (min(p[0] for p in flat), max(p[0] for p in flat),
                   min(p[1] for p in flat), max(p[1] for p in flat)))
        if points:
            for line in polylines:
                print('  ' + ' '.join('(%g,%g)' % p for p in line))
        if svg_dir:
            out = os.path.join(svg_dir, os.path.splitext(name)[0] + '.svg')
            with open(out, 'w') as f:
                f.write(to_svg(side, polylines))
        if png_dir:
            to_png(side, polylines,
                   os.path.join(png_dir, os.path.splitext(name)[0] + '.png'))


if __name__ == '__main__':
    main(sys.argv[1:])
