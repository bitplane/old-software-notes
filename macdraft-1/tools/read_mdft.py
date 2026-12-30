#!/usr/bin/env python3
"""read_mdft.py FILE... : list the objects in MacDraft 1.2 drawings (data fork, type DRWG). See ../format.md."""
import struct
import sys

TYPES = {0x00: 'dimension label', 0x04: 'group', 0x0c: 'text', 0x14: 'rectangle', 0x18: 'round rectangle',
         0x1c: 'oval', 0x24: 'circle (radius)', 0x28: 'circle (diameter)', 0x30: 'arc', 0x38: 'line or polygon',
         0x3c: 'smoothed polygon', 0x40: 'free entry', 0x44: 'horizontal line', 0x48: 'vertical line'}
POINTS = (0x38, 0x3c, 0x40, 0x44, 0x48)
PER_FOOT = {0x09: 6144, 0x21: 192, 0x25: 96, 0x29: 48}  # scale code: stored units to a real foot


def feet(units, code):
    if code not in PER_FOOT:
        return '%d units' % units
    inches = units * 12 / PER_FOOT[code]
    return '%.4g"' % inches if code == 0x09 else '%d\' %.4g"' % divmod(inches, 12)


def records(d):
    p = 0x272
    while p + 2 <= len(d):
        n = struct.unpack_from('>H', d, p)[0]
        if not n:
            return
        if n < 24 or p + 2 + n > len(d):
            raise ValueError('bad record length %d at 0x%x' % (n, p))
        yield p, d[p + 2:p + 2 + n]
        p += 2 + n
    raise ValueError('no end mark')


def describe(r):
    kind, code = r[8] & 0x7c, r[12] & 0x7f
    out = ['%-17s' % TYPES.get(kind, 'type %02x' % kind)]
    out.append('page box (in) %s' % ' '.join('%.3f' % (v / 576) for v in struct.unpack_from('>4h', r, 16)))
    if kind == 0:
        return out
    out.append('weight %d fill %d' % ((r[8] & 3) << 2 | r[9] >> 6, (r[9] & 0x3f) << 4 | r[10] >> 4))
    for bit, at, word in ((0x80, 8, 'selected'), (0x20, 11, 'arrows'), (0x40, 11, 'dashed'), (0x80, 12, 'locked')):
        if r[at] & bit:
            out.append(word)
    angle = struct.unpack_from('>H', r, 14)[0] & 0x1ff
    if angle:
        out.append('angle %d' % angle)
    if kind in POINTS:
        n = struct.unpack_from('>H', r, 40)[0] + 1
        out.append('points ' + ', '.join('(%s, %s)' % (feet(h, code), feet(v, code))
                                         for v, h in struct.iter_unpack('>2h', r[42:42 + 4 * n])))
    elif kind in (0x14, 0x18, 0x1c):
        high, wide = struct.unpack_from('>2h', r, 36)
        out.append('size %s x %s' % (feet(wide, code), feet(high, code)))
    elif kind in (0x24, 0x28):
        size = struct.unpack_from('>h', r, 46)[0] * (2 if kind == 0x24 else 1)
        out.append('across %s' % feet(size, code))
    elif kind == 0x0c:
        n = struct.unpack_from('>H', r, 54)[0]
        out.append('size %d style %d %r' % (r[47], r[44], r[58:58 + n].decode('mac_roman')))
    return out


if __name__ == '__main__':
    for f in sys.argv[1:]:
        d = open(f, 'rb').read()
        found = list(records(d))
        print(f.rsplit('/', 1)[-1], len(d), 'bytes,', len(found), 'records')
        for p, r in found:
            print('  @%03x' % p, '  '.join(describe(r)))
