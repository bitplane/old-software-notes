import sys; sys.path.insert(0, sys.path[0])
from hand import *
h = Hand(); h.quick=.6
h.rec(); h.key('Return'); h.wait(3); h.shot('a')
if '-l' in sys.argv: sys.exit()
def P(x,y): return -65.7+9.892*x, 150-9.892*y
for i in range(14): h.press(3); h.wait(.2)
E = [(31, -3.5), (50, -10), (53, -17), (56, -13), (58, -9), (60, -13), (63, -17), (66, -10), (68, -3.5), (70, 0), (41, 3.5), (9.2, 8.5)]
for p in E: h.click(*P(*p)); h.wait(.4)
h.shot('b')
h.key(';'); h.wait(1); h.type('dat/key',.1); h.key('Return'); h.wait(2.5); h.shot('c')
h.click(359,226); h.wait(2.5); h.shot('d')
