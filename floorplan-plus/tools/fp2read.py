#!/usr/bin/env python3
"""Small reader for FloorPlan Plus 2.0 .FP2 drawings (and .LIB headers) (see ../format.md).  python3 -I fp2read.py FILE..."""
import struct, sys
START = 0x7b6f                      # first object record in drawings made with the default styles
KIND = {1: 'wall', 4: 'floor', 5: 'symbol', 6: 'railing', 7: 'straight stairs', 8: 'spiral stairs', 9: 'wire/pipe',
        0x0a: 'area', 0x0b: 'line shape', 0x0c: 'text', 0x0d: 'dimension', 0xff: 'end'}

def read(path):
    b = open(path, 'rb').read()
    if b.startswith(b'FPWIN/3D Symbol Library Version 1.0\0'):   # .LIB: only the library's description is read
        return [{'type': 'symbol library', 'description': b[0x2c:].split(b'\0')[0].decode('latin1')}]
    if not b.startswith(b'FloorPlan Plus/3D Drawing File\0'):
        raise ValueError('not an FP2 drawing')
    o, level, out = START, 1, []
    while o < len(b):
        t = b[o]
        if t == 0:                  # end of this building level's list
            level += 1; o += 1; continue
        if t == 0xff:
            break
        number = struct.unpack_from('<I', b, o + 1)[0]     # 1, 2, 3... within the level
        if t == 0x0b:
            colour, style, fill, closed, n = struct.unpack_from('<BBBBH', b, o + 5)
            p = o + 19
            pts = [struct.unpack_from('<ff', b, p + 8 * i) for i in range(n)]
            out.append({'type': 'line shape', 'level': level, 'number': number, 'colour': colour, 'line': style,
                        'fill': fill, 'closed': bool(closed), 'points': pts})
            o = p + 8 * n
        else:
            out.append({'type': KIND.get(t, hex(t)), 'level': level, 'number': number, 'offset': o})
            if t == 1 and o + 213 < len(b) and b[o + 213] <= 0x0d or t == 1 and b[o + 213:o + 214] == b'\xff':
                o += 213            # a plain wall (no door or window): size seen in our files
            else:
                break               # not decoded, length unknown
    return out

for f in sys.argv[1:]:
    print(f.rsplit('/', 1)[-1])
    for r in read(f):
        if 'points' in r:
            r['points'] = ' '.join(f'({x:g},{y:g})' for x, y in r['points'][:8]) + (' ...' if len(r['points']) > 8 else '')
        print('  ', r)
