#!/usr/bin/env python3
"""Read drawings of Spectrum C.A.D. (G. Leusch / Profisoft, ZX Spectrum, 1984)
from .tzx or .tap tape files (CODE block, start 32976).

usage: spectrum_cad.py FILE...
"""
import struct, sys

START = 32976


def tape_blocks(d):
    """Yield the data of standard-speed blocks (flag byte .. checksum)."""
    if d[:7] == b'ZXTape!':
        p = 10
        while p < len(d):
            t = d[p]; p += 1
            if t == 0x10:
                n = struct.unpack_from('<H', d, p + 2)[0]
                yield d[p + 4:p + 4 + n]; p += 4 + n
            elif t == 0x30:
                p += 1 + d[p]
            elif t == 0x32:
                p += 2 + struct.unpack_from('<H', d, p)[0]
            elif t == 0x20:
                p += 2
            else:
                raise ValueError('TZX block %#x not handled' % t)
    else:
        p = 0
        while p + 2 <= len(d):
            n = struct.unpack_from('<H', d, p)[0]
            yield d[p + 2:p + 2 + n]; p += 2 + n


def files(d):
    """Yield (name, start, data) for every CODE file on the tape."""
    head = None
    for b in tape_blocks(d):
        if len(b) == 19 and b[0] == 0:
            head = b
        elif head is not None and b[:1] == b'\xff':
            if head[1] == 3:
                yield head[2:12].decode('latin1').rstrip(), struct.unpack_from('<H', head, 14)[0], b[1:-1]
            head = None


def drawing(data, start=START):
    """Decode one drawing: points are (x = right, y = up, z = deep), 0..255."""
    ptr = struct.unpack_from('<8H', data, 0)
    _, npoints, nedges, _ = struct.unpack_from('<4H', data, 16)
    off = [p - start for p in ptr]
    edges = [struct.unpack_from('<2H', data, off[1] + 4 * i) for i in range(nedges)]
    points = [tuple(data[off[2] + 3 * i:off[2] + 3 * i + 3]) for i in range(npoints)]
    other = {i: data[off[i]:off[i + 1]].hex() for i in (0, 3, 4, 5, 6)}
    return points, edges, other


if __name__ == '__main__':
    for path in sys.argv[1:]:
        for name, start, data in files(open(path, 'rb').read()):
            if start != START:
                continue
            points, edges, other = drawing(data)
            print('%s: "%s", %d bytes, %d points, %d edges' % (path.split('/')[-1], name, len(data), len(points), len(edges)))
            for i, p in enumerate(points, 1):
                print('  point %d %s' % (i, p))
            print('  edges', ' '.join('%d-%d' % e for e in edges))
            print('  other sections', other)
