# after a fresh start: load the saved drawing and take its picture
import sys; sys.path.insert(0,__file__.rsplit('/',1)[0])
from film import *
s.pos(); menu(FILE, 43); s.wait(1.0); s.key('Escape'); s.waitv(10); s.type('CHECKERS.MDF', 4); s.wait(0.6); s.key('Return'); s.wait(2.0); park(622, 392); settled(4.0); s.shot('reopened')
