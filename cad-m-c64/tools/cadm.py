#!/usr/bin/env python3
"""Read a CAD-M (C64, Mike Milroy, Loadstar #64) display file: the SEQ file as extracted by c1541.

    python3 -I cadm.py FILE.seq [...]

See ../format.md for the layout and for what is still unsure.
"""
import struct
import sys

HEADER = 107


def screen_to_text(b):
    """C64 screen codes (upper-case set); bit 7 is reverse video and is ignored."""
    out = []
    for c in b:
        c &= 0x7F
        if c == 0:
            out.append('@')
        elif c <= 26:
            out.append(chr(64 + c))
        elif 32 <= c < 64:
            out.append(chr(c))
        else:
            out.append('?')
    return ''.join(out)


def read(data):
    if len(data) < HEADER:
        raise ValueError('too short')
    name = data[1:17][::-1].split(b'\0')[0].decode('latin-1')
    notes = screen_to_text(data[17:97][::-1])
    n = data[0x6A] - 3
    d = {'name': name, 'notes': [notes[:40].rstrip(), notes[40:].rstrip()],
         'colours': {'background': data[0x64], 1: data[0x63], 2: data[0x62], 3: data[0x61]},
         'decimal_point': data[0x65], 'range': 8448 << data[0x66],
         'unknown_00': data[0], 'unknown_67': data[0x67:0x6A].hex(), 'polygons': []}
    # The polygons lie one after another; each ends in a flag byte whose low bits
    # give the point count modulo 16, so a polygon is found from the end of the file.
    # A candidate start is right only if the 12 bytes before the flag agree with the
    # points (the second of the two "normal" points is the middle of two of them),
    # and only if the whole file then comes out even.
    end = len(data)
    if n == 0 and data[HEADER:] == b'\0':      # an empty drawing has one 00 byte after the header
        end = HEADER

    def parse(s, end):
        pts = []
        for i in range(s, end - 13, 6):
            z, x, y = struct.unpack('>3h', data[i:i + 6])
            pts.append((x, -y, z))
        t = struct.unpack('>6h', data[end - 13:end - 1])
        # two points (z, x, y): a point moved 512 along the normal, then the point itself
        tip, base = (t[1], -t[2], t[0]), (t[4], -t[5], t[3])
        flags = data[end - 1]
        return {'points': pts, 'flags': flags, 'colour': flags >> 6, 'two_faced': bool(flags & 0x10),
                'normal_tip': tip, 'normal_base': base}

    def is_middle(p):
        b, pts = p['normal_base'], p['points']
        return any(all(abs((u[k] + v[k]) / 2 - b[k]) <= 1.5 for k in range(3))
                   for i, u in enumerate(pts) for v in pts[i:])

    def walk(end, left, strict):
        if left == 0:
            return [] if end == HEADER else None
        flags = data[end - 1]
        for count in range((flags & 15) or 16, 256, 16):
            s = end - 13 - 6 * count
            if s < HEADER:
                break
            if s != HEADER and not data[s - 1] & 0xC0:
                continue
            p = parse(s, end)
            if strict and not is_middle(p):
                continue
            rest = walk(s, left - 1, strict)
            if rest is not None:
                return rest + [p]
        return None

    polys = walk(end, n, True)
    if polys is None:
        polys = walk(end, n, False)     # the middle-point rule did not hold: fall back
    if polys is None:
        raise ValueError('cannot divide %d bytes into %d polygons' % (end - HEADER, n))
    d['polygons'] = polys    # in file order: the order of entry, merged files after
    return d


if __name__ == '__main__':
    for path in sys.argv[1:]:
        with open(path, 'rb') as f:
            d = read(f.read())
        print(path, {k: v for k, v in d.items() if k != 'polygons'})
        for i, p in enumerate(d['polygons']):
            print('  polygon %d flags %02x colour %d%s points %s normal %s -> %s'
                  % (i, p['flags'], p['colour'], ' two-faced' if p['two_faced'] else '', p['points'], p['normal_base'], p['normal_tip']))
