#!/usr/bin/env python3
"""tdr.py - list what is in a Technobox Drafter .TDR file.   usage: python3 -I tdr.py FILE.TDR..."""
import struct, sys
STYLE = {1: 'solid', 2: 'long dash', 3: 'dotted', 4: 'dash-dot', 5: 'short dash', 6: 'dash-2-dot'}

def ffp(b):
    """Motorola Fast Floating Point: 24-bit mantissa, then sign bit and exponent (excess 64)."""
    m = int.from_bytes(b[:3], 'big'); e = b[3]
    if m == 0: return 0.0
    v = m / 2**24 * 2.0**((e & 127) - 64)
    return -v if e & 128 else v

def floats(b): return [round(ffp(b[i:i+4]), 3) for i in range(0, len(b) - len(b) % 4, 4)]
def text(b): return b.split(b'\0')[0].decode('cp437', 'replace').replace('\x1f', '{diameter}')

LAYER = {2: 'active', 1: 'shown', 0: 'hidden'}
HEAD = {1: 'arrow', 2: 'dot', 3: 'stroke', 0xff: 'arrow from outside', 0: 'none'}

DIM = {13: ('linear', 12), 14: ('angle', 13), 16: ('diameter, number outside', 10), 17: ('two-point (diameter, radius, leader, or linear without extension lines)', 4)}   # type: name, number of floats

def library(d, path):
    """one entry of a .TSY symbol library (only a one-symbol file has been seen)"""
    size = int.from_bytes(d[6:10], 'big')
    print(f'{path}: library, symbol "{text(d[50:64])}", {size} element bytes, box {floats(d[10:26])}, fixpoints {floats(d[26:42])}')
    records(d, 64, min(len(d), 64 + size))

def read(path):
    d = open(path, 'rb').read()
    if path.upper().endswith('.TSY'):
        return library(d, path)
    scale, w, h = floats(d[12:24])
    print(f'{path}: {len(d)} bytes, sheet {w:g} x {h:g} mm, scale {scale:g} (numbers below are mm on the sheet = typed value x scale)')
    records(d, 24, len(d))

def records(d, o, end):
    while o + 4 <= end:
        if d[o] == 0x1e and d[o+2] == 0x28:                      # 40-byte layer block
            print(f'  layer {int.from_bytes(d[o+8:o+12], "big")} ({LAYER.get(d[o+1], d[o+1])}), byte count field {int.from_bytes(d[o+4:o+8], "big")}')
            o += 40; continue
        kind, _, n, attr = d[o:o+4]
        if n < 4 or o + n > len(d):
            print('  unread from', o, d[o:].hex()); break
        r = d[o+4:o+n]
        pen = f'pen {attr >> 3}, {STYLE.get(attr & 7, attr & 7)}'
        if kind == 2 and n == 20:
            x1, y1, x2, y2 = floats(r); print(f'  line ({x1:g},{y1:g})-({x2:g},{y2:g}) {pen}')
        elif kind == 3 and n == 32:
            cx, cy, sx, sy, _, _, sweep = floats(r); print(f'  arc centre ({cx:g},{cy:g}) start ({sx:g},{sy:g}) sweep {sweep:g} {pen}')
        elif kind == 12:
            x, y, angle, height = floats(r[:16]); print(f'  text "{text(r[20:])}" at ({x:g},{y:g}) angle {angle:g} height {height:g} flags {r[16:20].hex()} pen {attr >> 3}')
        elif kind in DIM:
            x, y, angle, height = floats(r[:16]); what, k = DIM[kind]
            v = floats(r[22:22 + 4 * k])
            flags = int.from_bytes(r[18:20], 'big')
            rest = r[22 + 4 * k:]; cut = rest.find(b'\0') + 1
            parts = [rest] + rest[cut + cut % 2:].split(b'\0') + [b'', b'']     # the tolerances start at an even offset
            tol = f' tolerance upper "{text(parts[1])}" lower "{text(parts[2])}"' if flags & 2 else ''
            print(f'  {what} dimension "{text(parts[0])}"{tol} at ({x:g},{y:g}) angle {angle:g} height {height:g} ends {HEAD.get(r[20], r[20])} / {HEAD.get(r[21], r[21])}, points {v} pen {attr >> 3}')
        elif kind == 10:                                          # group head: the hatch lines follow
            print(f'  hatch: next {int.from_bytes(r[:4], "big")} bytes are its lines, box {floats(r[4:20])} pen {attr >> 3}')
        elif kind == 20:                                          # group head: the symbol's elements follow
            print(f'  symbol: next {int.from_bytes(r[:4], "big")} bytes are its elements, box {floats(r[4:20])}')
        else:
            print(f'  type {kind} length {n} attr {attr:#04x}: {r.hex()}')
        o += n

for f in sys.argv[1:]: read(f)
