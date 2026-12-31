#!/usr/bin/env python3
"""read_mdft.py FILE... : list the objects in MacDraft 1.2 drawings (data fork, type DRWG). See ../format.md."""
import math
import struct
import sys

TYPES = {0x00: 'dimension label', 0x04: 'group', 0x0c: 'text', 0x14: 'rectangle', 0x18: 'round rectangle', 0x1c: 'oval',
         0x24: 'circle (radius)', 0x28: 'circle (diameter)', 0x30: 'arc', 0x34: 'arc (3 points)', 0x38: 'line or polygon',
         0x3c: 'smoothed polygon', 0x40: 'free entry', 0x44: 'horizontal line', 0x48: 'vertical line'}
POINTS = (0x38, 0x3c, 0x40, 0x44, 0x48)
STYLES = (1, 'bold'), (2, 'italic'), (4, 'underline'), (8, 'hollow'), (16, 'shadow')
PENS = 1, 2, 3, 4, 6, 8, 12, 16  # width of weight 1 to 8 in 1/72 inch of paper
# scale code: (stored units to one real unit, that unit, name)
SCALES = {0x05: (1024, 'in', '2X'), 0x09: (512, 'in', '1 to 1'), 0x0d: (256, 'in', '1 to 2'), 0x11: (128, 'in', '3"=1\''),
          0x15: (768, 'ft', '1 1/2"=1\''), 0x19: (384, 'ft', '1"=1\''), 0x1d: (384, 'ft', '3/4"=1\''), 0x21: (192, 'ft', '1/2"=1\''),
          0x25: (96, 'ft', '1/4"=1\''), 0x29: (48, 'ft', '1/8"=1\''), 0x2d: (48, 'ft', '1"=10\''), 0x31: (24, 'ft', '1"=20\''),
          0x35: (12, 'ft', '1"=30\''), 0x39: (12, 'ft', '1"=40\''), 0x3d: (12, 'ft', '1"=50\''), 0x41: (6, 'ft', '1"=100\''),
          0x45: (5120, 'in', '10X'), 0x49: (2048, 'in', '4X'), 0x07: (40, 'mm', '2:1'), 0x37: (200, 'mm', '10:1'), 0x3b: (80, 'mm', '4:1')}
for i, n in enumerate((1000, 500, 200, 100, 50, 40, 20, 20, 10, 5, 5, 2, 1, 1, 1, .5, 5000, 2000)):     # sizes shown in decimal inches
    SCALES[4 + 4 * i] = n, 'in', SCALES[5 + 4 * i][2]
for i, n in enumerate((10000, 5000, 1000, 1000, 500, 500, 200, 200, 100, 50, 50, 20, 10, 10, 10, 5, 50000, 20000)):     # decimal feet
    SCALES[6 + 4 * i] = n, 'dft', SCALES[5 + 4 * i][2]
for i, n in enumerate((1, 2, 5, 10, 20, 50, 100, 200, 500, 1000, 2000)):
    SCALES[0x0b + 4 * i] = 20 / n, 'mm', '1:%d' % n


def records(d, p=0x272, deep=0):
    """Yield (offset, depth, record). A group's members follow it and end with a zero length, as the drawing does."""
    while p + 2 <= len(d):
        n = struct.unpack_from('>H', d, p)[0]
        if not n:
            if not deep:
                return
            deep -= 1
            p += 2
            continue
        if n < 24 or p + 2 + n > len(d):
            raise ValueError('bad record length %d at 0x%x' % (n, p))
        r = d[p + 2:p + 2 + n]
        yield p, deep, r
        p += 2 + n
        deep += r[8] & 0x7c == 4
    raise ValueError('no end mark')


def patterns(d):
    """Yield (fill number, old, new) of the fills changed with Edit Pattern. They follow the objects."""
    p = 0x272
    for p, _, r in records(d):
        p += 2 + len(r)
    while d[p:p + 2] == b'\0\0':
        p += 2                          # ends of groups and of the drawing
        if d[p:p + 2] != b'\0\x1e':
            return
        while d[p:p + 2] == b'\0\x1e':
            r = d[p + 2:p + 32]
            yield struct.unpack_from('>H', r, 4)[0], r[14:22], r[22:30]
            p += 32
        return


def real(units, code):
    if code not in SCALES:
        return '%du' % units
    per, unit, _ = SCALES[code]
    v = units / per
    if unit == 'ft':
        s = '-' if v < 0 else ''
        return s + '%d\' %.4g"' % divmod(round(abs(v) * 12, 6), 12)
    return '%.6g%s' % (v, {'in': '"', 'dft': "'"}.get(unit, unit))


def describe(r):
    kind, code, base = r[8] & 0x7c, r[12] & 0x7f, r[13]  # code of the sizes, code of the position
    out = [TYPES.get(kind, 'type %02x' % kind), 'page box (in) ' + ' '.join('%.3f' % (v / 576) for v in struct.unpack_from('>4h', r, 16))]
    if kind == 0:
        return out
    u = lambda v: real(v, code)
    pair = lambda v, h: '(%s, %s)' % (u(h), u(v))      # stored vertical first, shown as across, down
    out.append(SCALES[code][2] if code in SCALES else 'scale code %02x' % code)
    # numbers of the Line menu (1 thinnest solid, 8 heaviest) and of the Fill menu (row * 4 + column, from 0: 0 none, 4 white, 32 black)
    weight, ink, fill = (r[8] & 3) * 2 + (r[9] >> 7) + 1, (r[9] & 0x7f) >> 1, (r[9] & 1) << 5 | r[10] >> 3
    out.append('weight %d ink %d fill %d' % (weight, ink, fill))
    if weight > 1 and r[10] & 6 != 2:
        out.append('line ' + {0: 'inside', 4: 'outside'}.get(r[10] & 6, '?'))
    for bit, at, word in ((0x80, 8, 'selected'), (0x08, 11, 'arrow at end'), (0x10, 11, 'arrow at start'), (0x20, 11, 'dimension'),
                          (0x40, 11, 'dashed'), (0x80, 12, 'locked'), (0x40, 14, 'moved'), (0x02, 14, 'mirrored')):
        if r[at] & bit:
            out.append(word)
    angle = struct.unpack_from('>H', r, 14)[0] & 0x1ff
    if angle:
        out.append('turned %d clockwise' % angle)
    v0, h0 = struct.unpack_from('>2h', r, 24)
    if base != code and base in SCALES and code in SCALES:  # after Convert Units: the position is still in the old units
        out.append('position in ' + SCALES[base][2] + ' units')
        mm = {'in': 25.4, 'ft': 304.8, 'dft': 304.8, 'mm': 1}
        a, b = SCALES[base], SCALES[code]
        k = b[0] / mm[b[1]] / a[0] * mm[a[1]]
        v0, h0 = v0 * k, h0 * k
    top, left, bottom, right = struct.unpack_from('>4h', r, 32)
    high, wide = bottom - top, right - left
    if kind in POINTS:
        n = struct.unpack_from('>H', r, 40)[0] + 1
        pts = [(v0 + v, h0 + h) for v, h in struct.iter_unpack('>2h', r[42:42 + 4 * n])]
        out.append('points ' + ', '.join(pair(*p) for p in pts))
        return out
    if kind == 0x0c:
        style, font, size = r[44], r[46], r[47]
        n = struct.unpack_from('>h', r, 54)[0]
        if n < 0:
            out.append('unscaled')      # Edit > Unscale Text: the count is stored negative
            n = -n
        out += ['at ' + pair(v0, h0), 'font %d size %d' % (font, size)] + [w for b, w in STYLES if style & b]
        out += [w for w in ({1: 'centred', 255: 'right'}.get(r[48]), {1: '1-1/2 spaced', 2: 'double spaced'}.get(r[50]),
                            {1: 'UPPERCASE', 2: 'lowercase', 3: 'Title'}.get(r[51])) if w]
        out.append(repr(r[58:58 + n].decode('mac_roman')))
        return out
    if kind in (0x24, 0x28, 0x30, 0x34):
        out.append('centre %s radius %s' % (pair(v0 + (top + bottom) / 2, h0 + (left + right) / 2), u(high / 2)))
        if kind >= 0x30:
            start, sweep = struct.unpack_from('>2h', r, 40)
            out.append('from %d sweep %d (degrees clockwise from the top)' % (start, sweep))
        return out
    out.append('at %s size %s x %s' % (pair(v0 + top, h0 + left), u(wide), u(high)))
    if kind == 0x18:
        out.append('corner radius %s' % u(struct.unpack_from('>h', r, 40)[0] / 2))
    return out


def corners(r):
    """Reference point, middle of the shape's own box, and its points (or the four corners of the box) as stored, down before across."""
    top, left, bottom, right = struct.unpack_from('>4h', r, 32)
    pts = [(top, left), (top, right), (bottom, right), (bottom, left)]
    if r[8] & 0x7c in POINTS:
        n = struct.unpack_from('>H', r, 40)[0] + 1
        pts = list(struct.iter_unpack('>2h', r[42:42 + 4 * n]))
    vs, hs = zip(*pts)
    return struct.unpack_from('>2h', r, 24), ((min(vs) + max(vs)) / 2, (min(hs) + max(hs)) / 2), pts


def place(r, pts):
    """Mirror, turn and move points the way object or group r does. For a shape in groups: its own record, then each group outwards."""
    (v0, h0), (cv, ch), _ = corners(r)
    word = struct.unpack_from('>H', r, 14)[0]
    a = math.radians(word & 0x1ff)
    out = []
    for v, h in pts:
        v, h = v - cv, (ch - h if word & 0x200 else h - ch)
        out.append((v * math.cos(a) + h * math.sin(a) + cv + v0, h * math.cos(a) - v * math.sin(a) + ch + h0))
    return out


if __name__ == '__main__':
    for f in sys.argv[1:]:
        d = open(f, 'rb').read()
        found = list(records(d))
        print(f.rsplit('/', 1)[-1], len(d), 'bytes,', len(found), 'records')
        groups = []
        for p, deep, r in found:
            groups = groups[:deep]
            line = '  '.join(describe(r))
            if r[8] & 0x7c and (deep or r[14] & 3 or r[15]):
                pts = place(r, corners(r)[2])
                for g in reversed(groups):
                    pts = place(g, pts)
                line += '  ends up at ' + ', '.join('(%s, %s)' % (real(h, r[12] & 0x7f), real(v, r[12] & 0x7f)) for v, h in pts)
            print('  @%03x' % p, '  ' * deep + line)
            if r[8] & 0x7c == 4:
                groups.append(r)
        for n, old, new in patterns(d):
            print('  fill %d changed from %s to %s' % (n, old.hex(), new.hex()))
