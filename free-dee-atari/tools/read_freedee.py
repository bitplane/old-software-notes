#!/usr/bin/env python3
"""Reads Free_Dee files: read_freedee.py FILE...
.ASC / .DEE  the model: points (x, depth, height, flag)
.CML         command list: repeat count, then one GEM key code per keystroke
.GEM         the Metafile export (GEM VDI metafile): the drawing window as polylines"""
import struct, sys
def read(path):
    data = open(path, 'rb').read()
    if path.upper().endswith('.DEE'):
        if len(data) % 26: raise ValueError(path + ': size is not a multiple of 26')
        return [struct.unpack_from('>dddh', data, o) for o in range(0, len(data), 26)]
    pts = []
    for line in data.decode('latin-1').splitlines():
        f = line.split()[:4]          # words after the four numbers are comments (eg.asc)
        if len(f) == 4: pts.append((float(f[0]), float(f[1]), float(f[2]), int(f[3])))
    return pts
def read_cml(path):
    data = open(path, 'rb').read()
    words = struct.unpack('>%dH' % (len(data) // 2), data[:len(data) // 2 * 2])
    return words[0], list(words[1:])
def read_gem(path):
    """Returns (header words, polylines). Little-endian words. Header: FFFF, its length, version... Then records
    opcode, number of points, number of integers, sub-opcode, points, integers, ending with FFFF. Opcode 6 is a polyline.
    x and y are 16-bit and wrap round for points far outside the window."""
    data = open(path, 'rb').read()
    w = struct.unpack('<%dh' % (len(data) // 2), data[:len(data) // 2 * 2])
    if w[0] != -1: raise ValueError(path + ': not a GEM metafile')
    i, lines = w[1], []
    while i + 4 <= len(w) and w[i] != -1:
        op, np, ni = w[i], w[i + 1], w[i + 2]
        i += 4
        if op == 6: lines.append([(w[i + 2 * k], w[i + 2 * k + 1]) for k in range(np)])
        i += 2 * np + ni
    return list(w[:w[1]]), lines
if __name__ == '__main__':
    for p in sys.argv[1:]:
        if p.upper().endswith('.CML'):
            n, keys = read_cml(p)
            print(p, 'repeat', n, 'keys', ' '.join('%04X' % k for k in keys))
        elif p.upper().endswith('.GEM'):
            head, lines = read_gem(p)
            print(p, len(lines), 'polylines,', sum(len(l) > 1 for l in lines), 'with two or more points; window', head[6], head[7])
        else:
            pts = read(p)
            lines = sum(1 for q in pts[1:] if q[3])
            rng = [(min(q[i] for q in pts), max(q[i] for q in pts)) for i in range(3)] if pts else []
            print(p, len(pts), 'points', lines, 'lines', ' '.join('%s %g..%g' % (n, a, b) for n, (a, b) in zip(('x', 'depth', 'height'), rng)))
