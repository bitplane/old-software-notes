#!/usr/bin/env python3
"""Reader for VariCAD 7.0 (1999) .dwb 2D drawings, as far as notes/format.md describes them.
usage: python3 -I dwb.py FILE.dwb [...]   (-s: only a summary per file)"""
import sys, struct, collections
NAMES = {1: 'point', 2: 'polyline', 3: 'circle/arc', 7: 'text', 8: 'dimension', 11: 'block'}
F32_TYPES = {1, 5, 7, 8}
# text in the drawing is stored in the Czech Kamenicky (KEYBCS2) code, 0x80..0xab below
KAM = dict(zip(range(0x80, 0xac), "\u010c\u00fc\u00e9\u010f\u00e4\u010e\u0164\u010d\u011b\u011a\u0139\u00cd\u013e\u013a\u00c4\u00c1\u00c9\u017e\u017d\u00f4\u00f6\u00d3\u016f\u00da\u00fd\u00d6\u00dc\u0160\u013d\u00dd\u0158\u0165\u00e1\u00ed\u00f3\u00fa\u0148\u0147\u016e\u00d4\u0161\u0159\u0155\u0154"))

def kam(b):
    return ''.join(KAM.get(c, chr(c)) for c in b.split(b'\0')[0])          # reals of the third count are float32 in these, float64 in the others

def read(data):
    if data[:2] != b'\x32\x87':
        raise ValueError('not a dwb (magic 32 87 missing)')
    u = lambda o: struct.unpack_from('<H', data, o)[0]
    hdr = {'nlayers': u(0x0a), 'limits': None, 'layers': []}
    o = 0xd6
    if u(0x0e):
        hdr['limits'] = struct.unpack_from('<4d', data, o)
        o += 32
    for _ in range(hdr['nlayers']):
        name = data[o:o+20].split(b'\0')[0].decode('cp1250', 'replace')
        col, style, idx = struct.unpack_from('<3H', data, o+20)
        hdr['layers'].append((idx, name, col, style))
        o += 26
    o += 0x130                      # views etc.; its last 6 bytes are zero
    recs = []
    while True:
        if o + 18 > len(data):
            raise ValueError('ran off the end at %#x after %d records' % (o, len(recs)))
        tw, colour, style, layer, d, ni, nc, nr, nf = struct.unpack_from('<9H', data, o)
        if tw & 0xff > 40 or ni > 2000 or nc > 4000:
            raise ValueError('lost at %#x after %d records (last %s)' % (o, len(recs), recs and (recs[-1]['type'], recs[-1]['ints'][:6], hex(recs[-1]['off']))))
        if tw == 0:
            return hdr, recs, len(data) - (o + 18)
        t = tw & 0xff
        p = o + 18
        ints = list(struct.unpack_from('<%dh' % ni, data, p)); p += 2*ni
        chars = data[p:p+nc]; p += nc
        code = 'f' if t in F32_TYPES or (t == 2 and len(ints) > 1 and ints[1] == 1) else 'd'
        reals = list(struct.unpack_from('<%d%s' % (nr, code), data, p)); p += nr*struct.calcsize(code)
        floats = list(struct.unpack_from('<%df' % nf, data, p)); p += 4*nf
        recs.append(dict(off=o, type=t, flags=tw >> 8, colour=colour, style=style, layer=layer, d=d,
                         ints=ints, chars=chars, reals=reals, floats=floats))
        o = p

if __name__ == '__main__':
    args = sys.argv[1:]
    short = '-s' in args
    for f in [a for a in args if a != '-s']:
        try:
            hdr, recs, rest = read(open(f, 'rb').read())
        except Exception as e:
            print(f, 'ERROR', e); continue
        c = collections.Counter((r['type'], r['flags']) for r in recs)
        print(f.split('/')[-1], 'layers', len(hdr['layers']), 'records', len(recs), 'trailing', rest,
              ' '.join('%d/%#x:%d' % (t, g, n) for (t, g), n in sorted(c.items())))
        if short:
            continue
        for l in hdr['layers']:
            print('  layer %d %r colour %d style %d' % l)
        for r in recs:
            vals = [round(v, 4) for v in r['reals']] + [round(v, 4) for v in r['floats']]
            print('  %#06x %-10s fl=%#x col=%d sty=%d lay=%d d=%d ints=%s chars=%r reals=%s' % (
                r['off'], NAMES.get(r['type'], '?%d' % r['type']), r['flags'], r['colour'], r['style'],
                r['layer'], r['d'], r['ints'], kam(r['chars']), vals))
