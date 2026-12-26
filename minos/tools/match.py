#!/usr/bin/env python3
"""Compare the reader's pictures with the program's screens.

    match.py READER_DIR SCREEN_DIR NAME...

SCREEN_DIR has r-NAME.png, the whole window. For each drawing: how much of the ink of one picture is
within 2 pixels of ink in the other, both ways, in per cent. The small axes in the corners are left out.
"""
import sys
from PIL import Image, ImageChops, ImageFilter

BOX = (111, 23, 1148, 814)                      # the drawing area in the window


def ink(im, size=None):
    im = im.convert('RGB')
    if size and im.size != size:
        im = im.crop((0, 0) + size)
    r, g, b = im.split()
    low = ImageChops.darker(ImageChops.darker(r, g), b)
    return low.point(lambda v: 255 if v < 200 else 0)


def without_axes(m, four):
    w, h = m.size
    for x, y in [(0, 0), (w // 2, 0), (0, h // 2), (w // 2, h // 2)] if four else [(0, 0)]:
        ww, hh = (w // 2, h // 2) if four else (w, h)
        m.paste(0, (x, y, x + 62, y + 52))
        m.paste(0, (x, y + hh - 66, x + 66, y + hh))
    return m


def share(a, b):
    n = a.histogram()[255]
    return 100. if not n else 100 * ImageChops.multiply(a, b.filter(ImageFilter.MaxFilter(5))).histogram()[255] / n


def main(ours, theirs, names):
    bad = 0
    for n in names:
        try:
            a = Image.open('%s/%s.png' % (ours, n))
            b = Image.open('%s/r-%s.png' % (theirs, n)).convert('RGB').crop(BOX)
        except OSError as e:
            print(n, e)
            bad += 1
            continue
        a = ink(a, b.size)
        b = ink(b)
        w, h = b.size
        four = b.crop((w // 2 - 3, 0, w // 2 + 4, h)).resize((1, h), Image.BOX).point(lambda v: 255 if v else 0).histogram()[255] > .9 * h
        best = max(((min(share(p, q), share(q, p)), dx, dy) for dx in range(-3, 4) for dy in range(-3, 4)
                    for p in [without_axes(ImageChops.offset(a, dx, dy), four)] for q in [without_axes(b.copy(), four)]))
        p, q = without_axes(ImageChops.offset(a, best[1], best[2]), four), without_axes(b.copy(), four)
        print('%-24s ours on theirs %5.1f, theirs on ours %5.1f, ink %6d %6d%s' % (
            n, share(p, q), share(q, p), p.histogram()[255], q.histogram()[255], ', four views' if four else ''))
    return bad


if __name__ == '__main__':
    sys.exit(main(sys.argv[1], sys.argv[2], sys.argv[3:]))
