#!/usr/bin/env python3
"""ani3d.py FILE.ANI [-p out.png] - read 3D Studio (Cobra Soft, Amstrad CPC) animation files.

Layout: 128-byte AMSDOS header (binary, load &8000, length L at offset 24), then
  word N = L-3, byte FE, then one block per picture, each ended by FE.
A picture is a list of polylines separated by FF; a polyline is a list of (x, y) byte pairs."""
import sys
def read(path):
    d = open(path, 'rb').read()
    ln = d[24] | d[25] << 8
    b = d[128:128+ln]
    n = b[0] | b[1] << 8
    assert n == ln-3 and b[2] == 0xFE and b[-1] == 0xFE, 'not an animation'
    pics, i = [[]], 3
    line = []
    while i < len(b):
        if b[i] in (0xFE, 0xFF):
            if line: pics[-1].append(line)
            line = []
            if b[i] == 0xFE and i+1 < len(b): pics.append([])
            i += 1
        else:
            line.append((b[i], b[i+1])); i += 2
    return pics
def draw(pics, out, cols=6):
    from PIL import Image, ImageDraw
    rows = (len(pics)+cols-1)//cols
    im = Image.new('L', (cols*202, rows*202), 255); g = ImageDraw.Draw(im)
    for k, p in enumerate(pics):
        ox, oy = (k % cols)*202, (k//cols)*202
        g.rectangle([ox, oy, ox+201, oy+201], outline=180)
        for l in p:
            g.line([(ox+x, oy+200-y) for x, y in l], fill=0)
    im.save(out)
if __name__ == '__main__':
    p = read(sys.argv[1])
    xs = [x for q in p for l in q for x, y in l]; ys = [y for q in p for l in q for x, y in l]
    print(sys.argv[1].split('/')[-1], len(p), 'pictures, polylines per picture', [len(q) for q in p][:12], 'x', min(xs), max(xs), 'y', min(ys), max(ys))
    if '-p' in sys.argv: draw(p, sys.argv[sys.argv.index('-p')+1])
