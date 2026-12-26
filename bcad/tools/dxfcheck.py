#!/usr/bin/env python3
"""dxfcheck.py FILE.BDF...  -  compares a bCAD 1.00 drawing with the DXF that bCAD wrote beside it (same name, .DXF).

Says for every drawing whether each shape is found in the DXF and what the DXF no longer has.
bCAD writes a number just under a whole one wrongly: 192.99999 becomes 192.10000 and has to be read as 193."""
import math
import os
import sys

import bcad

NAMES = {0: 'BCONTINUOUS', 1: 'BDASHED', 2: 'BCENTER', 3: 'BPHANTOM'}
wrong = 0


def number(s):
    global wrong
    s = s.strip()
    a, _, b = s.partition('.')
    if len(b) == 5 and b == '10000':
        wrong += 1
        return float(a) + math.copysign(1, -1 if a.startswith('-') else 1)
    return float(s)


def entities(path):
    with open(path, encoding='cp866') as f:
        t = [x.rstrip('\r\n') for x in f]
    pairs = [(int(t[i]), t[i + 1].strip()) for i in range(0, len(t) - 1, 2)]
    blocks, body, cur, section, out, stack = {}, [], None, None, [], []
    for c, v in pairs:
        if c == 0:
            if v == 'SECTION':
                section = None
            cur = [v]
            if v == 'BLOCK':
                stack.append(out)
                out = []
                blocks[None] = out
                stack[-1].append(['NESTED', out]) if len(stack) > 1 else None
            elif v == 'ENDBLK':
                out = stack.pop()
            elif section and v not in ('ENDSEC', 'EOF'):
                (out if section == 'BLOCKS' else body).append(cur)
        elif c == 2 and cur and cur[0] == 'SECTION':
            section = v if v != 'TABLES' else None
        else:
            if cur[0] == 'BLOCK' and c == 2:
                blocks.setdefault(v, []).append(blocks.pop(None, out))
            cur.append((c, v))
    return blocks, body


def flat(ents):
    """polylines with their vertices, everything as (kind, numbers, line type, color)"""
    out = []
    for e in ents:
        if e[0] == 'NESTED':
            out.append(e)
            continue
        g = {}
        for c, v in e[1:]:
            g.setdefault(c, []).append(v)
        n = {c: number(v[0]) for c, v in g.items() if 10 <= c <= 59}
        lt, col = g.get(6, [''])[0], int(g.get(62, ['0'])[0])
        k = e[0]
        if k == 'POLYLINE':
            out.append([k, [], lt, col])
        elif k == 'VERTEX':
            out[-1][1].append((n[10], n[20]))
        elif k == 'LINE':
            out.append([k, [(n[10], n[20]), (n[11], n[21])], lt, col])
        elif k == 'CIRCLE':
            out.append([k, [(n[10], n[20]), (n[40], 0)], lt, col])
        elif k == 'ARC':
            out.append([k, [(n[10], n[20]), (n[40], 0), (n[50], n[51])], lt, col])
        elif k == 'SOLID':
            out.append([k, [(n[10 + i], n[20 + i]) for i in range(4)], lt, col])
        elif k == 'INSERT':
            out.append([k, g[2][0], lt, col])
        elif k != 'SEQEND':
            out.append([k, [], lt, col])
    return out


def circle3(a, b, c):
    ax, ay, bx, by, cx, cy = *a[:2], *b[:2], *c[:2]
    d = 2 * (ax * (by - cy) + bx * (cy - ay) + cx * (ay - by))
    x = ((ax * ax + ay * ay) * (by - cy) + (bx * bx + by * by) * (cy - ay) + (cx * cx + cy * cy) * (ay - by)) / d
    y = ((ax * ax + ay * ay) * (cx - bx) + (bx * bx + by * by) * (ax - cx) + (cx * cx + cy * cy) * (bx - ax)) / d
    return (x, y), math.hypot(ax - x, ay - y)


def near(a, b, tol=2e-3):
    return len(a) == len(b) and all(abs(p[0] - q[0]) <= tol + 1e-6 * abs(p[0]) and abs(p[1] - q[1]) <= tol + 1e-6 * abs(p[1]) for p, q in zip(a, b))


def same_strokes(lines, text):
    steps = [sorted([a[:2], b[:2]]) for q in text['pieces'] for a, b in zip(q, q[1:])]
    lines = [sorted(e[1]) for e in lines if e[0] == 'LINE']
    if len(steps) != len(lines):
        return False
    for a in steps:
        b = next((b for b in lines if near(a, b) or near(a, b[::-1])), None)
        if not b:
            return False
        lines.remove(b)
    return True


def match(o, pool, blocks, notes):
    t = o['type']
    if t in ('text', 'group'):
        for e in pool:
            if e[0] == 'INSERT' and ('TX' if t == 'text' else 'GR') in e[1]:
                same = [flat(b) for b in blocks[e[1]]]
                inside = same[0] if t == 'group' else next((b for b in same if same_strokes(b, o)), None)
                if inside is None and any('INSERT' == x[0] and 'TX' in x[1] for x in pool if x is not e):
                    continue
                pool.remove(e)
                if len(same) > 1:
                    notes.append(f'{len(same)} blocks have the same name, {e[1]}')
                if t == 'text':
                    if inside is None:
                        notes.append(f'text {bcad.words(o)!r}: the lines in the DXF are not the strokes in the drawing')
                    return True
                left = list(inside)
                for k in o['objects']:
                    if k['type'] == 'text':
                        n = next((x for x in left if x[0] == 'NESTED'), None)
                        if n and same_strokes(flat(n[1]), k):
                            left.remove(n)
                            notes.append('text in a group is a block inside a block, and nothing puts it in place')
                            continue
                    if not match(k, left, blocks, notes):
                        notes.append('in the group, not in the DXF: ' + bcad.line(k, True))
                if left:
                    notes.append(f'in the block of the group only: {[x[0] for x in left]}')
                return True
        return False
    ps = [p[:2] for p in o['points']] if 'points' in o else None
    for e in pool:
        if t == 'circle':
            ok = e[0] == 'CIRCLE' and near(e[1], [o['center'][:2], (o['radius'], 0)])
        elif t == 'arc':
            m, r = circle3(*o['points'])
            ok = e[0] == 'ARC' and near(e[1][:2], [m, (r, 0)], 5e-2)
            if ok:
                ends = [(e[1][0][0] + r * math.cos(math.radians(a)), e[1][0][1] + r * math.sin(math.radians(a))) for a in e[1][2]]
                if not (near(ends, [ps[0], ps[2]], .1) or near(ends, [ps[2], ps[0]], .1)):
                    notes.append(f'arc ends differ: {ends} for {ps}')
        elif t == 'solid':
            ok = e[0] == 'SOLID' and near(sorted(set(e[1])), sorted(ps))
        else:
            ok = e[0] in ('LINE', 'POLYLINE') and near(e[1], ps)
        if ok:
            pool.remove(e)
            if e[3] != o['color']:
                notes.append(f'color {o["color"]} is {e[3]} in the DXF')
            if t != 'solid' and NAMES.get(o['line']) != e[2]:
                notes.append(f'{bcad.LINES[o["line"]]} line is {e[2]!r} in the DXF')
            if t == 'spline':
                notes.append('the spline is a plain polyline through its points in the DXF')
            return True
    return False


def main(paths):
    global wrong
    for p in paths:
        x = os.path.splitext(p)[0]
        x = next((x + s for s in ('.DXF', '.dxf') if os.path.exists(x + s)), None)
        if not x:
            print(p, 'no DXF')
            continue
        with open(p, 'rb') as f:
            layers = bcad.read(f.read())
        blocks, body = entities(x)
        wrong, notes, n = 0, [], 0
        for lay in layers:
            name = lay['name'].decode('cp866')
            pool = flat([e for e in body if dict((c, v) for c, v in e[1:] if c == 8).get(8) == name])
            for o in lay['objects']:
                n += 1
                if not match(o, pool, blocks, notes):
                    notes.append('not in the DXF: ' + bcad.line(o, True).split('\n')[0])
            if pool:
                notes.append(f'only in the DXF: {pool}')
        print(f'{os.path.basename(p)}: {n} objects compared, {wrong} numbers written wrongly' + ''.join('\n    ' + s for s in dict.fromkeys(notes)))


if __name__ == '__main__':
    main(sys.argv[1:])
