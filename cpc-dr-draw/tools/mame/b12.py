import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from draw import *
import subprocess, glob
from disk import disk
def many(s):
    line(s, (0.25,10.0), (0.75,10.0))
    to = [(0.25 + c, 10.0 - 0.25 * r) for r in range(12) for c in range(8)][1:]
    copy(s, (0.25,10.0), *to)
def punct(s):
    add(s, 'text')
    for y, t in ((9.5, '"#$%&\'()*+,-./'), (8.5, ':;<=>?@'), (7.5, '[\\]^_{|}~')):
        s.at(0.5, y); s.a('T ' + t, 'W 6', 'K Return', 'Q 10', 'W 3')
    s.done(8)
batch('b12', [ ('new', 'punct', punct) ])
keep = [f for f in sorted(glob.glob(W + '/base/*')) if not os.path.basename(f).startswith(('FONT', 'DRMSG80'))]
subprocess.run(['python3','-B','-I',W+'/tools/put.py',W+'/draw.dsk',W+'/many.dsk'] + keep, check=True)
batch('b13', [ ('new', 'many', many) ], dsk='many.dsk')
s = S(); s.cre('full'); many(s); s.home(); s.done(8); s.home(); s.m1(3, 4); s.snap('s1'); s.a('K Return', 'Q 20', 'W 10'); s.snap('s2')
disk('full.dsk', []); run('b14', s, dsk='full.dsk')
