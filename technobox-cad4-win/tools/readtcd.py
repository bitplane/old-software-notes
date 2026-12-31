#!/usr/bin/env python3
"""readtcd.py FILE...: list a Technobox CAD4 .TCD drawing or .TCB symbol library (see ../format.md).

As a module: read(path) -> dict with scale, sheet, unit, pens, layers and a tree of elements.
"""
import re, struct, sys

TYPES = {1: 'mark', 2: 'line', 3: 'circle', 4: 'ellipse', 10: 'hatch', 12: 'text', 13: 'dim', 20: 'symbol'}
GROUPS = (10, 13, 20)          # body starts with u32 = bytes of the member records that follow


def walk(d, o):
    """The element records from offset o to the end of the file, or None if they don't fit exactly."""
    out = []
    while o < len(d):
        if o + 46 > len(d):
            return None
        n = struct.unpack_from('<H', d, o + 2)[0]
        if d[o] not in TYPES or d[o + 1] not in (1, 2) or not 46 <= n <= len(d) - o:
            return None
        out.append(d[o:o + n])
        o += n
    return out


def element(r):
    t = r[0]
    e = {'type': TYPES[t], 'last': r[1] == 2, 'length': len(r), 'pen': r[4] >> 3, 'linetype': r[4] & 7,
         'layer': struct.unpack_from('<H', r, 8)[0],
         'box': struct.unpack_from('<4d', r, 10), 'number': struct.unpack_from('<I', r, 42)[0]}
    b = r[46:]
    f = lambda n, o=0: list(struct.unpack_from('<%dd' % n, b, o))
    if t == 2:
        x, y, dx, dy = f(4)
        e.update(p1=(x, y), p2=(x + dx, y + dy))
    elif t == 3:
        e.update(zip(('cx', 'cy', 'r', 'start', 'end'), f(5)))
    elif t == 4:
        e.update(zip(('cx', 'cy', 'a', 'b', 'rotation', 'start', 'end'), f(7)))
    elif t == 12:
        e.update(zip(('x', 'y', 'angle', 'spacing', 'width', 'height'), f(6)))
        slant, flags, font = struct.unpack_from('<HBB', b, 48)
        e.update(slant=slant, font=font, align={1: 'left', 2: 'centre', 4: 'right'}.get(flags >> 4, flags >> 4),
                 bold=bool(flags & 2), underline=bool(flags & 1), flags=flags,
                 text=b[52:].split(b'\0')[0].decode('cp1252'))
    elif t == 1:
        kind = struct.unpack_from('<H', b)[0]
        v = f(5, 2)
        if kind == 1:          # arrowhead of a dimension
            e.update(mark='arrow', x=v[0], y=v[1], angle=v[2], size=(v[3], v[4]))
        else:                  # the two reference points of a placed symbol
            e.update(mark='reference', p1=(v[0], v[1]), p2=(v[3], v[4]), middle=v[2])
    elif t in GROUPS:
        e['bytes'] = struct.unpack_from('<I', b)[0]
        if t == 20:
            e['name'] = b[36:].split(b'\0')[0].decode('cp1252')
    return e


def tree(records):
    out, i = [], 0
    while i < len(records):
        e = element(records[i])
        i += 1
        if 'bytes' in e:
            size, members = 0, []
            while i < len(records) and size < e['bytes']:
                size += len(records[i])
                members.append(records[i])
                i += 1
            e['members'] = tree(members)
        out.append(e)
    return out


def layers(d):
    s = d.find(b'SymbolInfo')
    m = s >= 0 and re.compile(rb'\x00\x00[\x01\x02\x06\x0a]\x00[\x21-\xff][\x20-\xff]{1,29}\x00').search(d, s)
    out = []
    while m:
        o = m.start() + 58 * len(out)
        index, flags = struct.unpack_from('<HH', d, o)
        name = d[o + 4:o + 36].split(b'\0')[0]
        if index != len(out) or not name or not all(c > 32 for c in name):
            break
        out.append({'name': name.decode('cp1252'), 'visible': bool(flags & 2), 'active': bool(flags & 4),
                    'locked': bool(flags & 8), 'flags': flags})
    return out


def read(path):
    d = open(path, 'rb').read()
    records = []
    for o in range(12000, len(d) - 45):
        if d[o] in TYPES and d[o + 1] in (1, 2):
            r = walk(d, o)
            if r:
                records = r
                break
    u = lambda o: struct.unpack_from('<d', d, o)[0]
    # 54 bytes are put in front of this constant for every font the drawing has used
    shift = max(0, d.find(bytes.fromhex('713d0ad7a370e53f'), 1000) - 1126)
    colours = struct.unpack_from('<9I', d, 0x156)       # COLORREF: 0x00BBGGRR
    widths = struct.unpack_from('<8H', d, 310)          # 1/100 mm
    patterns = []                                       # line types A-F: dash, gap, ... in mm
    for k in range(6):
        v = list(struct.unpack_from('<16H', d, 86 + 32 * k))
        patterns.append([x / 100 for x in v[:v.index(0) if 0 in v else 16]])
    rgb = lambda c: '#%02x%02x%02x' % (c & 255, c >> 8 & 255, c >> 16 & 255)
    return {'size': len(d), 'scale': u(14), 'sheet': (u(38), u(46)), 'mm_per_unit': u(1318 + shift), 'fonts': shift // 54,
            'background': rgb(colours[0]), 'pens': [(w / 100, rgb(c)) for w, c in zip(widths, colours[1:])],
            'linetypes': patterns, 'layers': layers(d), 'records': len(records), 'elements': tree(records)}


def show(e, indent='  '):
    skip = ('type', 'pen', 'linetype', 'layer', 'box', 'number', 'length', 'members', 'last', 'bytes', 'flags')
    vals = ' '.join('%s=%s' % (k, round(v, 3) if isinstance(v, float) else
                                [round(x, 3) for x in v] if isinstance(v, (tuple, list)) else repr(v))
                    for k, v in e.items() if k not in skip)
    print('%s%-7s #%d pen=%d type=%d layer=%d %s' % (indent, e['type'], e['number'], e['pen'], e['linetype'], e['layer'], vals))
    for m in e.get('members', []):
        show(m, indent + '    ')


def main():
    for f in sys.argv[1:]:
        r = read(f)
        print('%s: %d bytes, sheet %.4g x %.4g, scale %g, mm/unit %g, layers %s, %d records' % (
            f, r['size'], *r['sheet'], r['scale'], r['mm_per_unit'],
            ', '.join(l['name'] + ('' if l['visible'] else ' (hidden)') + (' (locked)' if l['locked'] else '') +
                      (' (active)' if l['active'] else '') for l in r['layers']), r['records']))
        for e in r['elements']:
            show(e)


if __name__ == '__main__':
    main()
