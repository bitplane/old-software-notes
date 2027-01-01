# build.py specsmodule [names...]: drawings of one spec file, several per session; solo ones (D[name][1] true) alone.
import sys,importlib,os
from lib import *
from gen import *
mod=importlib.import_module(sys.argv[1]); names=sys.argv[2:] or list(mod.D)
RESET=['Color','Lines','White','Customize','Line_Type','CHECK-LIST SOLID-LINE','Line_Width',N(0),'Draw','Shape']
assert all(len(n)<=8 for n in names),[n for n in names if len(n)>8]
def path(n): return G+'/DRAWINGS/%s.DWG'%n.upper()
groups=[];cur=[]
for n in names:
    solo=len(mod.D[n])>1 and mod.D[n][1]
    if solo:
        if cur: groups.append(cur);cur=[]
        groups.append([n])
    else:
        cur.append(n)
        if len(cur)==8: groups.append(cur);cur=[]
if cur: groups.append(cur)
for g in groups:
    m=[]
    for n in g:
        if os.path.exists(path(n)): os.replace(path(n),W+'/out/'+n+'.old')
        m+=['Files','New_Drawing','YES']+RESET+mod.D[n][0]+['Files','Compress+Save',T(n.upper()+'.DWG')]
    m+=['PROMPT:','" MADE " MACPROMPT','WAIT-FOR-KEY']
    s=Session(m,cycles=40000)
    try:
        t=time.time(); last=time.time(); cnt=0
        while time.time()-last<12 and not os.path.exists(path(g[-1])):
            c=sum(os.path.exists(path(n)) for n in g)
            if c!=cnt: cnt=c; last=time.time()
            time.sleep(0.4)
        wait_stable(0.8,10)
        bad=[n for n in g if not os.path.exists(path(n))]
        if bad: grab(W+'/shots/err_%s.png'%bad[0])
    finally: s.close()
    print(' '.join(n for n in g if n not in bad),('FAIL '+' '.join(bad)) if bad else '',flush=True)
