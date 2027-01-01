#!/usr/bin/env python3
"""read_cad.py FILE... - list what is in Campus CAD 1.2a .CAD, .PLT and .SYM files.

Numbers are big-endian; reals are Motorola fast floating point. See ../format.md."""
import math
import sys

NAMES = {2: 'line', 3: 'arc', 10: 'hatch', 12: 'text', 13: 'dim-line', 14: 'dim-angle', 15: 'dim-angle-arc',
         16: 'dim-circle', 17: 'dim-points', 20: 'symbol'}
STATES = {0: 'hidden', 1: 'visible', 2: 'active'}
ENDS = {0: 'none', 1: 'arrow', 2: 'dot', 3: 'tick', 255: 'ff'}
POINTS = {13: 6, 14: 6, 15: 2, 16: 5, 17: 2}    # points in each kind of dimension record
ANGLE_AFTER = {14, 15}                           # these carry the angle as one more real


def u(d, o, n):
    return int.from_bytes(d[o:o + n], 'big')


def f(d, o):
    """Fast floating point: 24-bit mantissa, sign bit, 7-bit exponent biased by 64."""
    m, e = u(d, o, 3), d[o + 3]
    if not m:
        return 0.0
    return round(math.ldexp(-m if e & 0x80 else m, (e & 0x7f) - 88), 3)


def pt(r, o):
    return f'({f(r, o):g},{f(r, o + 4):g})'


def text(b):
    # the Atari ST character set agrees with code page 437 for the accented letters used here
    return b.decode('cp437')


def record(r, pos, indent):
    kind, sub, size, attr = r[:4]
    head = f'{indent}@{pos} {NAMES.get(kind, kind)} sub={sub} len={size} pen={attr >> 3} style={attr & 7}'
    if kind == 2:
        return f'{head} {pt(r, 4)}-{pt(r, 12)}'
    if kind == 3:
        return f'{head} centre {pt(r, 4)} start {pt(r, 12)} sweep {f(r, 28):g}'
    if kind == 10:
        return f'{head} stroke-bytes {u(r, 4, 4)} box {pt(r, 8)}-{pt(r, 16)}'
    if kind == 12:
        s = text(r[24:].split(b'\0')[0])
        return (f'{head} at {pt(r, 4)} angle {f(r, 8 + 4):g} height {f(r, 16):g} slant {u(r, 20, 2)} '
                f'underline {u(r, 22, 2)} {s!r}')
    if kind in POINTS:
        o = 26
        points = [pt(r, o + 8 * i) for i in range(POINTS[kind])]
        o += 8 * POINTS[kind]
        extra = ''
        if kind in ANGLE_AFTER:
            extra = f' angle-value {f(r, o):g}'
            o += 4
        strings = [text(r[o:].split(b'\0')[0])]
        tol = u(r, 22, 2)
        if tol:     # upper and lower tolerance follow, each starting on an even address
            p = o
            for _ in range(2):
                p = r.index(b'\0', p) + 1
                p += p & 1
                strings.append(text(r[p:].split(b'\0')[0]))
        return (f'{head} text-at {pt(r, 4)} angle {f(r, 12):g} height {f(r, 16):g} slant {u(r, 20, 2)} '
                f'tolerances {tol} ends {ENDS.get(r[24], r[24])}/{ENDS.get(r[25], r[25])} '
                f'points {" ".join(points)}{extra} strings {strings}')
    if kind == 20:
        name = text(r[24:].split(b'\0')[0])
        return (f'{head} ({"fixed" if sub == 2 else "normal"}) {name!r} member-bytes {u(r, 4, 4)} '
                f'box {pt(r, 8)}-{pt(r, 16)}')
    return f'{head} {r[4:].hex()}'


def records(d, pos, end, indent='  '):
    member_end = 0
    while pos < end:
        kind, size = d[pos], d[pos + 2]
        if size < 4 or pos + size > end:
            raise ValueError(f'bad record at {pos}')
        r = d[pos:pos + size]
        inner = '    ' if pos < member_end else ''
        print(record(r, pos, indent + inner))
        if kind in (10, 20):
            member_end = pos + size + u(r, 4, 4)
        pos += size


def library(d):
    pos = 0
    while pos < len(d):
        sub, hlen, size = d[pos], d[pos + 1], u(d, pos + 6, 4)
        if hlen != 64:
            raise ValueError(f'no symbol entry at {pos}')
        name = text(d[pos + 50:pos + 64].strip(b'\0'))
        print(f' @{pos} {"fixed" if sub == 2 else "normal"} symbol {name!r} scale {f(d, pos + 2):g} '
              f'member-bytes {size} box {pt(d, pos + 10)}-{pt(d, pos + 18)} '
              f'reference points {pt(d, pos + 26)} {pt(d, pos + 34)}')
        records(d, pos + 64, pos + 64 + size, '    ')
        pos += 64 + size


def read(path):
    d = open(path, 'rb').read()
    if path.upper().endswith('.SYM'):
        print(f'{path}: {len(d)} bytes, symbol library')
        return library(d)
    kind = u(d, 8, 2)
    print(f'{path}: {len(d)} bytes, type {kind}, scale {f(d, 12):g}, sheet {f(d, 16):g} x {f(d, 20):g}')
    if kind == 99:          # plot file: records straight after the header
        return records(d, 24, len(d))
    if kind != 120:
        raise ValueError('not a Campus CAD 1.2a drawing')
    pos = 24
    while pos < len(d):     # drawing: one 40-byte header per layer
        tag, state, hlen = d[pos], d[pos + 1], d[pos + 2]
        if tag != 30 or hlen != 40:
            raise ValueError(f'no layer header at {pos}')
        size, num = u(d, pos + 4, 4), u(d, pos + 8, 4)
        print(f' layer {num}: {STATES.get(state, state)}, {size} bytes of records')
        records(d, pos + 40, pos + 40 + size)
        pos += 40 + size


for p in sys.argv[1:]:
    read(p)
