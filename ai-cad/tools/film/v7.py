from rec import *
for c in 'ai3': key(c)
key('Return', 3.0); wait(1)
start('circ'); wait(0.3); press(*M(3), 2.0); wait(0.5)
for p in ('S1','S2','S3'): typ(p, settle=1.0)
wait(1.0)
for c in 'MID': key(c, 0.2)
wait(0.5); enter(2.0); wait(1); save(); shot('v7')
