#!/usr/bin/env python3
"""Reader for FloorPlan Plus 2.0 .FP2 drawings (and .LIB headers); layouts in ../format.md.  python3 -I fp2read.py FILE..."""
import struct, sys
START = 0x7b6f          # first object record, with the default style tables
KIND = {1: 'wall', 2: 'door', 3: 'window', 4: 'floor', 5: 'symbol', 6: 'railing', 7: 'straight stairs', 8: 'spiral stairs',
        9: 'wire/pipe', 0x0a: 'area', 0x0b: 'line shape', 0x0c: 'text', 0x0d: 'dimension'}
EMBEDDED = {4: 139, 6: 151, 9: 129, 0x0a: 130}      # header length before the embedded shape
NAME_AT = {4: 0x0d, 6: 0x19, 9: 3, 0x0a: 4}         # style name inside that header

def f(b, o): return struct.unpack_from('<f', b, o)[0]
def u32(b, o): return struct.unpack_from('<I', b, o)[0]
def u16(b, o): return struct.unpack_from('<H', b, o)[0]
def pts(b, o, n): return [(f(b, o + 8 * i), f(b, o + 8 * i + 4)) for i in range(n)]
def text(b, o, n): return b[o:o + n].split(b'\0')[0].decode('cp1252', 'replace')

def shape(b, o):
    """type byte, u32 number, colour, fill, line, closed, u16 count, 8 bytes of leftovers, points"""
    n = u16(b, o + 9)
    return {'number': u32(b, o + 1), 'colour': b[o + 5], 'fill': b[o + 6], 'line': b[o + 7], 'closed': bool(b[o + 8]),
            'points': pts(b, o + 19, n)}, o + 19 + 8 * n

def record(b, o):
    t = b[o]
    if t == 0x0b:
        r, end = shape(b, o)
    elif t == 1:
        r = {'number': u32(b, o + 1), 'colour': b[o + 5], 'line': b[o + 6], 'fill': b[o + 8], 'thickness': f(b, o + 9),
             'height': f(b, o + 14), 'style': text(b, o + 0x16, 42), 'part': text(b, o + 0x40, 42),
             'category': text(b, o + 0x6a, 50), 'ends': pts(b, o + 0x9c, 2), 'face1': pts(b, o + 0xac, 2),
             'face2': pts(b, o + 0xbc, 2), 'length': f(b, o + 0xcc)}
        end = o + 213
    elif t in (2, 3):                               # door, window: follows the wall it is in
        count = u16(b, o + 290)
        r = {'number': u32(b, o + 1), 'along': f(b, o + 5), 'wall': u32(b, o + 9), 'colour': b[o + 56], 'line': b[o + 58],
             'fill': b[o + 59], 'width': f(b, o + 60), 'height': f(b, o + 64), 'sill': f(b, o + 68),
             'name': text(b, o + 79, 42), 'part': text(b, o + 121, 42)}
        end = o + 623
        r['parts'] = []
        for _ in range(count):
            s, end = shape(b, end); r['parts'].append(s)
    elif t == 5:
        r = {'number': u32(b, o + 1), 'corners': pts(b, o + 7, 3), 'colour': b[o + 31], 'line': b[o + 33],
             'fill': b[o + 34], 'width': f(b, o + 35), 'depth': f(b, o + 39), 'name': text(b, o + 0x34, 42),
             'part': text(b, o + 0x5e, 42), 'category': text(b, o + 0x88, 42)}
        end = o + 338
        r['parts'] = []
        for _ in range(u16(b, o + 5)):
            s, end = shape(b, end); r['parts'].append(s)
    elif t in EMBEDDED:
        h = o + EMBEDDED[t]
        if b[h] != t:
            raise ValueError(f'no embedded shape at {h:#x}')
        r, end = shape(b, h)
        r['style'] = text(b, o + NAME_AT[t], 36)
    elif t == 0x0c:
        r = {'number': u32(b, o + 1), 'text': text(b, o + 5, 255), 'font': text(b, o + 0x104, 32), 'colour': b[o + 0x124],
             'italic': bool(b[o + 0x125]), 'bold': bool(b[o + 0x126]), 'underline': bool(b[o + 0x127]),
             'size': f(b, o + 0x128), 'at': pts(b, o + 0x12d, 1)[0], 'angle': f(b, o + 0x135)}
        end = o + 313
    elif t == 7:
        r = {'number': b[o + 1], 'style': text(b, o + 2, 42), 'width': f(b, o + 0x80), 'rise': f(b, o + 0x84),
             'run': f(b, o + 0x88), 'steps': b[o + 0x8c], 'at': pts(b, o + 0x12d, 1)[0], 'angle': f(b, o + 0x135)}
        end = o + 313
    elif t == 8:
        r = {'number': b[o + 1], 'pole height': f(b, o + 0x80), 'pole diameter': f(b, o + 0x84), 'height': f(b, o + 0x88),
             'diameter': f(b, o + 0x8c), 'start angle': f(b, o + 0x9c), 'end angle': f(b, o + 0xa0),
             'at': pts(b, o + 0x13f, 1)[0]}
        end = o + 333
    elif t == 0x0d:
        r = {'number': b[o + 1], 'points': pts(b, o + 2, 2), 'size': f(b, o + 25)}
        end = o + 30
    else:
        raise ValueError(f'unknown record type {t:#x} at {o:#x}')
    r = dict(type=KIND[t], **r)
    return r, end

def read(path):
    b = open(path, 'rb').read()
    if b.startswith(b'FPWIN/3D Symbol Library Version 1.0\0'):   # .LIB: only the library's description is read
        return {'description': text(b, 0x2c, 80)}, []
    if not b.startswith(b'FloorPlan Plus/3D Drawing File\0'):
        raise ValueError('not an FP2 drawing')
    head = {'grid': f(b, 0x7787), 'maximum size': f(b, 0x778b)}
    o, level, out = START, 1, []
    while o < len(b) and b[o] != 0xff:
        if b[o] == 0:               # end of this building level's list
            level += 1; o += 1; continue
        r, o = record(b, o)
        r['level'] = level
        out.append(r)
    if o != len(b) - 1:
        raise ValueError(f'ended at {o:#x}, file has {len(b):#x} bytes')
    return head, out

def show(v):
    if isinstance(v, float): return f'{v:g}'
    if isinstance(v, tuple): return '(' + ','.join(show(round(i, 3)) for i in v) + ')'
    if isinstance(v, list):
        if v and isinstance(v[0], dict): return f'[{len(v)} shapes]'
        return ' '.join(show(i) for i in v[:6]) + (' ...' if len(v) > 6 else '')
    return str(v)

if __name__ == '__main__':
    for p in sys.argv[1:]:
        print(p.rsplit('/', 1)[-1])
        head, recs = read(p)
        print('  ', ', '.join(f'{k} {show(v)}' for k, v in head.items()))
        for r in recs:
            print('  ', ', '.join(f'{k} {show(v)}' for k, v in r.items()))
