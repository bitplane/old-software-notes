#!/usr/bin/env python3
"""elm.py - reader for ARCOS / L'Architecte (Atari ST) plans and component libraries.
usage: python3 -I elm.py FILE.elm ...      a plan's elements (and FILE.des if it is beside it)
       python3 -I elm.py -s FILE.elm ...   one summary line per file
       python3 -I elm.py FILE.dir          a component library (FILE.dir + FILE.elm)
All numbers big-endian. What is known and what isn't: ../format.md"""
import struct, sys, os, collections
KIND = {0: 'surface/volume', 1: 'line', 2: 'dimension', 3: 'text', 4: 'component placed', 5: 'component header'}

def records(b):
    """yields (offset, dict) for every record; stops at the trailing 8 bytes or at anything odd"""
    o = 0
    while o + 16 <= len(b):
        n, kind, lt, w4, w6, lo, hi = struct.unpack_from('>HBBHHff', b, o)
        end = o + 16 + 8 * n
        if kind > 5 or end > len(b):
            break
        r = dict(n=n, kind=kind, type=lt, bottom=lo, top=hi)
        if kind >= 4:
            r['component'] = w4
            if kind == 4: r['library place'] = w6
        else:
            r['level'], r['b5'], r['w6'] = w4 >> 8, w4 & 255, w6
        body = b[o + 16:end]
        pts = [struct.unpack_from('>ff', body, 8 * i) for i in range(n)]
        if kind == 3:                                   # 2 points, then 8-byte pieces: length + 7 characters
            r['points'] = pts[:2]
            r['text'] = ''.join(body[i + 1:i + 1 + min(body[i], 7)].decode('cp437') for i in range(16, len(body), 8))
        else:
            r['points'] = pts
        yield o, r
        o = end

def fmt(r):
    s = f"{KIND[r['kind']]:17} type {r['type']:2} h {r['bottom']:g}..{r['top']:g}"
    for k in ('level', 'component', 'library place'):
        if k in r: s += f" {k} {r[k]}"
    p = []
    for x, y in r['points']:
        p.append(f'(arc {y:.4f} rad)' if abs(x) > 1e30 else f'({x:g},{y:g})')
    s += ' ' + ' '.join(p)
    if 'text' in r: s += f" {r['text']!r}"
    return s

def directory(path):
    """[(number, start, end)] byte ranges in the library's .elm"""
    d = open(path, 'rb').read()
    e = [struct.unpack_from('>HH', d, i) for i in range(0, len(d) - 3, 4)]
    out = []
    for (num, u), (_, v) in zip(e, e[1:]):
        out.append((num, (u - 1) * 8, (v - 1) * 8))
        if e[len(out)][0] == 0: break
    return out

def sibling(path, ext):
    base = os.path.splitext(path)[0]
    for x in (ext.lower(), ext.upper()):
        if os.path.exists(base + '.' + x): return base + '.' + x

def main(args):
    summary = args[:1] == ['-s']
    for f in args[1:] if summary else args:
        if f.lower().endswith('.dir'):
            b = open(sibling(f, 'elm'), 'rb').read()
            comps = directory(f)
            print(f'{os.path.basename(f)}: {len(comps)} components')
            for num, a, z in comps:
                rs = [r for _, r in records(b[a:z] + bytes(0))]
                xs = [x for r in rs for x, y in r['points'] if abs(x) < 1e30]
                ys = [y for r in rs for x, y in r['points'] if abs(x) < 1e30]
                box = f"x {min(xs):g}..{max(xs):g} y {min(ys):g}..{max(ys):g}" if xs else ''
                print(f"  {num:6} {len(rs):3} records  {box}  heights {sorted({(r['bottom'], r['top']) for r in rs})[:3]}")
            continue
        b = open(f, 'rb').read()
        rs = list(records(b))
        used = rs[-1][0] + 16 + 8 * rs[-1][1]['n'] if rs else 0
        c = collections.Counter(KIND[r['kind']] for _, r in rs)
        print(f"{os.path.basename(f)}: {len(b)} bytes, {len(rs)} records, {len(b) - used} left over  {dict(c)}")
        des = sibling(f, 'des')
        if des and not summary:
            d = open(des, 'rb').read()
            w = struct.unpack_from('>239H', d) if len(d) >= 478 else ()
            lv = [(k + 1, w[2 * k + 1], w[2 * k + 3]) for k in range(118) if w and w[2 * k + 3] > w[2 * k + 1]]
            print('  des: level table (level: first..end, 8-byte units from 1):', ', '.join(f'{k}: {a}..{z}' for k, a, z in lv))
        if not summary:
            for o, r in rs: print(f'  {o:6} {fmt(r)}')

if __name__ == '__main__':
    main(sys.argv[1:])
