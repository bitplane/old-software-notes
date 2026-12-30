import sys; sys.path.insert(0, sys.path[0])
from hand import *
h = Hand(); h.quick=.6
h.click(271,235); h.wait(2.5); h.shot('a'); h.key('Return'); h.wait(3); h.shot('b'); h.wait(1)
h.key('F10'); h.wait(2.5); h.shot('c')
