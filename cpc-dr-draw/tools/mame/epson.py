# epson.py IN.prn OUT.png : draw the ESC K / ESC A graphics of an Epson print (60 x 72 dots an inch)
import sys
from PIL import Image
d = open(sys.argv[1], 'rb').read(); i = 0; x = y = 0; sp = 12; dots = []
while i < len(d):
    if d[i] == 27:
        c = chr(d[i+1])
        if c == 'A': sp = d[i+2]; i += 3
        elif c == '2': sp = 12; i += 2
        elif c in 'KL':
            n = d[i+2] + 256 * d[i+3]
            for b in d[i+4:i+4+n]:
                dots += [(x, y + k) for k in range(8) if b & (128 >> k)]; x += 1
            i += 4 + n
        else: print('unknown ESC', c); i += 2
    else:
        if d[i] == 10: y += sp
        elif d[i] == 13: x = 0
        i += 1
w = max([p[0] for p in dots] + [479]) + 1; h = max([p[1] for p in dots] + [0]) + 8
im = Image.new('1', (w, h), 1)
for p in dots: im.putpixel(p, 0)
im.resize((w * 6 // 5, h)).save(sys.argv[2]); print(sys.argv[2], w, h, len(dots))
