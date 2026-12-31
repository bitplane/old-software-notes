#!/usr/bin/env python3
"""cmp_dxf.py SKDDIR DXFDIR - checks read_skd.py against the program's own DXF of the same drawing."""
import sys, os, glob, math, collections, read_skd
def ents(p):
    L = open(p, encoding='latin-1', newline='').read().replace('\r\n', '\n').split('\n'); P = [(L[i].strip(), L[i+1]) for i in range(0, len(L)-1, 2)]
    out = []; sec = None; cur = None; blk = None; blocks = {}
    for i, (c, v) in enumerate(P):
        if c == '2' and P[i-1] == ('0', 'SECTION'): sec = v; continue
        if c == '0':
            if v == 'BLOCK': blk = 'new'; cur = [v, []]; continue
            if v == 'ENDBLK': blk = None; cur = None; continue
            cur = [v, []]
            if sec in ('ENTITIES', 'BLOCKS') and v not in ('ENDSEC', 'EOF'): (blocks.setdefault(blk, []) if sec == 'BLOCKS' else out).append(cur)
        elif cur:
            if cur[0] == 'BLOCK' and c == '2': blk = v
            cur[1].append((c, v))
    return out, blocks
def flat(p):
    out, blocks = ents(p); r = []
    def go(es):
        poly = None
        for k, g in es:
            d = collections.defaultdict(list); [d[c].append(v) for c, v in g]; f = lambda *c: [float(d[x][0]) for x in c]
            pr = (int(d['8'][0]) if d['8'] else 0, int(d['62'][0]) if d['62'] else 7, (d['6'] or ['CONTINUOUS'])[0].lower())
            if k == 'INSERT': go(blocks[d['2'][0]]); continue
            if k == 'POLYLINE': poly = [pr, int((d['70'] or ['0'])[0]), []]; continue
            if k == 'VERTEX':
                if not int((d['70'] or ['0'])[0]) & 8: poly[2] += f('10', '20')
                continue
            if k == 'SEQEND': r.append((('curve' if poly[1] & 4 else 'poly') + ('+' if poly[1] & 1 else ''), poly[0], poly[2])); continue
            if k == 'LINE': r.append(('line', pr, f('10','20','11','21')))
            elif k == 'POINT': r.append(('point', pr, f('10','20')))
            elif k == 'CIRCLE': r.append(('circle', pr, f('10','20','40')))
            elif k == 'ARC': r.append(('arc', pr, f('10','20','40')+[x % 360 for x in f('50','51')]))
            elif k == 'TEXT': r.append(('text', pr, f('10','20','40')+[float((d[c] or [v])[0]) for c, v in (('50','0'),('41','1'),('51','0'))], d['1'][0], (d['7'] or ['txt'])[0]))
            elif k == 'SOLID': r.append(('solid', pr, f('10','20','11','21','12','22','13','23')))
            elif k == 'SEQEND' or k == 'ATTDEF': pass
            else: r.append((k, pr, []))
    go(out); fills = {}                                    # a fill is written as SOLIDs: join them, and compare the corners
    for e in [e for e in r if e[0] == 'solid']: r.remove(e); fills.setdefault(e[1], []).extend(e[2])
    return r + [('fill', pr, corners(v)) for pr, v in fills.items()]
def corners(v): return [q for c in sorted(set(zip(v[::2], v[1::2]))) for q in c]
def mine(p):
    r = []; deg = math.degrees
    for e in read_skd.read(p)['entities']:
        pr = (e['layer'], e['colour'], read_skd.LINETYPES[e['linetype']].replace('solid', 'continuous')); n = e['name']
        if n == 'line': r.append((n, pr, e['pts']))
        elif n == 'point': r.append((n, pr, e['pt']))
        elif n == 'circle': r.append((n, pr, e['centre_r']))
        elif n == 'arc': a = e['centre_r_a0_a1_rad']; r.append((n, pr, a[:3]+[deg(x) % 360 for x in a[3:]]))
        elif n in ('polygon', 'polyline', 'curve', 'closed-curve'): r.append((('curve' if 'curve' in n else 'poly')+('+' if n in ('polygon', 'closed-curve') else ''), pr, e['pts']))
        elif n == 'text': r.append((n, pr, e['insert']+[e['height'], deg(e['angle_rad']), e['width_factor'], deg(e['oblique_rad'])], e['text'], e['font']))
        elif n == 'dimension':
            b = e['arrow_barbs']; q = e['dimline']; r += [('line', pr, b[i:i+2]+q[j:j+2]) for i, j in ((0,0),(2,0),(4,2),(6,2))]
            r += [('arc', pr, e[k][:3]+[deg(x) % 360 for x in e[k][3:]]) for k in ('arc1', 'arc2')] if e['angular'] else [('line', pr, e[k]) for k in ('dimline', 'ext1', 'ext2')]
            r.append(('text', pr, e['text_at']+[e['text_height'], deg(e['text_angle_rad']), 1, 0], e['text'], e['font']))
        elif n == 'fill': r.append(('fill', pr, corners(e['pts'])))
        elif n in ('plot-box', 'clip-box', 'group-begin', 'group-end'): pass
        else: r.append((n, pr, []))
    return r
near = lambda a, b: len(a) == len(b) and all(abs(x-y) <= 5e-3+2e-6*abs(x) or abs(abs(x-y)-360) < 5e-3 for x, y in zip(a, b))
if __name__ == '__main__':
    ok = 0
    for s in sorted(glob.glob(sys.argv[1]+'/*,de9')):
        n = os.path.basename(s)[:-4]; x = sys.argv[2]+'/'+n+',dea'
        if not os.path.exists(x): print(n, 'no DXF'); continue
        A = mine(s); B = flat(x); left = []
        for a in A:
            for b in B:
                if a[0] == b[0] and a[1] == b[1] and near(a[2], b[2]) and a[3:] == b[3:]: B.remove(b); break
            else: left.append(a)
        if left or B: print(n, 'READER', left[:3], 'DXF', B[:4], len(B))
        else: ok += 1
    print(ok, 'agree')
