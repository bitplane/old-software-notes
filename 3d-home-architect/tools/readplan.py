#!/usr/bin/env python3
"""readplan.py [--json] FILE.PL0 ... - read a 3D Home Architect 1.1 plan (see ../format.md).
Walks the record list that starts at the offset in the first word, and decodes the records that are known."""
import json, struct, sys

COLORS = {0x1b9: 'std walls colour'}


def records(d):
    """(offset, type, payload) for the record list: u16 length (with this header), u16 type, payload."""
    o = struct.unpack_from('<H', d, 0)[0]
    while o + 4 <= len(d):
        n, t = struct.unpack_from('<HH', d, o)
        if n < 4 or o + n > len(d):
            break
        yield o, t, d[o + 4:o + n]
        o += n


def dbl(p, o):
    v = struct.unpack_from('<d', p, o)[0]
    return 0.0 if abs(v) < 1e-6 else round(v, 3)


def u16(p, o):
    return struct.unpack_from('<H', p, o)[0]


def cstr(b):
    return b.split(b'\0')[0].decode('cp1252', 'replace')


def point(p):
    return [dbl(p, 2), dbl(p, 10)]


def decode(t, p):
    n = len(p) + 4
    if t == 4 and n == 28:
        return {'kind': 'wall end', 'at': point(p), 'index': u16(p, 18)}
    if t == 6 and n == 110:
        f = p[96]
        flags = [s for b, s in ((1, 'invisible'), (2, 'beam'), (4, 'no locate'), (8, 'no room def'), (0x40, 'railing')) if f & b]
        return {'kind': 'wall', 'from': point(p), 'to_index': u16(p, 18), 'dir': [dbl(p, 20), dbl(p, 28)],
                'length': dbl(p, 36), 'dircode': struct.unpack_from('<h', p, 44)[0], 'thickness': u16(p, 46) / 16,
                'flags': flags}
    if t == 9 and n == 60:
        return {'kind': 'door', 'along': dbl(p, 2), 'width': dbl(p, 10), 'height': u16(p, 26),
                'type': {0: 'doorway', 1: 'hinged', 3: 'sliding', 4: 'pocket', 5: 'bifold', 6: 'garage'}.get(u16(p, 46), u16(p, 46)),
                'swing': [u16(p, 44), struct.unpack_from('<h', p, 48)[0]]}
    if t == 10 and n == 54:
        return {'kind': 'window', 'along': dbl(p, 2), 'width': dbl(p, 10), 'top': u16(p, 26), 'sill': u16(p, 28)}
    if t == 11 and n == 438:
        return {'kind': 'bay or box window'}
    if t == 12 and n == 242:
        return {'kind': 'bow window'}
    if t == 13 and n == 70:
        return {'kind': 'fireplace', 'along': dbl(p, 2), 'width': dbl(p, 10), 'height': u16(p, 26)}
    if t == 14 and n == 46:
        return {'kind': 'pier', 'along': dbl(p, 2), 'size': dbl(p, 10), 'height': u16(p, 26),
                'shape': {1: 'round', 2: 'square'}.get(u16(p, 40), u16(p, 40))}
    if t == 15 and n == 120:
        return {'kind': 'box object', 'at': point(p), 'dir': [dbl(p, 20), dbl(p, 28)], 'depth': dbl(p, 36),
                'code': struct.unpack_from('<h', p, 44)[0], 'width': u16(p, 46),
                'top': u16(p, 48) / 16, 'bottom': u16(p, 50) / 16}
    if t == 23 and n == 105:
        c = u16(p, 55)
        return {'kind': 'room', 'name_index': None if p[8] == 0xff else p[8], 'area_signed': dbl(p, 13),
                'ceiling_height': None if c == 32766 else c / 16}
    if t == 24 and n in (96, 110):
        return {'kind': 'dimension', 'at': point(p), 'dir': [dbl(p, 20), dbl(p, 28)], 'length': dbl(p, 36)}
    if t in (25, 26):
        # both kinds start the same
        r = {'kind': 'text' if t == 25 else 'text with arrow', 'at': point(p),
             'height': round(struct.unpack_from('<f', p, 24)[0], 3)}
        slen = u16(p, 22)  # length of the string, which ends the record (NUL after it)
        r['text'] = p[len(p) - slen - 1:len(p) - 1].decode('cp1252', 'replace')
        return r
    if t == 29 and n == 24:
        return {'kind': 'foundation setup', 'wall_thickness': u16(p, 2), 'wall_height': u16(p, 4),
                'footing_width': u16(p, 8), 'pier_diameter': u16(p, 10), 'pier_depth': u16(p, 12),
                'pier_max_separation': u16(p, 14)}
    if t == 46 and n == 122:
        return {'kind': 'stairs', 'at': point(p), 'dir': [dbl(p, 20), dbl(p, 28)], 'length': dbl(p, 36)}
    if t == 44 and n == 80:
        return {'kind': 'stair sizes', 'doubles': [dbl(p, o) for o in (16, 24, 32, 40)]}
    if t & 0xff in range(0x30, 0x3a) and t >> 8 in range(0x30, 0x3a):
        # a library symbol's drawing, stored after the first object that uses it; its name is digits
        return {'kind': 'symbol definition', 'bytes': n}
    return {'kind': 'unknown', 'type': t, 'bytes': n}


ELECTRICAL = {1: '110V outlet', 2: '220V outlet', 3: 'light', 4: 'switch'}


def electrical(d):
    """Outlets, lights and switches: 34-byte records of type 21 in a list near the end of the file."""
    i = d.find(b'\x22\x00\x15\x00\x05\x00')
    while i >= 0 and d[i:i + 4] == b'\x22\x00\x15\x00':
        p = d[i + 4:i + 34]
        kind, wall = u16(p, 2), u16(p, 18)
        x, y = struct.unpack_from('<ff', p, 8)
        r = {'kind': ELECTRICAL.get(kind, 'electrical %d' % kind), 'height': u16(p, 16), 'offset': i}
        if kind == 3:
            r['at'] = [round(x, 2), round(y, 2)]
        else:
            r['wall'], r['along'] = wall, round(x, 2)
        yield r
        i += 34


def read(path):
    d = open(path, 'rb').read()
    first, ver, size, walls, w2, rooms = struct.unpack_from('<6H', d, 0)
    i = d.find(b':\\')
    stored = cstr(d[i - 1:i + 200]) if i > 0 else None
    recs = [dict(decode(t, p), offset=o) for o, t, p in records(d)][1:]  # the first record is settings
    recs += list(electrical(d))
    return {'file': path.rsplit('/', 1)[-1], 'bytes': len(d), 'header_bytes': size, 'version': ver,
            'records_at': first, 'header_counts': [walls, w2, rooms], 'std_wall_colour': d[0x1b9],
            'stored_path': stored, 'records': recs}


if __name__ == '__main__':
    args = sys.argv[1:]
    as_json = '--json' in args
    for f in [a for a in args if a != '--json']:
        r = read(f)
        if as_json:
            print(json.dumps(r))
            continue
        print('%s: %d bytes, version %d, counts %s, path %s' % (r['file'], r['bytes'], r['version'],
                                                              r['header_counts'], r['stored_path']))
        for x in r['records']:
            k = x.pop('kind')
            o = x.pop('offset')
            print('  %04x %-18s %s' % (o, k, ' '.join('%s=%s' % (a, b) for a, b in x.items())))
