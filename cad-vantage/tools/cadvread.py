#!/usr/bin/env python3
"""Reader for CAD Vantage 1.00 drawings (.dwg, not AutoCAD's). Usage: python3 -I cadvread.py FILE...
read(path) returns header, elements and fonts, and raises ValueError on any byte it can't place."""
import math, struct, sys

LAYOUT = {1: ('line', 'hddd', ('ltype', 'width', 'x2', 'y2')),
          2: ('arc', 'hdddd', ('ltype', 'width', 'start', 'end', 'radius')),
          6: ('circle', 'hdd', ('ltype', 'width', 'radius')),
          7: ('point', 'hd', ('shape', 'size')),
          8: ('text', 'hdddhh', ('font', 'height', 'angle', 'orient', 'just', 'length'))}

def read(path):
    b = open(path, 'rb').read()
    p = 0
    def take(f):
        nonlocal p
        try:
            r = struct.unpack_from('<' + f, b, p)
        except struct.error:
            raise ValueError(f'{path}: file ends inside a record at {p:#x}')
        p += struct.calcsize('<' + f)
        return r
    version, scale, l, bot, r, top, rest = take('30sddddd32s')
    if not version.startswith(b'CAD Vantage '):
        raise ValueError(f'{path}: not a CAD Vantage drawing')
    d = dict(version=version.decode('ascii').rstrip(), scale=scale, view=(l, bot, r, top),
             reserved=rest, elements=[], fonts={})
    def section(name):
        t, n = take('h7s')
        if n.split(b'\0')[0] != name or t != {b'MAIN': 4, b'FONT': 5}[name]:
            raise ValueError(f'{path}: expected section {name} before {p:#x}')
    section(b'MAIN')
    while True:
        at = p
        (t,) = take('h')
        if t == 5:
            p = at
            break
        if t not in LAYOUT:
            raise ValueError(f'{path}: unknown element type {t} at {at:#x}')
        kind, fmt, names = LAYOUT[t]
        zero, colour, x, y = take('hIdd')
        e = dict(at=at, kind=kind, zero=zero, rgb=(colour & 255, colour >> 8 & 255, colour >> 16 & 255), x=x, y=y)
        e.update(zip(names, take(fmt)))
        for k in ('start', 'end', 'angle', 'orient'):
            if k in e:
                e[k] = math.degrees(e[k])
        if kind == 'text':
            e['text'] = b[p:p + e['length'] - 1].decode('cp1252')
            p += e['length']
        d['elements'].append(e)
    section(b'FONT')
    while p < len(b):
        at = p
        t, index, h, w, esc, ori, weight, it, ul, so, cs, op, cp, q, pf, face = take('hhhhhhh8B32s')
        if t != 13:
            raise ValueError(f'{path}: expected a font at {at:#x}')
        d['fonts'][index] = dict(at=at, name=face.split(b'\0')[0].decode('cp1252'), weight=weight, italic=it,
                                 underline=ul, strikeout=so, charset=cs, precision=(op, cp), quality=q, pitch_family=pf)
    return d

if __name__ == '__main__':
    for f in sys.argv[1:]:
        d = read(f)
        print(f'== {f}: scale {d["scale"]:g}, view ' + ' '.join(f'{v:.6g}' for v in d['view']))
        for e in d['elements']:
            print('  ', e)
        for i, ft in d['fonts'].items():
            print('  font', i, ft)
