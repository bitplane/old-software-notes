from rec import *
start('perp'); wait(0.3); press(*M(4), 2.0); wait(0.5)
for p in ('W','E','MID'): typ(p, settle=1.0)
wait(2.0); save(); shot('v8')
