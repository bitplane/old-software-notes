#!/usr/bin/env python3
"""Reader for INPUT-CAD V4 (C64) drawing files (.g "Gesamtdaten"; other kinds are dumped raw).
usage: inputcad.py FILE..."""
import sys, struct

def xy(lo, hi, ylo):
    "x = 10 bits, y = 10 bits, the top two of each packed in the x high byte"
    return lo | (hi & 3) << 8, ylo | (hi >> 2 & 3) << 8

def text(b):   # C64 screen codes
    return ''.join(chr(64 + c) if 1 <= c <= 26 else chr(c) if 32 <= c < 64 else '\\x%02x' % c for c in b)

def read(d):
    if not d.endswith(b'FROSCH@@@'):
        raise ValueError('no FROSCH@@@ trailer')
    r = {}
    r['cursor'] = struct.unpack_from('<HH', d, 0)
    r['window'] = struct.unpack_from('<HH', d, 4)
    pos = [struct.unpack_from('>HH', d, 8 + 4 * i) for i in range(9)]        # stored 9..1, y then x
    r['positions'] = {9 - i: (x, y) for i, (y, x) in enumerate(pos)}
    p = 44
    n = struct.unpack_from('<H', d, p)[0]; p += 2
    seg = d[p:p + n]; p += n
    r['lines'], r['circles'] = [], []
    i = 0
    while i < len(seg):
        a = seg[i:i + 6]; i += 6
        x1, y1 = xy(*a[:3])
        style = dict(type=a[1] >> 5, thick=bool(a[1] & 0x10))
        if a[4] & 0xf0 == 0x30:                                              # circle: two records
            b = seg[i:i + 6]; i += 6
            r['circles'].append(dict(centre=(x1, y1), radius=b[0], start=b[1] | (b[3] >> 2 & 3) << 8,
                                     end=b[2] | (b[3] & 3) << 8, byte4=b[4], **style))
        else:
            r['lines'].append(dict(p1=(x1, y1), p2=xy(*a[3:]), **style))
    count = d[p]; p += 1
    r['object_definitions'] = count
    if count:
        n = struct.unpack_from('<H', d, p)[0]; p += 2
        r['object_data'] = d[p:p + n].hex(); p += n
    n = struct.unpack_from('<H', d, p)[0]; p += 2
    end = p + n; r['texts'] = []
    while p < end:
        lo, hi, ylo, ln = d[p:p + 4]; p += 4
        r['texts'].append(dict(at=xy(lo, hi, ylo), turn=(hi >> 4 & 3) * 90, wide=bool(hi & 0x40),
                               tall=bool(hi & 0x80), text=text(d[p:p + ln]))); p += ln
    n = struct.unpack_from('<H', d, p)[0]; p += 2
    r['placed'] = [dict(at=xy(*d[i:i + 3]), attr=d[i + 1] >> 4, object=d[i + 3]) for i in range(p, p + n, 4)]
    p += n
    r['line_patterns'] = d[p:p + 8][::-1].hex()      # type 0 first
    if p + 8 + 9 != len(d):
        raise ValueError('%d bytes left over' % (len(d) - p - 17))
    return r

if __name__ == '__main__':
    for f in sys.argv[1:]:
        d = open(f, 'rb').read()
        print('==', f.split('/')[-1], len(d), 'bytes')
        try:
            for k, v in read(d).items():
                if k == 'positions':
                    v = {n: q for n, q in v.items() if q != (0, 0)}
                print(' ', k, v)
        except (ValueError, IndexError, struct.error) as e:
            print('  not a .g file:', e, d.hex())
