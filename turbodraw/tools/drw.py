#!/usr/bin/env python3
"""Reader for TurboDraw .DRW files: python3 -I drw.py FILE... [-v]. Layout: see ../format.md."""
import math, struct, sys

SIZES = "A B C D E W A' B' C' D' E' W' W2 W3 W4 W2' W3' W4'".split()

NPTS = {1: 2, 2: 2, 3: 3, 6: 1, 7: 1, 8: 2, 11: 1, 13: 2}    # points used by each type

def read(path):
    d = open(path, 'rb').read()
    head = struct.unpack('<8H', d[:16])
    recs = []
    for o in range(16, len(d) - 15, 16):
        nxt, typ, sty = struct.unpack('<HBB', d[o:o+4])
        recs.append((nxt, typ, sty, d[o+4:o+16]))
    return head, recs

def elements(recs):
    """Yield (type, style, points or text). Continuation records (type 0) belong to the one before."""
    group = []
    for r in recs:
        if r[1] == 0 and group:
            group.append(r)
        else:
            if group: yield decode(group)
            group = [r]
    if group: yield decode(group)

def decode(group):
    nxt, typ, sty, data = group[0]
    if typ == 10:                                        # text: x, y, then characters
        x, y = struct.unpack('<2H', data[:4])
        s = data[4:] + b''.join(r[3] for r in group[1:])
        return typ, sty, [(x, y)], s.split(b'\0')[0].decode('cp437').replace('\r', '\\r')
    raw = data + b''.join(r[3] for r in group[1:])
    w = struct.unpack('<%dH' % (len(raw) // 2), raw)
    pts = [(w[i], w[i+1]) for i in range(0, len(w) - 1, 2)]
    note = None
    if typ == 13:                                        # arc: start, end, signed sweep code
        s = w[4] - 65536 if w[4] > 32767 else w[4]
        note = 'sweep %.1f deg %s' % (4 * math.degrees(math.atan(abs(s) / 796)), 'cw' if s < 0 else 'ccw')
    return typ, sty, pts[:NPTS.get(typ, len(pts))], note    # the other words are leftover memory

def style(s):
    return 'font/line %d colour %d' % (s & 7, s >> 3 & 7)

if __name__ == '__main__':
    verbose = '-v' in sys.argv
    for path in [a for a in sys.argv[1:] if a != '-v']:
        head, recs = read(path)
        els = list(elements(recs))
        count = {}
        for e in els: count[e[0]] = count.get(e[0], 0) + 1
        size = head[2]
        print(path.split('/')[-1], 'sheet', SIZES[size] if size < len(SIZES) else size, 'records', len(recs), 'types', count)
        if verbose:
            for typ, sty, pts, text in els:
                while typ == 4 and len(pts) > 1 and pts[-1] == (0, 0): pts = pts[:-1]
                print('  type %2d %02x [%s]' % (typ, sty, style(sty)), pts, '' if text is None else text if typ == 13 else repr(text))
