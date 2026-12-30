from rec import *
a=[]
def s(): a.append(grab()); sheet('v6', a, 3)
for c in 'aicad': key(c)
key('Return', 3.0); wait(1); s()
start('tocalc'); wait(0.3); press(*M(2), 3.0); wait(1); save(); s()
