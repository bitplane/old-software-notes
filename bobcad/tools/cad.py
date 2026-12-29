#!/usr/bin/env python3
"""cad.py [-a] FILE.CAD... - count and list the records of a BobCAD for Windows drawing (see ../format.md).
Run with python3 -I. Points, lines and arcs are decoded, text strings are shown, other record types are only counted.
-a lists every record, else the first six. Lengths are printed in inches (the file holds millimetres)."""
import sys, re, struct, math, collections
# type, version (02 or 04) 00, number, colour 00 00 R G B 00 00 f, layer, 2 bytes, 4 zeros
HEAD = re.compile(rb'(?=([\x01-\x08])[\x02\x04]\x00(..)\x00\x00(...)\x00\x00[\x00\x01](..)..\x00{4})', re.S)
TEXT = re.compile(rb'(?=(\x07)[\x02\x04]\x00(..)\x00\x00(...)\x00\x00[\x00\x01](..))', re.S)   # no zeros after layer
SIZE = {1: 45, 2: 71, 3: 87, 4: 143, 5: 143, 6: 135, 7: 90, 8: 161}      # whole record, seen in the supplied files
def read(path):
    d = open(path, 'rb').read()
    if d[:16] != b'LSNAH-Magic Ver ': raise ValueError('not a BobCAD .CAD')
    out, pos = [], 1500                                  # records start near 1850; skip the preview
    while True:
        m = min(filter(None, (HEAD.search(d, pos), TEXT.search(d, pos))), key=lambda x: x.start(), default=None)
        if not m or m.start() + SIZE[m[1][0]] > len(d): break
        p, t = m.start(), m[1][0]
        if t == 1: name, v = 'point', struct.unpack_from('<3d', d, p + 21)
        elif t == 2: name, v = 'line', struct.unpack_from('<6d', d, p + 23)
        elif t == 3: name, v = 'arc', struct.unpack_from('<8d', d, p + 23)
        elif t == 7: name, v = 'text', d[p+49:p+69].split(b'\0')[0].decode('cp1252', 'replace')
        else: name, v = 'type%d' % t, ()
        out.append((name, struct.unpack('<H', m[2])[0], tuple(m[3]), struct.unpack('<h', m[4])[0], v))
        pos = p + 45                                     # shortest record; do not trust the length further
    return d[16:19].decode(), out
if __name__ == '__main__':
    every = '-a' in sys.argv
    for f in [a for a in sys.argv[1:] if a != '-a']:
        ver, ents = read(f)
        print(f, 'version', ver, dict(collections.Counter(e[0] for e in ents)), 'total', len(ents))
        for name, num, rgb, layer, v in ents if every else ents[:6]:
            if name == 'text': vals = [repr(v)]
            else:
                vals = ['%.4f' % (x/25.4) for x in v[:4 if name == 'arc' else 6]]
                if name == 'arc': vals += ['deg %.2f %.2f' % (math.degrees(v[4]), math.degrees(v[5]))]
            print('  %-6s %5d colour %s layer %d:' % (name, num, rgb, layer), *vals)
