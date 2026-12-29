#!/usr/bin/env python3
"""readsculpt.py FILE... : lists Cyber Sculpt 1.0 templates (.TMP) and .PTH paths and .CS1 cross-section definitions (see ../format.md).
3D models (.3D2) are read by read3d2.py in the Cyber Studio notes."""
import struct, sys

def template(d):
    n = struct.unpack('>H', d[:2])[0]
    if len(d) != 2 + 6 * n:
        raise ValueError('size is not 2 + 6 x points')
    x, y, end = (struct.unpack('>%dh' % n, d[2 + 2 * n * k:2 + 2 * n * (k + 1)]) for k in range(3))
    chains, cur = [], []
    for i in range(n):
        cur.append((x[i], y[i]))
        if end[i]:
            chains.append(cur)
            cur = []
    if cur:
        chains.append(cur)
    return chains

def path3d(d):
    """.PTH: count, then five s16 arrays of that length: x, y, z, a flag (0 or 11), a value (180 in all seen)."""
    n = struct.unpack('>H', d[:2])[0]
    if len(d) != 2 + 10 * n:
        raise ValueError('size is not 2 + 10 x points')
    cols = [struct.unpack('>%dh' % n, d[2 + 2 * n * k:2 + 2 * n * (k + 1)]) for k in range(5)]
    return list(zip(*cols))

def sections(d):
    """.CS1: six header words, then per section: n, x[n], y[n], end[n], key[n], position, two zero words."""
    w = struct.unpack('>%dh' % (len(d) // 2), d)
    count, header, i, out = w[0], w[:6], 6, []
    for _ in range(count):
        n = w[i]
        x, y, end, key = (w[i + 1 + n * k:i + 1 + n * (k + 1)] for k in range(4))
        pos, a, b = w[i + 1 + 4 * n:i + 4 + 4 * n]
        out.append((pos, list(zip(x, y)), end, key, (a, b)))
        i += 4 + 4 * n
    if i != len(w) or len(d) % 2:
        raise ValueError('bytes left over')
    return header, out

for path in sys.argv[1:]:
    d = open(path, 'rb').read()
    if path.upper().endswith('.TMP'):
        ch = template(d)
        print(path, len(d), 'bytes,', len(ch), 'polygon(s)')
        for c in ch:
            print('   polygon', c)
    elif path.upper().endswith('.PTH'):
        pts = path3d(d)
        print(path, len(d), 'bytes,', len(pts), 'points')
        for x, y, z, flag, value in pts:
            print('   x %6d  y %6d  z %6d   flag %d  value %d' % (x, y, z, flag, value))
    elif path.upper().endswith('.CS1'):
        h, secs = sections(d)
        print(path, len(d), 'bytes,', h[0], 'section(s), cap flags', h[1], h[2], 'length', h[3], 'other', h[4], h[5])
        for pos, pts, end, key, rest in secs:
            print('   at', pos, 'points', pts, 'ends', end, 'keys', key, 'rest', rest)
    else:
        print(path, len(d), 'bytes:', struct.unpack('>%dh' % (len(d) // 2), d))
