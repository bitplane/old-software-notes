#!/usr/bin/env python3
"""read_cad.py FILE... - list what is in Campus CAD 1.2a .CAD and .PLT files (big-endian, Motorola FFP numbers)."""
import math, sys

NAMES = {2: 'line', 3: 'arc', 10: 'hatch', 12: 'text', 13: 'dim-distance', 14: 'dim-angle', 16: 'dim-circle', 17: 'dim-diameter/radius'}


def u(d, o, n):
    return int.from_bytes(d[o:o + n], 'big')


def f(d, o):
    """Motorola fast floating point: 24-bit mantissa, sign bit and 7-bit exponent biased by 64."""
    m, e = u(d, o, 3), d[o + 3]
    if not m:
        return 0.0
    return round(math.ldexp(-m if e & 0x80 else m, (e & 0x7f) - 88), 3)


def records(d, pos, end, indent='  '):
    while pos < end:
        kind, sub, size, attr = d[pos:pos + 4]
        if size < 4 or pos + size > end:
            raise ValueError(f'bad record at {pos}')
        r = d[pos:pos + size]
        out = f'{indent}@{pos} {NAMES.get(kind, kind)} sub={sub} len={size} pen={attr >> 3} style={attr & 7}'
        if kind == 2:
            out += f' from ({f(r, 4)},{f(r, 8)}) to ({f(r, 12)},{f(r, 16)})'
        elif kind == 3:
            out += f' centre ({f(r, 4)},{f(r, 8)}) start ({f(r, 12)},{f(r, 16)}) sweep {f(r, 28)}'
        elif kind == 12:
            out += (f' at ({f(r, 4)},{f(r, 8)}) angle {f(r, 12)} height {f(r, 16)} slant {u(r, 20, 2)} '
                    f'underline {u(r, 22, 2)} {r[24:].split(bytes(1))[0].decode("cp437")!r}')
        elif kind == 10:
            out += f' stroke-bytes {u(r, 4, 4)} box ' + str([f(r, i) for i in range(8, size - 3, 4)])
        else:
            out += ' ' + r[4:].hex()
        print(out)
        pos += size


def read(path):
    d = open(path, 'rb').read()
    kind = u(d, 8, 2)
    print(f'{path}: {len(d)} bytes, type {kind}, scale? {f(d, 12)}, sheet {f(d, 16)} x {f(d, 20)}')
    if kind == 99:          # plot file: records straight after the header
        return records(d, 24, len(d))
    pos = 24
    while pos < len(d):     # drawing: one 40-byte header per layer
        tag, state, hlen = d[pos], d[pos + 1], d[pos + 2]
        if tag != 30 or hlen != 40:
            raise ValueError(f'no layer header at {pos}')
        size, num = u(d, pos + 4, 4), u(d, pos + 8, 4)
        print(f' layer {num}: {("hidden", "visible", "active")[state] if state < 3 else state}, {size} bytes of records')
        records(d, pos + 40, pos + 40 + size)
        pos += 40 + size


for p in sys.argv[1:]:
    read(p)
