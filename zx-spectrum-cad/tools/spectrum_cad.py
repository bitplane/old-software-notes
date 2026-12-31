#!/usr/bin/env python3
"""Read drawings of Spectrum C.A.D. (G. Leusch / Profisoft, ZX Spectrum, 1984)
from .tzx or .tap tape files or .mdr Microdrive cartridges (CODE, start 32976).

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


def mdr_files(d):
    """Yield (name, start, data) for every CODE file on a Microdrive cartridge (.mdr:
    254 sectors of 543 bytes, then one write-protect byte)."""
    recs = {}
    for p in range(0, len(d) - 542, 543):
        flag, num, length = d[p + 15], d[p + 16], struct.unpack_from('<H', d, p + 17)[0]
        name = d[p + 19:p + 29].decode('latin1').rstrip()
        if flag & 4 and 0 < length <= 512:
            recs.setdefault(name, {})[num] = d[p + 30:p + 30 + length]
    for name, r in recs.items():
        b = b''.join(r[i] for i in sorted(r))
        # 9-byte file header: type (3 = CODE), length, start address, ...
        if b[0] == 3:
            n, start = struct.unpack_from('<2H', b, 1)
            yield name, start, b[9:9 + n]


def drawing(data, start=START):
    """Decode one drawing: points are (x = right, y = up, z = deep), 0..255."""
    ptr = struct.unpack_from('<8H', data, 0)
    _, npoints, nedges, _ = struct.unpack_from('<4H', data, 16)
    off = [p - start for p in ptr]
    edges = [struct.unpack_from('<2H', data, off[1] + 4 * i) for i in range(nedges)]
    points = [tuple(data[off[2] + 3 * i:off[2] + 3 * i + 3]) for i in range(npoints)]
    # sections 0 and 3-7 are one byte each; 0 and 3-6 are returned here. They, and the
    # spare byte after the lines and after the points, are stale memory: ignore them.
    other = {i: data[off[i]:off[i + 1]].hex() for i in (0, 3, 4, 5, 6)}
    return points, edges, other


if __name__ == '__main__':
    for path in sys.argv[1:]:
        read = mdr_files if path.lower().endswith('.mdr') else files
        for name, start, data in read(open(path, 'rb').read()):
            if start != START:
                continue
            points, edges, other = drawing(data)
            print('%s: "%s", %d bytes, %d points, %d edges' % (path.split('/')[-1], name, len(data), len(points), len(edges)))
            for i, p in enumerate(points, 1):
                print('  point %d %s' % (i, p))
            print('  edges', ' '.join('%d-%d' % e for e in edges))
            print('  other sections', other)
