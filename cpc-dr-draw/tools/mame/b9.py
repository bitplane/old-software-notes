import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from draw import *
from disk import disk
l45 = [(0.5 + 0.25 * (i % 23), (9.0 if i % 2 else 8.0) - 1.5 * (i // 23)) for i in range(45)]
def punct(s):
    for y, t in ((9.5, '!"#$%&\'()*+,-./'), (8.5, ':;<=>?@'), (7.5, '[\\]^_{|}~')):
        add(s, 'text'); s.at(0.5, y); s.a('T ' + t, 'W 6'); s.snap('a%d' % int(y)); s.a('K Return', 'Q 10', 'W 5'); s.snap('b%d' % int(y)); s.done(8); s.snap('c%d' % int(y))
def many(s):
    line(s, (0.25,10.0), (0.75,10.0))
    to = [(0.25 + c, 10.0 - 0.25 * r) for r in range(12) for c in range(8)][1:]
    copy(s, (0.25,10.0), *to)
batch('b9', [ ('new', 'punct', punct) ])
batch('b10', [ ('new', 'l45', lambda s: line(s, *l45)) ])
disk('b11.dsk', [])
batch('b11', [ ('new', 'many', many) ], dsk='b11.dsk')
