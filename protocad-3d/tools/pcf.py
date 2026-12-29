#!/usr/bin/env python3
"""pcf.py FILE... [-s] - lists ProtoCAD 3D 2.0 drawings (.PCF), in the units the program shows. -s: the settings too"""
import sys, struct, math

def real(b):                       # Turbo Pascal 6-byte real
    if b[0] == 0: return 0.0
    m = int.from_bytes(b[1:6], 'little')
    return (-1 if m >> 39 else 1) * (1 + (m & (2**39 - 1)) / 2**39) * 2.0 ** (b[0] - 129)

def nums(b): return [v / 1000 for v in struct.unpack(f'<{len(b)//4}i', b)]
def pts(b):
    v = nums(b); assert len(v) % 3 == 0, 'not whole positions'
    return [tuple(v[i:i+3]) for i in range(0, len(v), 3)]
def show_pts(p): return ' '.join('(' + ','.join(f'{c:g}' for c in q) + ')' for q in p)

def records(d):
    assert d[:14] == b'\rPC3D DRAWING\x1a', 'not a PCF file'
    p = 14
    while p < len(d):
        t, n = struct.unpack_from('<HH', d, p)
        yield p, t, d[p+4:p+4+n]
        p += 4 + n
    assert p == len(d), 'does not end on the last byte'

UNITS = {1: 'mm', 2: 'm', 3: 'inch', 4: 'feet'}
VIEWS = {0: 'iso', 2: 'front', 3: 'right', 4: 'top', 5: 'perspective', 6: 'back', 7: 'left', 8: 'under'}
FACETS = {1: 'solid', 2: 'black', 3: 'dithered', 4: 'half tone', 5: 'wire only', 6: 'uni-side'}
EDGES = {0: 'color', 1: 'white', 2: 'black', 3: 'none'}

def setting(t, b):
    if t == 16:
        up, yaw, tilt, _, unit, dec, lx, ly, lz = struct.unpack_from('<3h3H3h', b)
        gx, gy, sx, sy = nums(b[36:52]); ox, oy, view = struct.unpack_from('<hhH', b, 52)
        return (f'up {up/10:g} yaw {yaw/10:g} tilt {tilt/10:g} unit {UNITS.get(unit, unit)} decimals {dec} '
                f'light {lx},{ly},{lz} zoom {real(b[18:24])*1000:.5g}px/unit grid {gx:g},{gy:g} snap {sx:g},{sy:g} '
                f'origin {ox},{oy} view {VIEWS.get(view, view)}')
    if t == 17:
        v = nums(b[:60])
        return f'grid {v[0:3]} snap {v[3:6]} last point {v[12:15]} lens {real(b[60:66]):g} distance {nums(b[66:70])[0]:g}'
    if t == 32:
        return 'switches ' + ' '.join(n for n, x in zip(('ortho', 'snap', '2?', 'grid', '4?', 'attach', '6?', '7?'), b) if x)
    if t == 64:
        return f'facets {FACETS.get(b[0], b[0])}, edges {EDGES.get(b[2], b[2])}, ambient {b[4]}, shaded before {b[16]}'
    if t == 80:
        view, x, y = struct.unpack_from('<Hhh', b)
        return f'view {VIEWS.get(view, view)}: origin {x},{y} zoom {real(b[6:12])*1000:.5g}'
    if t == 97:
        n = struct.unpack_from('<H', b)[0]
        return (f'layer {n} {b[3:3+b[2]].decode("cp437").rstrip()!r} rgb {struct.unpack_from("<3H", b, 15)} '
                f'visible {b[21]} protected {b[22]}')
    if t == 112:
        h, w = nums(b[3:11])
        return f'current layer {b[0]}, text height {h:g} width {w:g} factor {real(b[11:17]):g} angle {math.degrees(real(b[17:23])):g}'
    return b.hex(' ')

def obj(t, b):
    if t == 23: return f'group of {struct.unpack("<H", b)[0]}'
    if t == 25: return f'outline with holes: the next {struct.unpack("<H", b)[0]} outlines'
    if t == 26: return f'patch: the next {struct.unpack("<H", b)[0]} objects are its edges'
    s = f'layer {b[0]} '
    if t == 27:
        h, w = nums(b[13:21]); a = [math.degrees(real(b[21+6*i:27+6*i])) for i in range(3)]
        return s + (f'text at {show_pts(pts(b[1:13]))} height {h:g} width {w:g} '
                    f'turned x {a[0]:.4g} y {a[1]:.4g} z {a[2]:.4g}: {b[40:40+b[39]].decode("cp437")!r}')
    if t == 24:
        m, n = struct.unpack_from('<HH', b, 1); q = pts(b[5:]); assert len(q) == m * n, 'mesh size'
        return s + f'mesh {m} x {n}: {show_pts(q)}'
    if t == 29:
        q = pts(b[3:])
        return s + f'face from WAVE or DXF, {len(q)} corners (u16 {struct.unpack_from("<H", b, 1)[0]}): {show_pts(q)}'
    name = {1: 'line', 2: 'outline (type 2)', 4: 'bezier end, control, end', 14: 'outline (type 14)', 17: 'spline control points'}
    if t not in name: return s + f'UNKNOWN type {t}: {b.hex(" ")}'
    q = pts(b[1:])
    return s + name[t] + (' closed' if t in (2, 14) and len(q) > 1 and q[0] == q[-1] else '') + f', {len(q)}: {show_pts(q)}'

def main(args):
    for f in (a for a in args if a != '-s'):
        body = False; k = 0
        print(f'== {f}')
        for p, t, b in records(open(f, 'rb').read()):
            if t == 255 and not body: body = True; continue
            if body: k += 1; print(f'  {k} @{p} type {t}: {obj(t, b)}')
            elif '-s' in args: print(f'  @{p} record {t}: {setting(t, b)}')

if __name__ == '__main__': main(sys.argv[1:])
