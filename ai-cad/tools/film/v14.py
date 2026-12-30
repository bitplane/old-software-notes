from rec import *
a=[]
def s(): a.append(grab()); sheet('v14', a, 3)
start('trav2'); wait(0.3); typ('MID', settle=1.0); typ('S1', settle=1.0); s()
for i in range(8):
    for q in ('P%d'%(i+1), str(45*i), '7.20'): typ(q, settle=0.55)
    wait(0.3)
    if i in (1,7): s()
save()
start('reg2'); press(*F(7), 1.5); wait(0.3); press(*F(5), 2.5); wait(1.0); save(); s()
press(*F(10), 2.5)
for c in 'aicad': key(c)
key('Return', 3.0); wait(1); s()
