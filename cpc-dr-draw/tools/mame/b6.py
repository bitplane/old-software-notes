import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from draw import *
from disk import disk
disk('b6.dsk',[W+'/runs/b1/files/LBASE.PIX'])
def many(s):
    line(s, (0.25,10.0), (0.75,10.0))
    to = [(0.25 + c, 10.0 - 0.25 * r) for r in range(16) for c in range(8)][1:]
    copy(s, (0.25,10.0), *to)
def mixed(s):
    line(s, (0.5,10.0), (2.0,9.5), (3.0,10.0)); poly(s, (3.5,9.0), (5.0,10.0), (5.5,9.0))
    bar(s, (6.0,9.0), (8.0,10.0)); fill(s, 7); colr(s, 2)
    circ(s, (1.5,8.0), (2.25,8.0), 0); colr(s, 3)
    arc(s, (4.0,8.0), (5.0,8.0), (3.0,8.0), 1); fill(s, 2); colr(s, 1)
    mrkr(s, (6.0,8.0), (6.5,8.5), (7.0,8.0)); text(s, (1.0,6.0), 'Mixed 1984'); tstyle(s, 2)
def delall(s):
    delete(s)
batch('b6', [
 ('new', 'many', many),
 ('new', 'mixed', mixed),
 ('from', 'alldel', 'lbase', delall),
 ('new', 'twice', lambda s: line(s, (1,9), (4,9))),
 ('again', 'twice', lambda s: line(s, (1,7), (4,7))),
], dsk='b6.dsk')
