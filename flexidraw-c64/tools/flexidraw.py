#!/usr/bin/env python3
"""Reader for Flexidraw 5.5 (C64) picture files: a PRG of 8002 bytes, load address $2000 + 8000 bitmap bytes.
usage: flexidraw.py picture.prg [out.png [colours.gp]]     (python3 -I; PNG needs Pillow)
The bitmap is the VIC-II hi-res layout: 25 rows of 40 cells, 8 bytes per cell (top to bottom), bit 7 leftmost.
A set bit is ink (dark). A colour file NAME.gp (load address, 1000 pot numbers, 23 or more pot colours) goes with
picture NAME: give it as a third argument to get a coloured PNG."""
import sys

def read(path):
    """-> (load_address, rows) where rows[y][x] is 1 for ink, 320 x 200."""
    d = open(path, 'rb').read()
    if len(d) != 8002:
        raise ValueError('not a Flexidraw picture: %d bytes, expected 8002' % len(d))
    rows = [[0] * 320 for _ in range(200)]
    for i, b in enumerate(d[2:]):
        cell, line = divmod(i, 8)
        cy, cx = divmod(cell, 40)
        for k in range(8):
            rows[cy * 8 + line][cx * 8 + k] = (b >> (7 - k)) & 1
    return d[0] | d[1] << 8, rows

# the 16 C64 colours (approximate RGB)
C64 = [(0,0,0),(255,255,255),(136,57,50),(103,182,189),(139,63,150),(85,160,73),(64,49,141),(191,206,114),
       (139,84,41),(87,66,0),(184,105,98),(80,80,80),(120,120,120),(148,224,137),(120,105,196),(159,159,159)]

def read_colour(path):
    """-> (cells, pots): cells[row][col] is a pot number (A=1 .. W=23), pots[n] = (ink, paper) colour numbers."""
    d = open(path, 'rb').read()
    if len(d) < 1025:
        raise ValueError('not a colour file')
    cells = [list(d[2 + r * 40: 42 + r * 40]) for r in range(25)]
    return cells, [(b >> 4, b & 15) for b in d[1002:1026]]

if __name__ == '__main__':
    la, rows = read(sys.argv[1])
    pts = [(x, y) for y in range(200) for x in range(320) if rows[y][x]]
    box = (min(p[0] for p in pts), min(p[1] for p in pts), max(p[0] for p in pts), max(p[1] for p in pts)) if pts else None
    print('load $%04x, %d pixels set, bounds %s' % (la, len(pts), box))
    if len(sys.argv) > 3:
        from PIL import Image
        cells, pots = read_colour(sys.argv[3])
        im = Image.new('RGB', (320, 200))
        for y in range(200):
            for x in range(320):
                n = cells[y // 8][x // 8]
                ink, paper = pots[n] if n < len(pots) else (0, 1)
                im.putpixel((x, y), C64[ink if rows[y][x] else paper])
        im.resize((640, 400), 0).save(sys.argv[2])
    elif len(sys.argv) > 2:
        from PIL import Image
        im = Image.new('1', (320, 200), 1)
        for p in pts:
            im.putpixel(p, 0)
        im.resize((640, 400), 0).save(sys.argv[2])
