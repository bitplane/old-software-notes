#!/usr/bin/env python3
"""Render captured ImageWriter II printer data (what the IIGS sends to the serial printer) to a picture.
usage: iwrender.py PRINT.bin OUT.ppm    text is listed on stdout. Handles ESC G/S/g/V graphics, ESC F, ESC T,
ESC K colour, ESC n/N/E/e/q/Q/P/p pitch (ignored), CR, LF, FF."""
import sys
d = open(sys.argv[1], 'rb').read()
dots, i, x, y, col, lf, text = {}, 0, 0, 0, 0, 24, []
RGB = {0: (0,0,0), 1: (255,220,0), 2: (220,0,80), 3: (0,120,220), 4: (240,100,0), 5: (0,150,60), 6: (110,0,140)}
def put(px, py, c):
    old = dots.get((px, py))
    dots[(px, py)] = RGB[c] if old is None else tuple(min(a, b) for a, b in zip(old, RGB[c]))
while i < len(d):
    b = d[i] & 0x7f if d[i] != 0x1b else 0x1b
    if d[i] == 0x1b:
        c = chr(d[i+1] & 0x7f); i += 2
        if c in 'GSg':
            n = int(d[i:i+(3 if c == 'g' else 4)]); i += 3 if c == 'g' else 4
            if c == 'g': n *= 8
            for k in range(n):
                for bit in range(8):
                    if d[i+k] >> bit & 1: put(x+k, y+bit*2, col)
            x += n; i += n
        elif c == 'V':
            n = int(d[i:i+4]); v = d[i+4]; i += 5
            for k in range(n):
                for bit in range(8):
                    if v >> bit & 1: put(x+k, y+bit*2, col)
            x += n
        elif c == 'F': x = int(d[i:i+4]); i += 4
        elif c == 'T': lf = int(d[i:i+2]); i += 2
        elif c == 'K': col = int(d[i:i+1]); i += 1
        elif c == 'L': i += 3
        elif c in 'DZ': i += 2
        elif c == 'H': i += 4
        continue
    if b == 13: x = 0
    elif b == 10: y += lf; text.append('\n')
    elif b == 12: y += 200
    elif 32 <= b < 127: text.append(chr(b)); x += 8
    i += 1
print(''.join(text).strip())
if dots:
    w = max(p[0] for p in dots) + 10; h = max(p[1] for p in dots) + 10
    img = bytearray(b'\xff' * (w*h*3))
    for (px, py), c in dots.items(): img[(py*w+px)*3:(py*w+px)*3+3] = bytes(c)
    open(sys.argv[2], 'wb').write(b'P6 %d %d 255\n' % (w, h) + img)
    print('picture', w, h)
