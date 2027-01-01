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
            if kind == 4:
                r['place'] = w6                         # its place (from 1) in the library's .DIR
                if lt > 127: r['type'], r['mirrored'] = 256 - lt, True     # a mirrored component: the type byte negated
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
    word = 'size' if r['kind'] in (2, 3) else 'type'        # texts and dimensions keep the text size there
    s = f"{KIND[r['kind']]:17} {word} {r['type']:2} h {r['bottom']:g}..{r['top']:g}"
    for k in ('level', 'component', 'place'):
        if k in r: s += f" {k} {r[k]}"
    if r.get('mirrored'): s += ' mirrored'
    p = []
    for x, y in r['points']:
        p.append(f'(arc {y:.4f} rad)' if abs(x) > 1e30 else f'({x:g},{y:g})')
    s += ' ' + ' '.join(p)
    if 'text' in r: s += f" {r['text']!r}"
    return s

def levels(path):
    """the .des: one (u16 shown, u16 start) pair per level; shown is 1, or 0xFFFF for a hidden level.
    start counts 8-byte units from 1; a level ends where the next one starts. {level: (start, end, hidden)}"""
    d = open(path, 'rb').read()
    e = [struct.unpack_from('>HH', d, i) for i in range(0, len(d) - 3, 4)]
    return {k + 1: (a, z, f == 0xffff) for k, ((f, a), (_, z)) in enumerate(zip(e, e[1:]))}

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
            lv = levels(des)
            table = ', '.join(f'{k}: {a}..{z}' for k, (a, z, h) in lv.items() if z > a)
            hidden = [k for k, (a, z, h) in lv.items() if h]
            print('  des: level table (level: first..end, 8-byte units from 1):', table, f'; hidden {hidden}' if hidden else '')
            for o, r in rs:
                at = [k for k, (a, z, h) in lv.items() if a <= o // 8 + 1 < z]
                if 'level' in r and at != [r['level']]:
                    print(f"  ! the record at {o} says level {r['level']}, the table says {at}")
        if not summary:
            for o, r in rs: print(f'  {o:6} {fmt(r)}')

if __name__ == '__main__':
    main(sys.argv[1:])
