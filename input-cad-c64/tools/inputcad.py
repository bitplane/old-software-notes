#!/usr/bin/env python3
"""Reader for INPUT-CAD V4 (C64) drawing files: .g .l .o .t .i .k .p (see ../format.md).
usage: inputcad.py FILE...      the kind is taken from the last letter of the file name"""
import sys, struct

END = b'FROSCH@@@'

def xy(lo, hi, ylo):
    "x = 10 bits, y = 10 bits, the top two of each packed in the x high byte"
    return lo | (hi >> 2 & 3) << 8, ylo | (hi & 3) << 8

def char(c):
    "C64 screen code; 80 hex added = reverse video"
    rev, c = c & 0x80, c & 0x7f
    s = '@' if c == 0 else chr(64 + c) if c <= 26 else '[£]↑←'[c - 27] if c <= 31 else chr(c) if c < 64 else '{%02x}' % c
    return '{rvs %s}' % s if rev else s

def header(d):
    r = {'cursor': struct.unpack_from('<HH', d, 0), 'window': struct.unpack_from('<HH', d, 4)}
    pos = [struct.unpack_from('>HH', d, 8 + 4 * i) for i in range(9)]        # stored 9..1, y then x
    r['positions'] = {9 - i: (x, y) for i, (y, x) in enumerate(pos)}
    return 44, r

def block(d, p):
    "u16 LE byte count + bytes"
    n = struct.unpack_from('<H', d, p)[0]
    return p + 2 + n, d[p + 2:p + 2 + n]

def lines(d, p, r):
    p, seg = block(d, p)
    r['lines'], r['circles'] = [], []
    i = 0
    while i < len(seg):
        a = seg[i:i + 6]; i += 6
        x1, y1 = xy(*a[:3])
        style = dict(type=a[1] >> 5, thick=bool(a[1] & 0x10))
        if a[4] & 0xf0 == 0x30:                                              # circle: two records
            b = seg[i:i + 6]; i += 6
            r['circles'].append(dict(centre=(x1, y1), radius=b[0], start=b[1] | (b[3] >> 2 & 3) << 8,
                                     end=b[2] | (b[3] & 3) << 8, mark=b[4], **style))
        else:
            r['lines'].append(dict(p1=(x1, y1), p2=xy(*a[3:]), **style))
    return p

def unpack(data):
    """One object picture. Byte 0: 0 = wide (96 x 42), 1 = tall (48 x 84). Then the bit rows, MSB left,
    with 00 n standing for n zero bytes. Zero bytes past the last row are padding."""
    out = bytearray(); i = 1
    while i < len(data):
        if data[i] == 0:
            out += bytes(data[i + 1]); i += 2
        else:
            out.append(data[i]); i += 1
    w, h = (48, 84) if data[0] else (96, 42)
    pts = [(x, y) for y in range(len(out) * 8 // w) for x in range(w) if out[y * w // 8 + x // 8] & 0x80 >> x % 8]
    if any(y >= h for x, y in pts):
        raise ValueError('object point outside the field')
    return dict(shape='tall' if data[0] else 'wide', unpacked=len(out), points=len(pts),
                box=(min(x for x, y in pts), min(y for x, y in pts), max(x for x, y in pts), max(y for x, y in pts)) if pts else None,
                bitmap=pts)

def definitions(d, p, r):
    count = d[p]; p += 1
    r['objects'] = []
    for _ in range(count):
        p, data = block(d, p)
        r['objects'].append(dict(unpack(data), data=data.hex()))
    return p

def texts(d, p, r):
    p, seg = block(d, p)
    i = 0; r['texts'] = []
    while i < len(seg):
        lo, hi, ylo, ln = seg[i:i + 4]; i += 4
        turn = (hi >> 4 & 3) * 90
        s = [char(c) for c in seg[i:i + ln]]; i += ln
        r['texts'].append(dict(at=xy(lo, hi, ylo), turn=turn, wide=bool(hi & 0x40), tall=bool(hi & 0x80),
                               text=''.join(s[::-1] if turn >= 180 else s)))     # 180/270 are stored backwards
    return p

def placed(d, p, r):
    p, seg = block(d, p)
    r['placed'] = [dict(at=xy(*seg[i:i + 3]), attr=seg[i + 1] >> 4, object=seg[i + 3]) for i in range(0, len(seg), 4)]
    return p

def patterns(d, p, r):
    r['line_patterns'] = d[p:p + 8][::-1].hex()      # type 0 first
    return p + 8

PARTS = {'g': (lines, definitions, texts, placed, patterns), 'l': (lines, patterns), 'o': (definitions, placed),
         't': (texts,), 'i': (definitions,), 'k': (patterns,), 'p': ()}

def read(d, kind='g'):
    if not d.endswith(END):
        raise ValueError('no FROSCH@@@ trailer')
    p, r = header(d) if kind in 'gp' else (0, {})
    for part in PARTS[kind]:
        p = part(d, p, r)
    if p != len(d) - len(END):
        raise ValueError('%d bytes left over' % (len(d) - len(END) - p))
    return r

if __name__ == '__main__':
    for f in sys.argv[1:]:
        d = open(f, 'rb').read()
        print('==', f.split('/')[-1], len(d), 'bytes')
        try:
            for k, v in read(d, f[-1]).items():
                if k == 'positions':
                    v = {n: q for n, q in v.items() if q != (0, 0)}
                if k == 'objects':
                    v = [{a: b for a, b in o.items() if a != 'bitmap'} for o in v]
                print(' ', k, v)
        except (ValueError, IndexError, struct.error, KeyError) as e:
            print('  cannot read:', e, d.hex())
