#!/usr/bin/env python3
"""ter.py FILE.TER | FILE.DB1 ...  - partial reader for Softree RoadEng 3.138 files.

TER: features (name, flags, colour, linetype), points, comments, and, in a file with one feature, symbol and hatch.
The .TLT beside it gives the coordinate offset (add it to every x and y), the unit and the plan scale.
DB1: the foresight shots of a traverse (azimuth, slope %, slope distance).  Offsets are in ../format.md."""
import struct, sys, re, os

FLAGS = {0x01: 'unconnected', 0x02: 'no-elevations', 0x04: 'breakline', 0x08: 'hidden', 0x20: 'negative-area'}

def features(d):
    """Feature headers are 64-byte records, one after another; the point lists of all features follow the last one.
    Returns (features, offset of the first byte after the points)."""
    for m in re.finditer(rb'[\x20-\x7e]{1,31}\0', d):
        for p in range(m.start(), m.end() - 1):      # the name may follow printable bytes
            recs, q = [], p
            while q >= 8 and q + 56 <= len(d):
                n = struct.unpack_from('<I', d, q - 8)[0]
                name = d[q:q + 25].split(b'\0')[0]
                if not (1 <= n <= 100000 and name and all(32 <= c < 127 for c in name)):
                    break
                recs.append((q, n, name.decode('latin1')))
                q += 64
            out, at = [], p + 56 + 64 * (len(recs) - 1)
            for q, n, name in recs:
                if at + 32 * n > len(d):
                    break
                pts = [struct.unpack_from('<3f', d, at + 32 * i) for i in range(n)]
                box = struct.unpack_from('<6f', d, q + 29)
                want = [f(v[a] for v in pts) for a in range(3) for f in (min, max)]
                if not (any(box) and all(abs(a - b) < 1e-3 * max(1, abs(b)) for a, b in zip(box, want))):
                    break
                ids = [struct.unpack_from('<H', d, at + 32 * i + 16)[0] for i in range(n)]
                out.append(dict(at=q, name=name, length=struct.unpack_from('<f', d, q + 25)[0], points=pts,
                                flags=d[q + 13], colour=tuple(d[q + 15:q + 18]), linetype=d[q + 19], ids=ids))
                at += 32 * n
            if recs and len(out) == len(recs):
                return out, at
    return [], 0

def read_ter(d):
    fs, pool = features(d)
    def text(i):
        # 64-byte record number i (1-based) after the points: u16 type at +8 (7 comment, 0x0b DXF text), text at +16
        r = d[pool + 64 * (i - 1):pool + 64 * i + 8]
        if i == 0 or len(r) < 17 or struct.unpack_from('<H', r, 8)[0] not in (7, 0x0b):
            return ''
        return r[16:].split(b'\0')[0].decode('cp1252', 'replace')
    for f in fs:
        # a point's u16 at +16 is the number of its text record (0 none)
        f['comments'] = [text(i) for i in f['ids']]
    if len(fs) == 1:
        # format record: ff ff ff ff 2f 00, u16 symbol (0 none), u16 hatch (ffff none)
        m = d.find(b'\xff\xff\xff\xff\x2f\x00', pool)
        if m >= 0:
            fs[0]['symbol'], fs[0]['hatch'] = struct.unpack_from('<Hh', d, m + 6)
    return fs

def read_tlt(path):
    """[Datum] offset=x,y ; units=10000 (metres) or 3048 (feet) ; scale=N,..,..,0,rotation"""
    r = dict(offset=(0.0, 0.0), units=10000, scale=None, rotation=0.0)
    if os.path.exists(path):
        for line in open(path, encoding='cp1252', errors='replace'):
            k, _, v = line.strip().partition('=')
            if k == 'offset':
                r['offset'] = tuple(float(a) for a in v.split(','))
            elif k == 'units':
                r['units'] = int(v)
            elif k == 'scale' and r['scale'] is None:
                a = v.split(',')
                r['scale'], r['rotation'] = float(a[0]), float(a[-1])
    return r

def read_db1(d):
    """Shot records 0x130 bytes apart from 0x76c: f32 azimuth, f32 -1, f32 slope %, f32 slope distance."""
    shots, at = [], 0x76c
    while at + 16 <= len(d):
        az, m1, slope, sd = struct.unpack_from('<4f', d, at)
        if m1 != -1.0 or sd <= 0:
            break
        shots.append((az, slope, sd))
        at += 0x130
    return shots

if __name__ == '__main__':
    for f in sys.argv[1:]:
        d = open(f, 'rb').read()
        print(f)
        if f.upper().endswith('.DB1'):
            for az, slope, sd in read_db1(d):
                print(f'  azimuth {az:g}  slope {slope:g}%  distance {sd:g}')
            continue
        t = read_tlt(f[:-4] + '.TLT')
        print(f"  offset {t['offset'][0]:.10g},{t['offset'][1]:.10g}  units {t['units']}  scale {t['scale']}  rotation {t['rotation']:g}")
        for x in read_ter(d):
            extra = [v for k, v in FLAGS.items() if x['flags'] & k]
            if x['colour'] != (0, 0, 0):
                extra.append('colour %d,%d,%d' % x['colour'])
            if x['linetype']:
                extra.append('linetype %d' % x['linetype'])
            if x.get('symbol'):
                extra.append('symbol %d' % x['symbol'])
            if x.get('hatch', -1) >= 0:
                extra.append('hatch %d' % x['hatch'])
            print(f"  {x['name']!r}: {len(x['points'])} points, length {x['length']:g}", ' '.join(extra))
            for p, c in list(zip(x['points'], x['comments']))[:6]:
                print('     %.10g %.10g %g' % (p[0] + t['offset'][0], p[1] + t['offset'][1], p[2]) + (f'  "{c}"' if c else ''))
