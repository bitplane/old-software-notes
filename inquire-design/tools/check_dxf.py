#!/usr/bin/env python3
"""check_dxf.py FINE_FOLDER : each exports/NAME.dxf against projects/NAME.ipf (triangle count and bounding box)."""
import sys, os, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from readproj import read
def items(n):
    for c in n.get('children', []):
        if c['kind'] == 'item': yield c['id']
        yield from items(c)
F = sys.argv[1]; n = 0; bad = []
for f in sorted(glob.glob(F + '/exports/*.dxf')):
    name = os.path.basename(f)[:-4]
    L = [l.strip() for l in open(f, encoding='latin-1')]
    xyz = [[], [], []]; tri = 0
    for c, v in zip(L[::2], L[1::2]):
        if c == '0' and v == '3DFACE': tri += 1
        elif len(c) == 2 and c[0] in '123' and c[1] in '0123': xyz[int(c[0]) - 1].append(float(v))
    p = read(F + '/projects/%s.ipf' % name)
    ms = [p['meshes'][i] for i in items(p['tree'])]
    want = sum(m['faces'] for m in ms)
    box = [(min(m['box'][a][0] for m in ms), max(m['box'][a][1] for m in ms)) for a in range(3)]
    n += 1
    if tri != want or any(abs(box[a][0] - min(xyz[a])) > 1e-3 or abs(box[a][1] - max(xyz[a])) > 1e-3 for a in range(3)):
        bad.append('%s: dxf %d triangles %s, project %d %s' % (name, tri, [(min(q), max(q)) for q in xyz], want, box))
print(n, 'compared,', len(bad), 'differ'); print('\n'.join(bad))
