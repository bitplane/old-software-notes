from rec import *
print(CUR.shape, len(MASK), find())
a=grab(); c0=cpu(); t0=time.time(); n=0; last=a
while time.time()-t0<8:
    time.sleep(0.02); b=grab(); d=np.argwhere((b!=last).any(2))
    if len(d): print(round(time.time()-t0,2), round(cpu()-c0,2), d.min(0), d.max(0)); last=b
shot('a1')
t=time.time(); 
for i in range(10): find()
print('find', (time.time()-t)/10)
start('t'); t=time.time(); go(540,103); print(time.time()-t); shot('a2'); save()
