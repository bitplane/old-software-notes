#!/usr/bin/env python3
"""Read a Vectoria 3D drawing (NAME.DT1 + NAME.DT2): read_vectoria.py NAME [NAME...]

read(name) returns {'objects': {number: {'points', 'edges', 'angle_h', 'angle_v'}}, 'scene': {number: (x, y)}}.
Edges are pairs of indices into that object's own points. See ../format.md."""
import struct, sys


def items(path, size):
    d = open(path, 'rb').read()
    n, got = struct.unpack_from('<HH', d)
    if got != size or 4 + n * size > len(d):
        raise ValueError('%s: not a Vectoria file' % path)
    return [d[4 + size * i:4 + size * (i + 1)] for i in range(n)]


def real48(b):
    """Turbo Pascal 6-byte real: exponent byte (bias 129), 39-bit mantissa, sign bit on top."""
    if not b[0]:
        return 0.0
    m = int.from_bytes(b[1:], 'little')
    v = ((m | 1 << 39) / (1 << 39)) * 2.0 ** (b[0] - 129)
    return -v if m >> 39 else v


def read(name):
    ints = [struct.unpack('<h', x)[0] for x in items(name + '.DT1', 2)]
    reals = [real48(x) for x in items(name + '.DT2', 6)]
    total_points, total_edges = ints[0], ints[1]
    if len(ints) != 244 + 2 * total_edges or len(reals) != 3 * total_points:
        raise ValueError(name + ': counts do not agree')
    points = [tuple(reals[i:i + 3]) for i in range(0, len(reals), 3)]
    pairs = [(ints[164 + 2 * i], ints[165 + 2 * i]) for i in range(total_edges)]
    objects, p, e = {}, 0, 0
    for k in range(1, 41):
        np_, ne, h, v = ints[4 * k:4 * k + 4]
        if np_ or ne:
            objects[k] = {'points': points[p:p + np_], 'edges': pairs[e:e + ne], 'angle_h': h, 'angle_v': v}
        p, e = p + np_, e + ne
    if (p, e) != (total_points, total_edges):
        raise ValueError(name + ': object records do not add up')
    tail = ints[164 + 2 * total_edges:]
    scene = {k + 1: (tail[2 * k], tail[2 * k + 1]) for k in range(40) if tail[2 * k] or tail[2 * k + 1]}
    return {'objects': objects, 'scene': scene}


if __name__ == '__main__':
    for name in sys.argv[1:]:
        d = read(name)
        print(name)
        for k, o in d['objects'].items():
            print(' object %d: view angles %d, %d; %d points, %d edges' % (k, o['angle_h'], o['angle_v'], len(o['points']), len(o['edges'])))
            print('  points:', [tuple(round(c, 4) for c in q) for q in o['points']])
            print('  edges:', o['edges'])
        if d['scene']:
            print(' placed in the scene at:', d['scene'])
