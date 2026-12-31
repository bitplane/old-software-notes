import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from draw import *
C = (4.0, 8.0)
zig = [(0.75 + 0.25 * i, 9.0 if i % 2 else 8.0) for i in range(25)]
comb = [(0.75 + 0.25 * i, 9.0 if i % 2 else 8.0) for i in range(24)] + [(6.5, 6.5), (0.75, 6.5)]
batch('b3', [
 ('from', 'f03', 'barbase', lambda s: fill(s, 3)),
 ('new', 'copen', lambda s: circ(s, C, (5.0, 8.0), 0)),
 ('new', 'cfill', lambda s: circ(s, C, (5.0, 8.0), 1)),
 ('new', 'cbig', lambda s: circ(s, C, (6.0, 8.0), 0)),
 ('new', 'a0', lambda s: arc(s, C, (4.0, 6.5), (4.0, 9.5))),
 ('new', 'a270', lambda s: arc(s, C, (4.0, 9.5), (5.5, 8.0))),
 ('new', 'a45', lambda s: arc(s, C, (5.5, 8.0), (5.0, 9.0))),
 ('new', 'a270f', lambda s: arc(s, C, (4.0, 9.5), (5.5, 8.0), 1)),
], dsk='draw.dsk')
batch('b3b', [
 ('new', 'polyl', lambda s: poly(s, (2,7), (5,7), (5,8), (3,8), (3,10), (2,10))),
 ('new', 'polybow', lambda s: poly(s, (2,7), (5,9), (5,7), (2,9))),
 ('new', 'poly26', lambda s: poly(s, *comb)),
 ('new', 'l3', lambda s: line(s, (1,7), (3,9), (5,7))),
 ('new', 'lclosed', lambda s: line(s, (1,7), (3,9), (5,7), (1,7))),
 ('new', 'l25', lambda s: line(s, *zig)),
 ('new', 'ltwo', lambda s: (line(s, (1,9), (4,9)), line(s, (1,7), (4,7)))),
 ('from', 'ldel', 'ltwo', lambda s: delete(s)),
 ('from', 'lundel', 'ltwo', lambda s: (delete(s), undel(s))),
 ('from', 'ldelund', 'ldel', lambda s: undel(s)),
])
