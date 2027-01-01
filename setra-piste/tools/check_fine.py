#!/usr/bin/env python3
"""check_fine.py DIR : compare what piste_read.py finds in testdata/fine with the values that were typed."""
import sys, os, glob, re, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from piste_read import read
D = sys.argv[1]; bad = []; n = 0
def eq(a, b): return abs(a - b) <= max(1e-3, abs(b) * 1e-7)
def chk(f, what, got, want):
    global n; n += 1
    if got is None or len(got) != len(want) or not all(eq(g, w) for g, w in zip(got, want)): bad.append((f, what, got, want))
num = r'^-?\d+(\.\d+)?$'
for f in sorted(glob.glob(D + '/*.d?p') + glob.glob(D + '/*.dpl')):
    base = os.path.splitext(f)[0]; h = base + ('.Hap' if f.endswith('dap') else '.Hpl')
    cmds = open(h, encoding='cp1252').read().splitlines()
    if base.endswith('plan-many'): cmds = open(D + '/many.CAP').read().splitlines()
    r = read(f); P = r.get('points') or r.get('points_s_z')
    ren = {c.split()[1]: c.split()[2] for c in cmds if c.startswith('REN ')}
    gone = {c.split()[1] for c in cmds if c.startswith('EFE ')}
    for c in cmds:
        w = c.split()
        if not w: continue
        if w[0] == 'POI' and len(w) == 4 and re.match(num, w[2]) and re.match(num, w[3]):
            name = ren.get(w[1], w[1])
            if name in gone: n += 1; bad.extend([(f, 'erased point still listed', name, '')] if name in P else [])
            else: chk(f, w[1], P.get(name), [float(w[2]), float(w[3])])
        elif w[0] == 'DIS' and re.match(num, w[2]):
            v = r['distances'].get(w[1]); chk(f, w[1], None if v is None else [v], [float(w[2])])
        elif w[0] == 'CER' and len(w) == 4:
            c_ = r['circles_x_y_r'].get(w[1]); chk(f, w[1], c_, list(P[w[2]]) + [r['distances'][w[3]]])
        elif w[0] == 'DRO' and w[2] in P and w[3] in P:
            a, b, cc = r['lines_abc'][w[1]]
            chk(f, w[1], [a*P[k][0] + b*P[k][1] + cc for k in (w[2], w[3])], [0, 0])
        elif w[0] == 'GIS':
            v = r['bearings_trig_grades'].get(w[1]); chk(f, w[1], None if v is None else [v], [100 - float(w[2])])
        elif w[0] == 'PAR':
            p_ = r['parabolas_s_z_r'].get(w[1]); chk(f, w[1], None if p_ is None else [p_[2]], [r['distances'][w[4]]])
for f in sorted(glob.glob(D + '/sem-*.SEM')):
    want = [[float(x) for x in l.split()] for l in open(f[:-4] + '.xyz').read().splitlines()]
    r = read(f); chk(f, 'count', [r['count']], [len(want)])
    for i, (g, w) in enumerate(zip(r['points'], want)):
        if not (eq(g[0], w[0]) and eq(g[1], w[1]) and abs(g[2] - w[2]) < 1e-3): bad.append((f, i, g, w))
    n += len(want)
T = {'base': {}, 'width4': {'carriageway_L': 4}, 'shoulder': {'shoulder_L_P': (1.5, -4)}, 'shoulder-p2': {'shoulder_L_P': (1.5, -2)},
     'cut': {'cut_L_P': (10, 66)}, 'fill': {'fill_L_P': (10, -66)}, 'assise': {'subbase_E': .5}, 'assise08': {'subbase_E': .8},
     'full': {'shoulder_L_P': (1.5, -4), 'cut_L_P': (10, 66), 'fill_L_P': (10, -66), 'subbase_E': .5}, 'two': {}, 'name': {'name': 'AUTRE'}}
for k, v in T.items():
    r = read(f'{D}/typ-{k}.typ')
    base = {'name': 'T1', 'carriageway_L': 3.5, 'shoulder_L_P': (0, 0), 'cut_L_P': (0, 0), 'fill_L_P': (0, 0), 'subbase_E': 0, **v}
    for key, w in base.items():
        g = r[0][key]
        if key == 'name': n += 1; bad.extend([] if g == w else [(k, key, g, w)])
        else: chk(k, key, list(g) if isinstance(g, tuple) else [g], list(w) if isinstance(w, tuple) else [w])
    if k == 'two': chk(k, 'second', [r[1]['carriageway_L']], [5])
PIS = {'line': [0, 50, 100], 'line-step25': [0, 25, 50, 75, 100], 'line-title': [0, 50, 100], 'line-first1001': [0, 50, 100]}
for k, st in PIS.items():
    r = read(f'{D}/pis-{k}.PIS'); chk(k, 'stations', [s['s'] for s in r['sections']], st)
    chk(k, 'x', [s['x'] for s in r['sections']], st)
    chk(k, 'first', [r['first_profile']], [1001 if 'first' in k else 1])
    n += 1; want = 'Autre titre' if 'title' in k else 'Essai droite'
    if r['title'] != want: bad.append((k, 'title', r['title'], want))
for k, want in {'terr1': [(-50, 100), (-10, 100), (50, 100)], 'terr1-z102': [(-50, 102), (-10, 102), (50, 102)],
                'terr3': [(-10, 100), (0, 100.5), (10, 101)]}.items():
    r = read(f'{D}/pis-{k}.PIS'); g = r['sections'][2].get('ground_offset_z', [])
    chk(k, 'ground', [v for p in g for v in p], [v for p in want for v in p])
    if k == 'terr3': n += 1; bad.extend([] if r['sections'][2]['existing_carriageway_segments'] == [1] else [(k, 'C', r['sections'][2])])
chk('levels', 'project_z', [s['project_z'] for s in read(D + '/pis-levels.PIS')['sections']], [102, 102.5, 103])
pts = [l.split() for l in open(D + '/pis-sem-points.txt').read().splitlines() if l.strip()]
for i, s in enumerate(read(D + '/pis-sem.PIS')['sections']):
    want = sorted((-float(p[2]), float(p[3])) for p in pts if int(p[0]) // 100 == i + 1)
    chk('sem', f'section {i+1}', [v for p in sorted(s['ground_offset_z']) for v in p], [v for p in want for v in p])
print(n, 'checks,', len(bad), 'differ')
for b in bad[:25]: print(' ', *[str(x).replace(D + '/', '') for x in b])
