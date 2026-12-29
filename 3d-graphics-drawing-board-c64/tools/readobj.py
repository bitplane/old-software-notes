#!/usr/bin/env python3
"""Read a 3D Graphics Drawing Board (C64, Novotrade 1985) object file, copied off the disk as a SEQ file.
Usage: readobj.py FILE.seq ... [--svg]   (--svg writes FILE.svg, the front view)"""
import struct, sys

def read(data):
    pos = 0
    def block():
        nonlocal pos
        n, = struct.unpack_from('<H', data, pos)
        b = data[pos + 2:pos + 2 + n]
        assert len(b) == n, 'file is truncated'
        pos += 2 + n
        return b
    lb, pb, tb = block(), block(), block()
    assert pos == len(data) or not tb, 'bytes left over'   # a subpart file ends: empty block, one byte $2F
    assert len(lb) % 2 == 0 and len(pb) % 6 == 0 and len(tb) % 4 == 0
    lines = [(lb[i], lb[i + 1]) for i in range(0, len(lb), 2)]
    points = [tuple(v / 16 for v in struct.unpack_from('<3h', pb, i)) for i in range(0, len(pb), 6)]
    ends = [struct.unpack_from('<2H', tb, i) for i in range(0, len(tb), 4)]
    assert all(a < len(points) and b < len(points) for a, b in lines)
    # subpart k is points[p0:p1] and lines[l0:l1]; the table holds byte offsets
    subparts = [((a[0] // 6, b[0] // 6), (a[1] // 2, b[1] // 2)) for a, b in zip(ends, ends[1:])]
    return points, lines, subparts

def svg(points, lines):
    xs = [p[0] for p in points] or [0]; ys = [p[1] for p in points] or [0]
    out = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="%g %g %g %g">' %
           (min(xs) - 5, min(ys) - 5, max(xs) - min(xs) + 10, max(ys) - min(ys) + 10)]
    for a, b in lines:   # file y grows downwards, as in SVG
        out.append('<line x1="%g" y1="%g" x2="%g" y2="%g" stroke="black" stroke-width="0.5"/>' %
                   (points[a][:2] + points[b][:2]))
    return '\n'.join(out) + '\n</svg>\n'

if __name__ == '__main__':
    for name in [a for a in sys.argv[1:] if a != '--svg']:
        points, lines, subparts = read(open(name, 'rb').read())
        print('%s: %d points, %d lines, %d subparts' % (name, len(points), len(lines), len(subparts)))
        print('  points (x, y down, z):', ' '.join('(%g,%g,%g)' % p for p in points))
        print('  lines:', ' '.join('%d-%d' % l for l in lines))
        print('  subparts (point range, line range):', subparts)
        if '--svg' in sys.argv:
            open(name.rsplit('.', 1)[0] + '.svg', 'w').write(svg(points, lines))
