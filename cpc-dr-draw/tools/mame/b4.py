import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from draw import *
def snapoffline(s):
    grid(s, 3); add(s, 'line'); s.pick(100, 111, 3); s.pick(334, 187, 3); s.done(8)
L = [(1.0, 7.0), (4.0, 9.0)]
m = [(0.5 + 0.25 * i, 8.0 if i % 2 else 9.0) for i in range(25)]
batch('b4', [
 ('new', 'mrk', lambda s: mrkr(s, (3,8))),
 ('from', 'mrkdot', 'mrk', lambda s: strip5(s, 0)),
 ('from', 'mrkplus', 'mrk', lambda s: strip5(s, 1)),
 ('from', 'mrko', 'mrk', lambda s: strip5(s, 3)),
 ('from', 'mrkx', 'mrk', lambda s: strip5(s, 4)),
 ('new', 'mrk3', lambda s: mrkr(s, (2,8), (4,9), (6,8))),
 ('new', 'mrk25', lambda s: mrkr(s, *m)),
 ('new', 'loffgrid', snapoffline),
])
batch('b4b', [
 ('new', 'txt', lambda s: text(s, (2,8), 'Abc 123')),
 ('from', 'txtsimp', 'txt', lambda s: tstyle(s, 1)),
 ('from', 'txtcomp', 'txt', lambda s: tstyle(s, 2)),
 ('from', 'txtital', 'txt', lambda s: tstyle(s, 3)),
 ('from', 'txtred', 'txt', lambda s: colr(s, 2)),
 ('new', 'txtpunct', lambda s: text(s, (0.5,8), '!"#$%&\'()*+,-./:;<=>?@[\\]^_{|}~')),
 ('new', 'txtlong', lambda s: text(s, (0.25,8), 'The quick brown fox jumps over 9876')),
 ('new', 'txtempty', lambda s: text(s, (2,8), '')),
 ('from', 'txtbig', 'txtsimp', lambda s: scal(s, (1.0,6.5), (7.0,9.5))),
 ('from', 'txtmoved', 'txt', lambda s: move(s, (2,8), (3,7))),
])
