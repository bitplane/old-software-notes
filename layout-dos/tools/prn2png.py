#!/usr/bin/env python3
"""Draw LayOut's printer output (Epson ESC/P or HP PCL) as a page.  prn2png.py IN.prn OUT.png"""
import re, sys
from PIL import Image, ImageDraw, ImageFont
D = 150  # pixels per inch
d = open(sys.argv[1], 'rb').read()
page = Image.new('L', (int(8.5 * D), 11 * D), 255)
pages = [page]
dr = ImageDraw.Draw(page)
try:
    font = ImageFont.truetype('DejaVuSansMono.ttf', 17)
except OSError:
    font = ImageFont.load_default()

def dot(x, y, w, h):
    dr.rectangle([x, y, x + max(w, 1) - 1, y + max(h, 1) - 1], fill=0)

def newpage():
    global page, dr
    page = Image.new('L', page.size, 255); pages.append(page); dr = ImageDraw.Draw(page)

pcl = b'\x1b*t' in d
x = y = i = 0
x = margin = 0.25 * D
y = 0.5 * D
spacing, cpi, res, cond = D / 6, 10, 75, False
while i < len(d):
    c = d[i]
    if c == 27 and pcl:
        m = re.compile(rb'\x1b([*&()])([a-z]?)([-+ ]?[\d. ]*)([A-Za-z])').match(d, i)
        if not m:
            i += 2; continue
        g, cls, n, end = m.group(1), m.group(2), m.group(3), m.group(4)
        v = float(n.replace(b' ', b'') or 0); i = m.end()
        key = g + cls + end.upper()
        if key == b'*tR': res = v
        elif key == b'*pX': x = v * D / 300 + 0.25 * D
        elif key == b'*pY': y = v * D / 300 + 0.5 * D
        elif key == b'&kH' and v: cpi = 120 / v
        elif key == b'&lD' and v: spacing = D / v
        elif key == b'&aL': margin = 0.25 * D + v * D / cpi; x = margin
        elif g + cls == b'&a' and end in b'rR':
            y = 0.5 * D + v * spacing
            col = re.compile(rb' *(\d+)C').match(d, i)
            if col:
                x = 0.25 * D + int(col.group(1)) * D / cpi; i = col.end()
        elif key == b'*bW':
            row = d[i:i + int(v)]; i += int(v)
            s = D / res
            for k, b in enumerate(row):
                for bit in range(8):
                    if b & 0x80 >> bit: dot(x + (k * 8 + bit) * s, y, s, s)
            y += s
    elif c == 27:
        cmd = d[i + 1:i + 2]; i += 2
        if cmd == b'*':
            mode, n = d[i], d[i + 1] + 256 * d[i + 2]; i += 3
            dpi = {0: 60, 1: 120, 2: 120, 3: 240, 4: 80, 5: 72, 6: 90}[mode]
            for k, b in enumerate(d[i:i + n]):
                for bit in range(8):
                    if b & 0x80 >> bit: dot(x + k * D / dpi, y + bit * D / 72, D / dpi, D / 72)
            x += n * D / dpi; i += n
        elif cmd == b'3': spacing = d[i] * D / 216; i += 1
        elif cmd == b'0': spacing = D / 8
        elif cmd == b'2': spacing = D / 6
        elif cmd == b'M': cpi = 12
        elif cmd == b'P': cpi = 10
        elif cmd == b'l': margin = d[i] * D / cpi; x = margin; i += 1
    elif c == 15: cond = True; i += 1
    elif c == 18: cond = False; i += 1
    elif c == 13: x = margin; i += 1
    elif c == 10:
        y += spacing; i += 1
        if y > 10.6 * D: newpage(); y = 0.5 * D
    elif c == 12:
        i += 1
        if i < len(d) - 3: newpage()
        x, y = margin, 0.5 * D
    else:
        if c >= 32:
            dr.text((x, y), bytes([c]).decode('cp437'), font=font, fill=0); x += D / ({10: 17.14, 12: 20}.get(cpi, cpi) if cond else cpi)
        i += 1
out = sys.argv[2]
for n, p in enumerate(pages):
    p.save(out if n == 0 else out.replace('.png', f'-{n + 1}.png'))
