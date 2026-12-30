from rec import *
t=time.time(); a=[grab()]
def s(): a.append(grab()); sheet('b6', a, 3); print(len(a), round(time.time()-t), flush=True)
print(find())
if a[0][95:100,470:620].std()>5 or True: press(*M(3),1.0); s()
for p in ('S1','S2','S3'): typ(p,settle=.8)
s(); typ('MID',settle=1.5); s()
key('KP_0',2); key('Return',.5); typ('ai3',settle=4); s()
press(*M(4),1.0); s()
for p in ('W','E','MID'): typ(p,settle=.8)
s()
