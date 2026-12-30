#!/usr/bin/env python3
"""Reader for Hi Res Architectural Design pictures (Apple II hi-res page, 8192 bytes, loaded at $2000).
usage: hgr2png.py [--color] IN OUT.png      (280x192 pixels, written at 2x)"""
import sys
from PIL import Image
def rows(d):
    for y in range(192):
        a = (y & 7) * 0x400 + ((y >> 3) & 7) * 0x80 + (y >> 6) * 40
        yield d[a:a+40]
def image(d, color=False):
    im = Image.new('RGB', (280, 192))
    for y, r in enumerate(rows(d)):
        bits = [(b >> i) & 1 for b in r for i in range(7)]
        hi = [b >> 7 for b in r for i in range(7)]
        for x in range(280):
            if not bits[x]: continue
            c = (255, 255, 255)
            if color and not (x and bits[x-1]) and not (x < 279 and bits[x+1]):
                c = ((180, 60, 255), (60, 220, 60))[x & 1] if not hi[x] else ((40, 150, 255), (255, 130, 30))[x & 1]
            im.putpixel((x, y), c)
    return im
if __name__ == '__main__':
    a = [s for s in sys.argv[1:] if s != '--color']
    d = open(a[0], 'rb').read()
    if len(d) != 8192: sys.exit('not an 8192-byte hi-res picture')
    image(d, '--color' in sys.argv).resize((560, 384), Image.NEAREST).save(a[1])
