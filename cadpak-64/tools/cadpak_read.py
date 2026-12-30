#!/usr/bin/env python3
"""Read CADPAK-64 pictures (p.*), object/font sheets (o.*) and pattern sets (z.*) and write PNGs.

  cadpak_read.py DISK.d64            list files; render every p./o./z. file into the current folder
  cadpak_read.py p.name [out.png]    render one extracted PRG file (with its 2-byte load address)

Layout (see format.md): load address $A000, 8000-byte hires bitmap, 192 unused,
1000 colour bytes (file offset 2+8192), then 72 bytes of sprite pointers and program variables.
"""
import sys, os
from PIL import Image

PAL = [(0,0,0),(255,255,255),(136,57,50),(103,182,189),(139,63,150),(85,160,73),(64,49,141),(191,206,114),
       (139,84,41),(87,66,0),(184,105,98),(80,80,80),(120,120,120),(148,224,137),(120,105,196),(159,159,159)]

def parse(data):
    if len(data) < 2 + 9192 or data[:2] != b'\x00\xa0':
        raise ValueError('not a CADPAK screen file (need load address $A000 and at least 9194 bytes)')
    b = data[2:]
    return b[:8000], b[8192:9192], b[9192:]

def render(data):
    bitmap, colour, _ = parse(data)
    im = Image.new('RGB', (320, 200))
    px = im.load()
    for i, byte in enumerate(bitmap):
        row, rest = divmod(i, 320)
        cell, line = divmod(rest, 8)
        c = colour[row * 40 + cell]
        for bit in range(8):
            px[cell * 8 + bit, row * 8 + line] = PAL[c >> 4] if byte & (0x80 >> bit) else PAL[c & 15]
    return im

def parse_z(data):
    """z.* fill-pattern set -> list of 7 patterns, each 8 rows (ints, bit 7 = left).
    Load address $C840, eight 64-byte C64 sprite images; images 1-7 are the patterns as listed on screen
    (image 0 is not one). A sprite row is 3 bytes; the pattern is the first byte of rows 0-7."""
    if len(data) != 514 or data[:2] != b'\x40\xc8':
        raise ValueError('not a CADPAK pattern set (need load address $C840 and 514 bytes)')
    return [[data[2 + 64 * n + 3 * r] for r in range(8)] for n in range(1, 8)]

def render_z(data):
    """the seven patterns side by side, each tiled over 32 x 32 pixels"""
    im = Image.new('RGB', (7 * 40 - 8, 32), (128, 128, 128))
    for n, rows in enumerate(parse_z(data)):
        for y in range(32):
            for x in range(32):
                im.putpixel((n * 40 + x, y), PAL[0] if rows[y % 8] & (0x80 >> x % 8) else PAL[1])
    return im

def render_any(data):
    return render_z(data) if data[:2] == b'\x40\xc8' else render(data)

def d64_files(path):
    """yield (name, type, blocks, closed, data) for each directory entry of a 35-track D64."""
    img = open(path, 'rb').read()
    spt = [21]*17 + [19]*7 + [18]*6 + [17]*5
    sec = lambda t, s: img[(sum(spt[:t-1]) + s) * 256:][:256]
    t, s, seen = 18, 1, set()
    while t and (t, s) not in seen:
        seen.add((t, s))
        d = sec(t, s)
        for e in range(0, 256, 32):
            ent = d[e:e+32]
            if not ent[2] & 7:
                continue
            name = ent[5:21].rstrip(b'\xa0').decode('latin1').lower()
            data, ft, fs, chain = b'', ent[3], ent[4], set()
            while ft and (ft, fs) not in chain:
                chain.add((ft, fs))
                x = sec(ft, fs)
                data += x[2:256] if x[0] else x[2:x[1]+1]
                ft, fs = x[0], x[1]
            yield name, ent[2] & 7, ent[30] | ent[31] << 8, bool(ent[2] & 0x80), data
        t, s = d[0], d[1]

def main(args):
    if args[0].lower().endswith('.d64'):
        for name, _, blocks, closed, data in d64_files(args[0]):
            note = ''
            if name[:2] in ('p.', 'o.', 'z.') and closed:
                try:
                    out = name.replace(' ', '_').replace('/', '_') + '.png'
                    render_any(data).save(out)
                    note = '-> ' + out
                except ValueError as err:
                    note = str(err)
            print(f'{blocks:4} {name!r:22} {len(data):6} bytes{"" if closed else " (not closed)"} {note}')
    else:
        out = args[1] if len(args) > 1 else os.path.basename(args[0]) + '.png'
        render_any(open(args[0], 'rb').read()).save(out)
        print(out)

if __name__ == '__main__':
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    main(sys.argv[1:])
