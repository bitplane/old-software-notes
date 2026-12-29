#!/usr/bin/env python3
"""kcf.py FILE.KCF|FILE.LIB - list the records of a Key CAD Complete 6.0 drawing. Lengths shown in feet."""
import struct, sys
FT = 0.3048
NAMES = {17: 'LINE', 19: 'CIRCLE', 20: 'TEXT', 22: 'BEZIER', 23: 'ARC', 28: 'DIMENSION', 30: 'PATH', 34: 'COORDINATE',
         24: 'POLYGON', 25: 'SYMBOL-AT', 33: 'SPLINE', 35: 'ANGLE', 38: 'LEADER'}

def real48(b):
    if b[0] == 0: return 0.0
    m = int.from_bytes(b[1:6], 'little')
    v = (1 + (m & (1 << 39) - 1) / 2 ** 39) * 2.0 ** (b[0] - 129)
    return -v if m >> 39 else v

def records(d, p):
    while p + 4 <= len(d):
        t, n = struct.unpack_from('<HH', d, p)
        yield p, t, d[p + 4:p + 4 + n]
        p += 4 + n

def reals(b):
    return [round(real48(b[i:i + 6]) / FT, 4) for i in range(0, len(b) - len(b) % 6, 6)]

def element(t, b):
    style, thick, sub, fill, layer = struct.unpack_from('<HBBHH', b, 0)
    s = f'{NAMES.get(t, t)} layer={layer} style={style} thick={thick} sub={sub} fill={fill} space={reals(b[8:14])[0]}'
    b = b[14:]
    if t == 17: x, y, dx, dy = reals(b[:24]); return s + f' from ({x}, {y}) d ({dx}, {dy})'
    if t == 19: x, y, r = reals(b[:18]); return s + f' centre ({x}, {y}) radius {r}'
    if t == 23:
        x, y, r = reals(b[:18]); asp, a1, a2 = (round(real48(b[i:i + 6]), 4) for i in (18, 24, 30))
        return s + f' centre ({x}, {y}) radius {r} aspect {asp} from {a1} to {a2} rad'
    if t == 20:
        x, y, w, h = reals(b[:24]); n = b[36]
        return s + f' at ({x}, {y}) width {w} height {h} aspect {round(real48(b[24:30]), 4)} angle {round(real48(b[30:36]), 4)} text {b[37:37 + n].decode("cp437")!r}'
    if t == 25:
        x, y = reals(b[:12]); sx, sy, ang = (round(real48(b[i:i + 6]), 4) for i in (12, 18, 24))
        return s + f' at ({x}, {y}) scale ({sx}, {sy}) angle {ang} symbol number {struct.unpack_from("<H", b, 36)[0]}'
    if t == 30:
        x, y = reals(b[:12]); closed, n = struct.unpack_from('<HH', b, 12)
        pts = [(x, y)]
        v = b[16:]
        for i in range(len(v) // 12):
            dx, dy = reals(v[12 * i:12 * i + 12]); x, y = round(x + dx, 4), round(y + dy, 4); pts.append((x, y))
        return s + f' flag={closed} n={n} points {pts}'
    k = len(b) - len(b) % 6   # types not fully worked out: show the reals (feet)
    return s + f' reals {reals(b[:k])} rest {b[k:].hex()}'

def main(path):
    d = open(path, 'rb').read()
    if d[1:15] != b'KeyCad Drawing':
        print('no KeyCad header;', len(d), 'bytes', d[:32]); return
    for p, t, b in records(d, 0x14):
        if t == 11: print(f'{p:04x} LAYER {b[1:1 + b[0]].decode("cp437").rstrip()!r} {b[13:].hex()}')
        elif t == 6: print(f'{p:04x} SYMBOL-DEF {b[3:3 + b[2]].decode("cp437")!r} (elements follow)')
        elif t in NAMES: print(f'{p:04x}', element(t, b))
        else: print(f'{p:04x} type={t} len={len(b)}' + (' ' + b.hex() if len(b) <= 12 else ''))

for f in sys.argv[1:]:
    print('==', f.rsplit('/', 1)[-1]); main(f)
