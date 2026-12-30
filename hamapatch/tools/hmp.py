#!/usr/bin/env python3
"""Reader for hamaPatch 2.9 .hmp files (patch objects: points and spline curves).
usage: python3 -I hmp.py FILE.hmp...        See ../format.md for the layout."""
import struct, sys

class R:
    def __init__(s, d): s.d, s.p = d, 0
    def take(s, n):
        if s.p + n > len(s.d): raise ValueError('file ends early at %d' % s.p)
        b = s.d[s.p:s.p+n]; s.p += n; return b
    def u8(s): return s.take(1)[0]
    def u32(s): return struct.unpack('<I', s.take(4))[0]
    def f32(s): return struct.unpack('<f', s.take(4))[0]
    def cs(s):                                   # MFC CString: u8 length (0xff: u16 follows)
        n = s.u8()
        if n == 255: n = struct.unpack('<H', s.take(2))[0]
        return s.take(n).decode('cp932', 'replace')

def read(data):
    r = R(data)
    if r.cs() != 'object_info': raise ValueError('not a hamaPatch file')
    objs = []
    for _ in range(r.u32()):
        o = dict(name=r.cs(), colour=tuple(r.take(4)[:3]))
        o['head'] = [r.u32() for _ in range(7)]   # show, export, ... (see format.md)
        o['head_byte'] = r.u8(); o['head_32'] = r.u32(); o['head_byte2'] = r.u8()
        o['points'] = []
        for _ in range(r.u32()):
            x, y, z = r.f32(), r.f32(), r.f32(); o['points'].append((x, y, z, r.u32()))
        o['curves'] = []
        for _ in range(r.u32()):
            closed, extra, n = r.u32(), r.u32(), r.u32()
            o['curves'].append(dict(closed=closed, extra=extra,
                               verts=[(r.u32(), r.f32(), r.u32()) for _ in range(n)]))
        o['uses'] = [[(r.u32(), r.u32()) for _ in range(r.u32())] for _ in range(r.u32())]
        o['at_end'] = r.p
        objs.append(o)
    return objs, r.p

def main():
    for f in sys.argv[1:]:
        data = open(f, 'rb').read()
        try:
            objs, end = read(data)
        except ValueError as e:
            print(f, 'ERROR', e); continue
        print('%s: %d bytes, %d object(s)' % (f, len(data), len(objs)))
        for o in objs:
            p = o['points']
            box = ['%g..%g' % (round(min(v[i] for v in p), 3), round(max(v[i] for v in p), 3)) for i in range(3)] if p else []
            print('  %r colour=%s points=%d curves=%d (%d closed) extent=%s' % (o['name'], o['colour'], len(p),
                  len(o['curves']), sum(c['closed'] for c in o['curves']), ' '.join(box)))
        tail = data[end:]
        print('  settings after the objects: %d bytes, next section %r' % (len(tail), tail[1:11] if tail else b''))

if __name__ == '__main__': main()
