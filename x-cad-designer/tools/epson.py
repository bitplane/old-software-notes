#!/usr/bin/python3 -I
"""epson.py FILE [OUT.pbm] : picture of an X-CAD Epson plot file (ESC * / K / L / Y / Z column graphics; 8 pins, and
24 pins for ESC * modes 32 and up).
Prints the size in dots and the leading blank lines. One colour pass is assumed."""
import sys
d = open(sys.argv[1], 'rb').read()
i, y, x, spacing, pix, modes = 0, 0, 0, 12, set(), set()
while i < len(d):
    c = d[i]
    if c == 10: y += spacing; x = 0; i += 1
    elif c == 13: x = 0; i += 1
    elif c == 27:
        k = d[i+1:i+2]
        if k == b'A': spacing = d[i+2]; i += 3
        elif k == b'3': spacing = d[i+2]; i += 3        # 24-pin files: n/180 inch
        elif k in (b'*', b'K', b'L', b'Y', b'Z'):
            p = i + 2
            if k == b'*': modes.add(d[p]); p += 1
            else: modes.add(k.decode())
            n = d[p] + 256 * d[p+1]; p += 2
            nb = 3 if k == b'*' and d[i+2] >= 32 else 1
            for col in range(n):
                for bit in range(8 * nb):
                    if d[p + col * nb + bit // 8] & (128 >> bit % 8): pix.add((x + col, y + bit))
            x += n; i = p + n * nb
        else: i += 2
    else: i += 1
if not pix: sys.exit('no graphics')
x0, x1 = min(p[0] for p in pix), max(p[0] for p in pix)
y0, y1 = min(p[1] for p in pix), max(p[1] for p in pix)
print('graphics modes', modes, 'dots x %d..%d y %d..%d (unit 1/72 in; 1/180 in for mode 39)' % (x0, x1, y0, y1))
if len(sys.argv) > 2:
    w, h = x1 + 1, y1 - y0 + 1
    rows = [' '.join('1' if (a, b) in pix else '0' for a in range(w)) for b in range(y0, y1 + 1)]
    open(sys.argv[2], 'w').write('P1\n%d %d\n' % (w, h) + '\n'.join(rows) + '\n')
