#!/usr/bin/env python3
"""check_fine.py : read every file in ../../testdata/fine and compare it with what was typed (the list below)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from readcrd import read_crd, read_po
F = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../testdata/fine')
A, B, C, D = (20, 30, 50), (120, 30, 50), (120, 100, 50), (20, 100, 50)
O = (0, 0, 0)
RECT = [A, B, C, D, A]
def raised(entries, n, dz):
    """the h key: copy the last n entries dz higher, then one upright per entry"""
    last = entries[-n:]
    up = lambda p: p if p == O else (p[0], p[1], p[2] + dz)
    out = entries + [O] + [up(p) for p in last] + [O]
    for p in last:
        out += [p, up(p), O]
    return out[:-1]
def lines(y, z=50):
    return [(20, y, z), (120, y, z)]
def merged(a, b):
    return a + [O] + b
many = raised(raised(raised(RECT, 5, 20), 26, 30), 80, 40)
house = raised(RECT, 5, 60) + [O, (20, 65, 150), (120, 65, 150), O, (20, 30, 110), (20, 65, 150), (20, 100, 110), O,
                              (120, 30, 110), (120, 65, 150), (120, 100, 110), O, (60, 100, 50), (60, 100, 90), (80, 100, 90), (80, 100, 50)]
two = raised(raised([A, B], 2, 40) + [O], 12, 60)
CRD = {
    'empty': [], 'end-only': [O], 'point': [(100, 50, 50)], 'point-twice': [(100, 50, 50)] * 2,
    'line': [A, B], 'line-end-x130': [A, (130, 30, 50)], 'line-y80': lines(80), 'line-z90': lines(30, 90),
    'line-reversed': [B, A], 'line-ended': [A, B, O], 'line-ended-twice': [A, B, O, O],
    'polyline-open': [A, B, C], 'polyline-point-removed': [A, B], 'triangle': [A, B, (70, 100, 50), A], 'rectangle': RECT,
    'lines-two': [A, B, O] + lines(80), 'line-through-origin': [A, B, O] + lines(80),
    'coords-zero': [(0, 0, 50), (50, 0, 0), (0, 50, 0), (0, 0, 50)], 'coords-largest': [(1, 1, 1), (199, 199, 318)],
    'raise-wall': raised([A, B], 2, 40), 'raise-wall-20': raised([A, B], 2, 20), 'raise-box': raised(RECT, 5, 60),
    'raise-box-after-star': raised(RECT + [O], 6, 60), 'raise-part': raised([A, B, C], 2, 40),
    'raise-zero': raised([A, B], 2, 0), 'raise-negative': raised([A, B], 2, -80), 'raise-fraction': raised([A, B], 2, 12.5),
    'raise-tiny': raised([A, B], 2, 0.001), 'raise-large': raised([A, B], 2, 100000), 'raise-twice': two,
    'merge': merged([A, B], lines(80)), 'merge-itself': merged([A, B], [A, B]), 'house': house, 'many': many,
}
BASE = dict(zip('AL BE GA PH XV YV ZV VIEW'.split(), (90, 35, 0, 10, -290, 770, 130, 0)))
PO = {'default': {}, 'al120': {'AL': 120}, 'al60': {'AL': 60}, 'al95': {'AL': 95}, 'be65': {'BE': 65}, 'be-minus25': {'BE': -25},
      'be395': {'BE': 395}, 'ga30': {'GA': 30}, 'ga-minus30': {'GA': -30}, 'ph40': {'PH': 40}, 'ph-minus20': {'PH': -20},
      'xv-190': {'XV': -190}, 'xv-280': {'XV': -280}, 'yv870': {'YV': 870}, 'zv230': {'ZV': 230},
      'view1': {'VIEW': 1}, 'view2': {'VIEW': 2}, 'view3': {'VIEW': 3}, 'view4': {'VIEW': 4}}
bad = 0
for name, want in CRD.items():
    n, got, extra = read_crd(f'{F}/{name}.crd')
    ok = n == len(want) and all(all(abs(a - b) < 1e-9 for a, b in zip(p, q)) for p, q in zip(got, want))
    if not ok or extra != (['0,0,0'] if name == 'empty' else []):
        bad += 1
        print('DIFFERS', name, n, len(want), extra, got[:12])
for name, change in PO.items():
    got = read_po(f'{F}/{name}.po')
    if got != {**BASE, **change}:
        bad += 1
        print('DIFFERS', name, got)
seen = {f for f in os.listdir(F) if f.endswith(('.crd', '.po'))}
listed = {n + '.crd' for n in CRD} | {n + '.po' for n in PO}
print(f'{len(CRD)} .crd and {len(PO)} .po checked, {bad} differ; unlisted: {sorted(seen - listed)}')
