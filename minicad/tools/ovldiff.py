#!/usr/bin/env python3
"""What each overlay (workspace) adds to or lacks from 7STANDRD: menu commands and tools. usage: ovldiff.py OVERLAYDIR"""
import sys, os, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rsrc import read
from menus import menus
def sets(p):
    r = read(p); m = set()
    for mid, (_, title, items) in menus(r).items():
        for n, _x in items:
            if n != '-' and not n.startswith('##'): m.add(title + '>' + n)
    t = {d[3:3+d[2]].decode('mac_roman') for _, _, d in r['TOOL']}
    return m, t
base = sets(os.path.join(sys.argv[1], '7STANDRD.OVL'))
for p in sorted(glob.glob(os.path.join(sys.argv[1], '*.OVL'))):
    if p.endswith('7STANDRD.OVL'): continue
    m, t = sets(p)
    print('## ' + os.path.basename(p)[:-4])
    for label, v in (('menu commands added', m - base[0]), ('menu commands missing', base[0] - m), ('tools added', t - base[1]), ('tools missing', base[1] - t)):
        if v: print('- %s: %s' % (label, '; '.join(sorted(v))))
