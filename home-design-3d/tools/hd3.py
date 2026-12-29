#!/usr/bin/env python3
"""Partial reader for Home Design 3D 2.0 .HD3 files.  Usage: python3 -I hd3.py FILE.HD3
Finds objects by their record pattern; see ../format.md for what is known and what is guessed."""
import sys, struct

MAGIC = b'Home Design 3D Document\n\rVersion 2.0\x1a'
KIND = {2301: 'floor', 2302: 'wall', 2303: 'roof', 2304: 'dimension', 2305: 'text'}

def read(data):
    if not data.startswith(MAGIC):
        raise ValueError('not a Home Design 3D 2.0 document')
    u = lambda f, p: struct.unpack_from('<' + f, data, p)
    starts = []
    for p in range(len(MAGIC), len(data) - 18):
        t, ln, x0, y0, x1, y1, n, child = u('HI4hHH', p)
        if 2300 <= t <= 2320 and child == 2001 and 0 < n < 16:
            starts.append((p, t, (x0, y0, x1, y1), n))
    out = []
    for i, (p, t, box, n) in enumerate(starts):
        end = starts[i + 1][0] if i + 1 < len(starts) else len(data)
        o = dict(at=p, type=t, kind=KIND.get(t, '?'), box=box, children=n)
        q = data.find(b'\xea\x03', p + 16, end)          # point array of the outline
        if q >= 0:
            count = u('H', q + 6)[0]
            if q + 8 + 4 * count <= end:
                o['points'] = [u('2h', q + 8 + 4 * k) for k in range(count)]
                r = q + 8 + 4 * count                     # attributes follow the points
                rgb = lambda a: '#%02x%02x%02x' % tuple(data[a:a + 3])
                if o['kind'] == 'floor' and r + 8 <= end:
                    o['elevation'], o['height'] = u('2H', r); o['color'] = rgb(r + 4)
                elif o['kind'] == 'wall' and r + 14 <= end:
                    o['walltype'], o['thickness'], o['elevation'], o['height'], o['opening'] = u('5H', r)
                    o['color'] = rgb(r + 10)
                elif o['kind'] == 'roof' and r + 12 <= end:
                    o['rooftype'], o['pitch'], o['elevation'], o['height'] = u('4H', r)
                    o['color'] = rgb(r + 8)
        f = data.find(b'Times New Roman', p, end)
        if f >= 0:
            o['font'] = 'Times New Roman'
        out.append(o)
    return out

if __name__ == '__main__':
    objs = read(open(sys.argv[1], 'rb').read())
    for o in objs:
        print(o.pop('at'), o.pop('type'), o.pop('kind'), ' '.join(f'{k}={v}' for k, v in o.items()))
    print(len(objs), 'objects')
