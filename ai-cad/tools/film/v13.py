from rec import *
a=[]
def s(): a.append(grab()); sheet('v13', a, 3)
press(*M(1), 3.0); wait(0.5); s()
press(*M(0), 3.0); wait(0.5); s()
for c in 'ai21': key(c)
key('Return', 3.0); wait(1.5); s()
