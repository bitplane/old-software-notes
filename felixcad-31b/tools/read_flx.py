#!/usr/bin/env python3
"""Small reader for FelixCAD 3.1b FLX 3.0 drawings: lists the simple entities. See ../format.md.
Usage: python3 -I read_flx.py FILE.flx"""
import struct, sys

NAMES = {1: 'POINT', 2: 'LINE', 3: 'CIRCLE', 4: 'ARC', 6: 'FACE2D', 7: 'TEXT', 17: 'FACE3D'}

def read(path):
    d = open(path, 'rb').read()
    if d[:2] != b'\x00\x04' or d[2:6] != b'FCAD':
        raise ValueError('not an FLX 3.0 drawing')
    i = d.find(b'TXT.FSH')
    if i < 0:
        raise ValueError('font table not found')
    p = i + 7
    while d[p] == 0:
        p += 1
    def take(fmt):
        nonlocal p
        v = struct.unpack_from('<' + fmt, d, p)
        p += struct.calcsize('<' + fmt)
        return v if len(v) > 1 else v[0]
    count = take('I')
    out = []
    for _ in range(count):
        kind, flags = take('HH')
        if kind not in NAMES:
            out.append(('unread type %d: stopping' % kind, {}))
            break
        e = {}
        if flags & 0x01: e['layer_index'] = take('H')
        if flags & 0x02: e['linetype_index'] = take('H')
        e['handle'] = take('Q')
        if flags & 0x08: e['thickness'] = take('d')
        if flags & 0x10: e['color'] = take('H')
        if kind == 1: e['at'] = take('3d')
        elif kind == 2: e['from'], e['to'] = take('3d'), take('3d')
        elif kind == 3: e['centre'], e['radius'] = take('3d'), take('d')
        elif kind == 4:
            e['centre'], e['radius'] = take('3d'), take('d')
            e['start_deg'], e['end_deg'] = take('2d')
        elif kind in (6, 17): e['corners'] = [take('3d') for _ in range(4)]
        elif kind == 7:
            e['at'], e['height'] = take('3d'), take('d')
            j = d.find(b'STANDARD', p)
            n = d.rfind(b'Test', p, j)
            if n >= 2:
                e['text'] = d[n:n + struct.unpack_from('<H', d, n - 2)[0]].decode('cp1252')
        out.append((NAMES[kind], e))
        unknown = set_bits = flags & ~0x1b
        if unknown or kind == 7:
            if unknown: out.append(('unread flag bits 0x%x: stopping' % unknown, {}))
            break
    return out

if __name__ == '__main__':
    for name, e in read(sys.argv[1]):
        print(name, e)
