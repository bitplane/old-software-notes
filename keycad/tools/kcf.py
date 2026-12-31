#!/usr/bin/env python3
"""kcf.py FILE.KCF|FILE.LIB ... - read drawings of Key CAD Complete 6.0 (DOS). See ../format.md.
Lengths are printed in feet (the file holds metres), angles in degrees counter-clockwise."""
import math, struct, sys

FT = 0.3048
STYLES = ['SOLID', 'DASHED', 'HIDDEN', 'PHANTOM', 'DOT', 'DASHDOT', 'CROSS', 'DBL-SLASH', 'SLASH', 'FENCE', 'FENCE2']
HATCHES = ['Brick', 'Cross', 'Grid', 'Horizontal', 'Parque', 'Plus', 'Rectangle', 'Slash-Left', 'SlashRight', 'Vertical']
THICK = {0: 'SLIM', 1: 'THICK', 2: 'FAT', 0xffff: 'NONE'}
UNITS = {1: 'MM', 2: 'METER', 3: 'KM', 4: 'INCH', 5: 'FT.IN', 6: 'FEET', 7: 'YARD', 8: 'MILE', 9: 'NONE'}
ARROWS = ['Notch', 'Delta', 'Wire', 'Half']
NAMES = {17: 'line', 19: 'circle', 20: 'text', 22: 'bezier', 23: 'arc', 24: 'polygon', 25: 'symbol', 28: 'dimension',
         30: 'path', 33: 'spline', 34: 'coordinate', 35: 'angle', 38: 'leader', 40: 'tape'}


def real48(b):
    """Turbo Pascal 6-byte real."""
    if b[0] == 0:
        return 0.0
    m = int.from_bytes(b[1:6], 'little')
    v = (1 + (m & (1 << 39) - 1) / 2 ** 39) * 2.0 ** (b[0] - 129)
    return -v if m >> 39 else v


def records(d, p=0x14):
    """(offset, type, body). The length word of a tape (40) is 6 short."""
    while p + 4 <= len(d):
        t, n = struct.unpack_from('<HH', d, p)
        if t == 40:
            n += 6
        yield p, t, d[p + 4:p + 4 + n]
        if t == 1:
            return
        p += 4 + n


def element(t, b):
    style, attr, fill, layer = struct.unpack_from('<4H', b, 0)

    def L(o):
        return round(real48(b[o:o + 6]) / FT, 6)

    def R(o):
        return round(real48(b[o:o + 6]), 6)

    def deg(o, clockwise=False):
        a = math.degrees(real48(b[o:o + 6]))
        return round((-a if clockwise else a) % 360, 3)

    def pairs(o, n):
        return [(L(o + 12 * i), L(o + 12 * i + 6)) for i in range(n)]

    def chain(x, y, steps):
        out = [(x, y)]
        for dx, dy in steps:
            x, y = round(x + dx, 6), round(y + dy, 6)
            out.append((x, y))
        return out

    e = dict(type=NAMES.get(t, t), style=style, attr=attr, fill=fill, layer=layer, space=L(8))
    o = 14
    if t not in NAMES:
        return e
    x, y = L(o), L(o + 6)
    e['at'] = (x, y)
    if t == 17:
        e['points'] = [(x, y), (round(x + L(26), 6), round(y + L(32), 6))]
    elif t == 19:
        e['r'], e['aspect'] = L(26), R(38)                    # vertical radius = r / aspect
    elif t in (23, 24):
        e['r'], e['aspect'] = L(26), R(32)
        e['start'] = deg(38, True)
        if t == 23:
            e['end'] = deg(44, True)                          # drawn counter-clockwise from end to start
        else:
            e['sides'] = round(R(44))
    elif t == 20:
        e['width'], e['height'] = L(26), L(32)
        e['angle'] = round(math.degrees(math.atan2(R(44), R(38))) % 360, 3)
        e['text'] = b[51:51 + b[50]].decode('cp437')
    elif t == 22:
        e['points'] = [(x, y), (round(x + L(26), 6), round(y + L(32), 6)), (round(x + L(38), 6), round(y + L(44), 6))]
    elif t in (30, 33):
        e['u16'], n = struct.unpack_from('<HH', b, 26)
        e['points'] = chain(x, y, pairs(30, n))
    elif t == 40:
        e['u16'] = struct.unpack_from('<H', b, 26)[0]
        e['width'] = L(28)
        n = struct.unpack_from('<H', b, 34)[0]
        e['points'] = chain(x, y, pairs(36, n))
    elif t == 25:
        e['sx'], e['sy'], e['angle'] = R(26), R(32), deg(38)
        e['symbol'] = struct.unpack_from('<H', b, 50)[0]
    elif t == 28:
        e['units'], e['flags'] = UNITS.get(style, style), attr
        e['kind'] = ['parallel', 'ordinate (also radius)', 'horizontal', 'diameter'][(attr >> 4) & 3]
        e['arrow'] = ARROWS[(attr >> 6) & 3]
        e['points'] = [(x, y), (round(x + L(26), 6), round(y + L(32), 6))]
        e['height'], e['width'] = L(38), L(44)
    elif t == 34:
        e['width'], e['height'] = L(26), L(32)
        e['angle'] = round(math.degrees(math.atan2(R(44), R(38))) % 360, 3)
    elif t == 35:
        e['r'], e['aspect'] = L(26), R(32)
        e['start'], e['end'] = deg(38, True), deg(44, True)
    elif t == 38:
        e['bend'] = (round(x + L(26), 6), round(y + L(32), 6))
        e['direction'], e['size'] = deg(38), L(44)
    return e


def parse(d):
    if d[1:15] != b'KeyCad Drawing':
        raise ValueError('no KeyCad header')
    out = dict(layers=[], symbols=[], elements=[], settings={})
    left = 0                                            # elements still belonging to a symbol definition
    for p, t, b in records(d):
        if t == 11:
            vis, prot, colour = struct.unpack_from('<BBH', b, 13)
            out['layers'].append(dict(name=b[1:1 + b[0]].decode('cp437').rstrip(), shown=vis, protected=prot, colour=colour))
        elif t == 6:
            left = struct.unpack_from('<H', b, 0)[0]
            out['symbols'].append(dict(name=b[3:3 + b[2]].decode('cp437'), count=left, elements=[]))
        elif t == 2:
            r = [real48(b[i:i + 6]) for i in range(0, 48, 6)]
            out['settings'].update(view_origin_m=(r[0], r[1]), pixels_per_m=r[3], grid_ft=(r[4] / FT, r[5] / FT),
                                   snap_ft=(r[6] / FT, r[7] / FT))
        elif t == 14:
            digits, units = struct.unpack_from('<HH', b, 10)
            out['settings'].update(digits=digits, units=UNITS.get(units, units))
        elif t not in (1, 3, 12, 13, 15):
            e = element(t, b)
            e['offset'] = p
            if left:
                out['symbols'][-1]['elements'].append(e)
                left -= 1
            else:
                out['elements'].append(e)
    els = out['elements']
    if els and els[0]['type'] == 'path' and els[0]['at'] == (0, 0):
        out['sheet'] = els.pop(0)['points'][2]          # the green outline is saved as the first element
    return out


def describe(e):
    s = f"  {e['offset']:04x} {e['type']} layer={e['layer']}"
    if e['type'] != 'dimension':
        st = e['style']
        s += f" {STYLES[st] if st < len(STYLES) else st}"
        if e['type'] not in ('text', 'symbol'):
            s += f" {THICK.get(e['attr'] if e['attr'] == 0xffff else e['attr'] & 0xff, e['attr'])}"
    f = e['fill']
    if f:
        see, f = ' see-through' if f & 128 else '', f & 127
        s += ' fill=' + ({1: 'Blank', 2: 'Solid'}.get(f) or (f'hatch {HATCHES[f - 67]}' if 67 <= f < 77 else f'pattern {f}')) + see
    skip = ('type', 'offset', 'layer', 'style', 'attr', 'fill', 'u16', 'space', 'at') if 'points' in e else \
        ('type', 'offset', 'layer', 'style', 'attr', 'fill', 'u16', 'space')
    s += ''.join(f' {k}={v!r}' for k, v in e.items() if k not in skip)
    if e['style']and e['type'] != 'dimension':
        s += f" space={e['space']}"
    return s


def main(path):
    g = parse(open(path, 'rb').read())
    print('==', path.rsplit('/', 1)[-1], g['settings'].get('units'), 'sheet', g.get('sheet'), len(g['layers']), 'layers')
    for n, lay in enumerate(g['layers'], 1):
        if not lay['shown'] or lay['protected'] or n > 16:
            print('  layer', n, lay)
    for n, s in enumerate(g['symbols'], 1):
        print(f"  symbol {n} {s['name']!r}: {s['count']} elements")
        for e in s['elements']:
            print('  ' + describe(e))
    for e in g['elements']:
        print(describe(e))


if __name__ == '__main__':
    for f in sys.argv[1:]:
        main(f)
