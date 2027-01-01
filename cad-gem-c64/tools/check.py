#!/usr/bin/env python3
"""check.py FINEDIR: read every .seq with cadgem_read, compare with what was typed and with the program's own
point/line list (.list.txt, printed by EDIT > LIST > PRINTER after reopening)."""
import sys, os, re, glob
sys.path.insert(0, sys.argv[2] if len(sys.argv) > 2 else os.path.dirname(os.path.abspath(__file__)))
import cadgem_read

def P(s): return [tuple(float(v) for v in p.split(',')) for p in s.split()]
def L(s): return [tuple(int(v) for v in l.split('-')) for l in s.split()]
def chain(n): return ' '.join('%d-%d' % (i, i+1) for i in range(n))
def ring(n): return ' '.join('%d-%d' % (i, (i+1) % n) for i in range(n))
LINE = '-60,-20,0 60,20,0'
SQ = '-50,-30,0 50,-30,0 50,30,0 -50,30,0'
BOXP = '-40,-30,-20 40,-30,-20 40,30,-20 -40,30,-20 -40,-30,20 40,-30,20 40,30,20 -40,30,20'
BOXL = '0-1 1-2 2-3 3-0 4-5 5-6 6-7 7-4 0-4 1-5 2-6 3-7'
TRI = '-50,40,0 50,40,0 0,-40,0'
ZZ = ' '.join('%d,%d,%d' % (i*4-78, i % 2*60-30, i % 5*10) for i in range(40))
# name: (figure names, points, lines)
typed = {
 'line': (LINE, '0-1'), 'line-x': ('-60,-20,0 61,20,0', '0-1'), 'line-y': ('-60,-20,0 60,21,0', '0-1'),
 'line-z': ('-60,-20,0 60,20,30', '0-1'), 'line-rev': (LINE, '1-0'), 'line-twice': (LINE, '0-1 0-1'),
 'line-dot': ('0,0,0', '0-0'), 'line-extra': (LINE+' 0,50,0', '0-1'), 'points-only': (LINE, ''),
 'axes': ('0,0,0 60,0,0 0,60,0 0,0,60', '0-1 0-2 0-3'),
 'open': ('-90,30,0 -45,-30,0 0,30,0 45,-30,0 90,30,0', chain(4)),
 'closed': ('-90,30,0 -45,-30,0 0,30,0 45,-30,0 90,30,0', ring(5)),
 'triangle': (TRI, ring(3)), 'hexagon': ('60,0,0 30,52,0 -30,52,0 -60,0,0 -30,-52,0 30,-52,0', ring(6)),
 'square': (SQ, ring(4)),
 'hole': ('-60,-60,0 60,-60,0 60,60,0 -60,60,0 -30,-30,0 30,-30,0 30,30,0 -30,30,0', ring(4)+' 4-5 5-6 6-7 7-4'),
 'box': (BOXP, BOXL), 'resaved': (BOXP, BOXL),
 'pyramid': ('-50,40,-50 50,40,-50 50,40,50 -50,40,50 0,-60,0', ring(4)+' 0-4 1-4 2-4 3-4'),
 'limits': ('-99,-99,-99 159,-99,-99 159,99,0 -99,99,0', ring(4)),
 'z-big': ('-50,0,-99 50,0,160', '0-1'), 'zigzag': (ZZ, chain(39)),
 'name-long': (LINE, '0-1'), 'name-diff': (LINE, '0-1'),
 'two-one': (LINE+' '+TRI, '0-1 2-3 3-4 4-2'), 'two-sep': (LINE+' '+TRI, '0-1 2-3 3-4 4-2'),
 'three-sep': (LINE+' '+TRI+' 0,0,0', '0-1 2-3 3-4 4-2 5-5'),
 'edit-add-point': (SQ, ring(4)),  # the added (0,60,0) is lost by the program
 'edit-add-line': (SQ, ring(4)+' 0-2'),
 'edit-del-line': (SQ, '1-2 2-3 3-0'),
}
def listing(path):
    pts, lines, mode = [], [], None
    for t in open(path, encoding='latin-1').read().replace('\r', '\n').split('\n'):
        w = t.split()
        if t.lstrip().startswith('POINT '): mode = 'p'
        elif 'FROM PT' in t: mode = 'l'
        elif mode == 'p' and len(w) == 4: pts.append(tuple(float(v) for v in w[1:]))
        elif mode == 'l' and len(w) == 3: lines.append((int(w[1])-1, int(w[2])-1))
    return pts, lines
d = sys.argv[1]; bad = 0
for f in sorted(glob.glob(d + '/*.seq')):
    n = os.path.basename(f)[:-4]
    figs, pts, lines = cadgem_read.read(f)
    msg = []
    if n in typed:
        if pts != P(typed[n][0]): msg.append('points differ from typed: %s' % pts)
        if lines != L(typed[n][1]): msg.append('lines differ from typed: %s' % lines)
        else: msg.append('= typed')
    lf = f[:-4] + '.list.txt'
    if os.path.exists(lf):
        lp, ll = listing(lf)
        # the printout cuts after 4 decimals; in some runs only the points, or nothing, reached the printer file
        same = len(lp) == len(pts) and all(abs(a-b) < 1.5e-4 for p, q in zip(lp, pts) for a, b in zip(p, q))
        if not lp: msg.append('list empty')
        elif not same or (ll and ll != lines): msg.append('LIST DIFFERS %s %s' % (lp, ll))
        else: msg.append('= list' if ll else '= list (points only)')
    print(n, len(figs), 'fig', len(pts), 'pt', len(lines), 'ln', [x['name'] for x in figs], '; '.join(msg))
