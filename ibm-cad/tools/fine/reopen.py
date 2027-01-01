# reopen.py name...: open each saved drawing in a fresh session (6 per session), picture it, plot it
import sys,os,shutil
from lib import *
from gen import *
names=sys.argv[1:]
H=G+'/HPGL/HPGL.000'
for i in range(0,len(names),6):
    g=names[i:i+6]; m=[]
    for n in g:
        m+=['Files','Get_Drawing','YES',T(n.upper()+'.DWG'),'YES','PROMPT:','" OPENED %s.DWG " MACPROMPT'%n.upper(),'WAIT-FOR-KEY',
            'Plot',*(['Points'] if n.startswith('pt') else []),'Start_Plot','PROMPT:','" PLOTTED %s " MACPROMPT'%n.upper(),'WAIT-FOR-KEY']
    if os.path.exists(H): os.replace(H,W+'/out/stale.plt')
    s=Session(m,cycles=40000)
    try:
        for n in g:
            if not wait_stable(0.8,30): print('unstable',n)
            grab(W+'/out/%s.png'%n); key()
            t=time.time()
            while not os.path.exists(H) and time.time()-t<8: time.sleep(0.3)
            wait_stable(0.8,30)
            if os.path.exists(H): shutil.move(H,W+'/out/%s.plt'%n); print(n,'ok',flush=True)
            else: print(n,'NOPLOT',flush=True); grab(W+'/shots/plot_%s.png'%n)
            key()
    finally: s.close()
