from rec import *
t=time.time(); a=[]
def s(): a.append(grab()); sheet('b5', a, 3); print(len(a), round(time.time()-t))
key('KP_5',1.5); s(); key('KP_0',3); s()
key('Return',.5); typ('ai3',settle=4); s()
press(*M(3),1.5); s()
for p in ('S1','S2','S3'): typ(p,settle=1)
s(); typ('MID',settle=1.5); s()
key('KP_0',3); key('Return',.5); typ('ai3',settle=4); s()
press(*M(4),1.5); s()
for p in ('W','E','MID'): typ(p,settle=1)
s()
