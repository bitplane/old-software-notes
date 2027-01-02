#!/usr/bin/env python3
"""draw.py OUT.png TITLE PIECE.plt...: the pieces of one garment, drawn from the HPGL to one scale on a grid in inches (bold line every 5 in).
Black: pen-down lines of the default line type (cutting line). Grey: lines with an HPGL line type (seam lines, folds). Blue: the file's own lettering, listed under the piece (the cross marks where its first line starts)."""
import os, sys
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ds2read import read_hpgl
U = 1016.0
def draw(out, title, files, ppi=12, maxw=1600):
    font = ImageFont.load_default(10); head = ImageFont.load_default(13)
    panels = []
    for f in files:
        lines, labels = read_hpgl(f)
        xs = [c for l in lines for c in (l[0], l[2])]; ys = [c for l in lines for c in (l[1], l[3])]
        x0, x1, y0, y1 = min(xs)/U, max(xs)/U, min(ys)/U, max(ys)/U
        gx0, gy0 = int(x0 // 1), int(y0 // 1); gx1, gy1 = int(-(-x1 // 1)), int(-(-y1 // 1))
        w, h = (gx1-gx0)*ppi + 1, (gy1-gy0)*ppi + 1
        solid = [l for l in lines if l[5] == 0]
        sx = [c for l in solid for c in (l[0], l[2])]; sy = [c for l in solid for c in (l[1], l[3])]
        name = '%s   %.2f x %.2f in' % (os.path.basename(f), (max(sx)-min(sx))/U, (max(sy)-min(sy))/U)
        pw = max(w, int(head.getlength(name)) + 4)
        txt = [t.strip() for _a, _b, t, _h in labels]
        pw = max(pw, int(max([font.getlength(t) for t in txt] + [0])) + 6)
        pw = min(pw, max(w, 520))
        im = Image.new('RGB', (pw, h + 24 + 12*len(txt)), 'white'); d = ImageDraw.Draw(im)
        d.text((0, 2), name, fill=(0, 0, 0), font=head)
        for i in range(gx0, gx1+1):
            X = (i-gx0)*ppi; d.line([X, 20, X, 20+h-1], fill=(190, 190, 190) if i % 5 == 0 else (232, 232, 232))
        for j in range(gy0, gy1+1):
            Y = 20 + h - 1 - (j-gy0)*ppi; d.line([0, Y, w-1, Y], fill=(190, 190, 190) if j % 5 == 0 else (232, 232, 232))
        P = lambda a, b: ((a/U-gx0)*ppi, 20 + h - 1 - (b/U-gy0)*ppi)
        for a, b, c, e, pen, lt in lines:
            d.line([P(a, b), P(c, e)], fill=(110, 110, 110) if lt else (0, 0, 0), width=1 if lt else 2)
        for a, b, _t, _h in labels[:1]:
            X, Y = P(a, b); d.line([X-3, Y, X+3, Y], fill=(30, 90, 200)); d.line([X, Y-3, X, Y+3], fill=(30, 90, 200))
        for k, t in enumerate(txt):
            d.text((0, h + 23 + 12*k), t, fill=(30, 90, 200), font=font)
        panels.append(im)
    gap, x, y, rowh, pos, W = 16, 8, 30, 0, [], 400
    for im in panels:
        if x + im.width + 8 > maxw and x > 8: x, y, rowh = 8, y + rowh + gap, 0
        pos.append((x, y)); x += im.width + gap; rowh = max(rowh, im.height); W = max(W, x)
    page = Image.new('RGB', (max(W, int(head.getlength(title))+16), y + rowh + 8), 'white')
    ImageDraw.Draw(page).text((8, 8), title, fill=(0, 0, 0), font=head)
    for im, p in zip(panels, pos): page.paste(im, p)
    page.convert('P', palette=Image.Palette.ADAPTIVE, colors=16).save(out, optimize=True)
if __name__ == '__main__':
    draw(sys.argv[1], sys.argv[2], sys.argv[3:])
