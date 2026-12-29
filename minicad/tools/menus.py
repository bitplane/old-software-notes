#!/usr/bin/env python3
"""List menus and tools of a MiniCAD overlay (workspace). usage: menus.py FILE.OVL [menus|tools]"""
import sys, struct, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rsrc import read

def mm(d):
    mid = struct.unpack_from('>H', d, 0)[0]
    p = 14
    title = d[p+1:p+1+d[p]].decode('mac_roman'); p += 1 + d[p]
    items = []
    while p < len(d) and d[p]:
        n = d[p+1:p+1+d[p]].decode('mac_roman'); p += 1 + d[p]
        items.append((n, d[p:p+8])); p += 8
    return mid, title, items

def menus(r):
    all_ = {}
    for rid, _, d in r['MMNU']:
        all_[rid] = mm(d)
    return all_

def show(r, mid, all_, depth, seen):
    _, title, items = all_[mid]
    for n, x in items:
        cmd = struct.unpack_from('>h', x, 0)[0]
        key = x[4]
        s = '  ' * depth + n
        sub = None
        if key == 0x1b:
            sub = struct.unpack_from('>H', x, 5)[0]
            if sub not in all_: sub = x[5]
        elif key:
            s += '   [Ctrl+%s%s]' % ('Shift+' if x[3] & 0x20 else '', chr(key))
        print(s + ('' if not sub else '  >') + '   {%d %s}' % (cmd, x[2:].hex()))
        if sub and sub in all_ and sub not in seen:
            show(r, sub, all_, depth+1, seen | {sub})

if __name__ == '__main__':
    r = read(sys.argv[1]); what = sys.argv[2] if len(sys.argv) > 2 else 'menus'
    if what == 'menus':
        all_ = menus(r)
        bar = r['MBAR'][0][2]
        ids = struct.unpack('>%dH' % ((len(bar)-2)//2), bar[2:])
        for i in ids:
            if i in all_:
                print('== %s (menu %d)' % (all_[i][1], i)); show(r, i, all_, 1, {i})
            else: print('== menu %d not in file' % i)
    else:
        for rid, rn, d in sorted(r['TOOL']):
            print(rid, repr(d[2:3+d[2]][1:].decode('mac_roman')), d[:2].hex(), d[34:].hex(), '|', rn)
