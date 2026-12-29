#!/usr/bin/env python3
"""Reader for Cad Master (TI-99/4A) drawings.
usage: cadmaster.py FILE [OUTPREFIX]
FILE is a TI disk image holding SCREENS, or the bare bytes of SCREENS. Writes OUTPREFIX-screenN.png
for every screen that looks like a drawing and prints what it found. Standard library only."""
import os, struct, sys, zlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tidisk import files

FIRST, SIZE = 9216, 6144            # screen N (1-9) starts at FIRST + (N-1)*SIZE

def screens_bytes(path):
    d = open(path, 'rb').read()
    if d[13:16] == b'DSK':
        for f in files(path):
            if f['name'] == 'SCREENS':
                return f['data']
        raise ValueError('no SCREENS file on this disk')
    return d

def pixels(block):
    """6144 bytes of TI bitmap pattern table -> 192 rows of 256 values 0/1."""
    img = [[0]*256 for _ in range(192)]
    for i, v in enumerate(block):
        third, rest = divmod(i, 2048)
        cell, line = divmod(rest, 8)
        x, y = (cell % 32)*8, third*64 + (cell//32)*8 + line
        for b in range(8):
            img[y][x+b] = (v >> (7-b)) & 1
    return img

def png(path, img):
    raw = b''.join(b'\0' + bytes(0 if p else 255 for p in row) for row in img)
    def chunk(t, d):
        return struct.pack('>I', len(d)) + t + d + struct.pack('>I', zlib.crc32(t + d))
    open(path, 'wb').write(b'\x89PNG\r\n\x1a\n' + chunk(b'IHDR', struct.pack('>IIBBBBB', 256, 192, 8, 0, 0, 0, 0))
                           + chunk(b'IDAT', zlib.compress(raw)) + chunk(b'IEND', b''))

def read(path):
    """{screen number: rows} for each complete screen in the file that was plausibly saved."""
    d = screens_bytes(path)
    out = {}
    for n in range(1, 10):
        block = d[FIRST+(n-1)*SIZE:FIRST+n*SIZE]
        if len(block) < SIZE:
            break
        if len(set(block)) == 1 and block[0] not in (0, 255):
            continue                 # never written (disk filler or blanks)
        out[n] = pixels(block)
    return out

if __name__ == '__main__':
    pre = sys.argv[2] if len(sys.argv) > 2 else os.path.splitext(sys.argv[1])[0]
    for n, img in read(sys.argv[1]).items():
        png('%s-screen%d.png' % (pre, n), img)
        print('screen %d: %d dots set' % (n, sum(map(sum, img))))
