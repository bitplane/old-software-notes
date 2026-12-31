import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from draw import *
L = [(1.0, 7.0), (4.0, 9.0)]
batch('b1', [
 ('new', 'empty', lambda s: None),
 ('new', 'lbase', lambda s: line(s, *L)),
 ('from', 'ldots', 'lbase', lambda s: strip5(s, 2)),
 ('from', 'ldashdot', 'lbase', lambda s: strip5(s, 3)),
 ('from', 'ldash2', 'lbase', lambda s: strip5(s, 4)),
 ('from', 'lcol0', 'lbase', lambda s: colr(s, 0)),
 ('from', 'lcol3', 'lbase', lambda s: colr(s, 3)),
 ('from', 'lcol7', 'lbase', lambda s: colr(s, 7)),
 ('from', 'lmoved', 'lbase', lambda s: move(s, (1.0, 7.0), (3.0, 6.0))),
 ('from', 'lcopied', 'lbase', lambda s: copy(s, (1.0, 7.0), (3.0, 6.0))),
])
