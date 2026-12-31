import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from draw import *
C = (4.0, 8.0)
zig = [(0.75 + 0.25 * i, 9.0 if i % 2 else 8.0) for i in range(25)]
m = [(0.5 + 0.25 * i, 8.0 if i % 2 else 9.0) for i in range(25)]
comb = [(0.75 + 0.25 * i, 9.0 if i % 2 else 8.0) for i in range(24)] + [(6.5, 6.5), (0.75, 6.5)]
def snapoffline(s):
    grid(s, 3); add(s, 'line'); s.pick(100, 111, 3); s.pick(334, 187, 3); s.done(8)
def punct(s):
    add(s, 'text'); s.at(0.5, 8.5); s.a('T !"#$%&\'()*+,-./', 'W 5'); s.snap('type1'); s.a('K Return', 'Q 8')
    s.at(0.5, 7.5); s.a('T :;<=>?@[\\]^_{|}~', 'W 5'); s.snap('type2'); s.a('K Return', 'Q 8'); s.done(8)
batch('b7', [
 ('new', 'copen', lambda s: circ(s, C, (5.0, 8.0), 0)),
 ('new', 'l25', lambda s: line(s, *zig)),
 ('new', 'mrk25', lambda s: mrkr(s, *m)),
 ('new', 'poly26', lambda s: poly(s, *comb)),
 ('new', 'loffgrid', snapoffline),
])
batch('b7b', [
 ('new', 'txt', lambda s: text(s, (2,8), 'Abc 123')),
 ('from', 'txtsimp', 'txt', lambda s: tstyle(s, 1)),
 ('from', 'txtcomp', 'txt', lambda s: tstyle(s, 2)),
 ('from', 'txtital', 'txt', lambda s: tstyle(s, 3)),
 ('from', 'txtbig', 'txtsimp', lambda s: scal(s, (1.0,6.5), (7.0,9.5))),
 ('new', 'txtpunct', punct),
])
