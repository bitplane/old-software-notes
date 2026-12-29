#!/usr/bin/env python3
"""Read a Master CAD 1.00 (Atari ST) .OBJ file.  Usage: python3 -I readobj.py FILE.OBJ [-p]
Big-endian 32-bit signed: npoints, nelements; npoints * (x, y, z) in 1/2000 of a drawing unit;
nelements * (first_point, point_count, a, b, c)."""
import struct
import sys


def read(path):
    d = open(path, "rb").read()
    np, ne = struct.unpack(">2i", d[:8])
    if np < 0 or ne < 0 or 8 + np * 12 + ne * 20 > len(d):
        raise ValueError("counts do not fit the file")
    pts = [tuple(v / 2000 for v in struct.unpack_from(">3i", d, 8 + 12 * i)) for i in range(np)]
    els = [struct.unpack_from(">5i", d, 8 + 12 * np + 20 * i) for i in range(ne)]
    return pts, els, d[8 + 12 * np + 20 * ne:]


if __name__ == "__main__":
    pts, els, rest = read(sys.argv[1])
    xs, ys, zs = zip(*pts) if pts else ((0,), (0,), (0,))
    kinds = {}
    for e in els:
        kinds[(e[1], e[2:])] = kinds.get((e[1], e[2:]), 0) + 1
    print(f"{sys.argv[1].rsplit('/', 1)[-1]}: {len(pts)} points, {len(els)} elements, {len(rest)} bytes left; "
          f"x {min(xs)}..{max(xs)} y {min(ys)}..{max(ys)} z {min(zs)}..{max(zs)}")
    print("  (points per element, a b c): count ", kinds)
    if "-p" in sys.argv:
        for first, n, *abc in els:
            print(" ", first, n, abc, pts[first:first + n])
