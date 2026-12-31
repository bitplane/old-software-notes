#!/usr/bin/env python3
"""escp.py IN.PRN OUT.png: draw what Vectoria 3D's impri sends to an Epson printer (ESC 3 n, ESC L lo hi data, CR, LF, ESC 2).

The CPC's printer port carries 7 bits, so the top pin never fires. Units here: x in dots, y in 1/216 inch."""
import sys
from PIL import Image


def dots_of(d):
    i = x = y = 0
    spacing, dots = 36, []
    while i < len(d):
        if d[i] == 27 and d[i + 1] == 0x33:
            spacing, i = d[i + 2], i + 3
        elif d[i] == 27 and d[i + 1] == ord('L'):
            n = d[i + 2] + 256 * d[i + 3]
            for k, b in enumerate(d[i + 4:i + 4 + n]):
                dots += [(x + k, y + 3 * bit) for bit in range(8) if b & (128 >> bit)]
            x, i = x + n, i + 4 + n
        elif d[i] == 27:
            i += 2
        else:
            if d[i] == 13:
                x = 0
            if d[i] == 10:
                y += spacing
            i += 1
    return dots


if __name__ == '__main__':
    dots = dots_of(open(sys.argv[1], 'rb').read())
    im = Image.new('1', (max(x for x, _ in dots) + 1, max(y for _, y in dots) + 3), 1)
    for x, y in dots:
        for k in range(3):
            im.putpixel((x, y + k), 0)
    im.save(sys.argv[2])
