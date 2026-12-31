#!/usr/bin/env python3
"""mkreadme.py : write new/testdata/fine/README.md and points.txt from spec.py and the files that are there."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from spec import D
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from knit_read import read, real, NotAPattern
F = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../testdata/fine')
rows, pts, missing = [], [], []
for n, d in D.items():
    f = F+'/%s.pattern' % n
    if not os.path.exists(f): missing.append(n); continue
    try:
        p = read(f)
        size = '%s pts' % '/'.join(str(len(q['points'])) for q in p['pieces'])
        u = 'inch' if d['unit'] == 'i' else 'cm'
        pts.append('== %s: header %g %g %g' % (n, p['grid_step'], p['stitches_per_unit'], p['rows_per_unit']))
        for q in p['pieces']:
            pts.append('%s mirror %d top %g; screen: %s' % (q['name'], -q['mirror'], q['top_index'], ' '.join('%g,%g' % (x, y) for x, y in q['points'])))
            pts.append('  %s: %s' % (u, ' '.join('%.2f,%.2f' % xy for xy in real(p, q))))
    except NotAPattern as e:
        size = 'no data'
    pair = '' if not d['pair'] else '%s: %s' % (d['pair'], d['diff'])
    what = d['diff'] if not d['pair'] else ''
    pic = 'pictures/%s.png' % n if os.path.exists(F+'/pictures/%s.png' % n) else '-'
    rows.append('| %s | %s | %s | %s | %s |' % (n, what or ('pair of ' + pair), size, pic, 'no: "Type mismatch at line 2830" (that is the picture)' if d.get('abandon') else 'yes'))
head = open(os.path.dirname(os.path.abspath(__file__))+'/readme_head.md').read()
open(F+'/README.md', 'w').write(head + '\n| File | What is in it / what differs | Points back/front/sleeve | Picture | Opened again |\n|---|---|---|---|---|\n' + '\n'.join(rows) + '\n'
    + open(os.path.dirname(os.path.abspath(__file__))+'/readme_tail.md').read())
open(F+'/points.txt', 'w').write('\n'.join(pts)+'\n')
print(len(rows), 'rows; missing', missing)
