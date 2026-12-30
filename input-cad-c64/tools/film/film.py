# film.py CH...  record chapters of script.py: every television picture, with keys, line starts and camera moves -> rec/CH.*
import os, sys, json, zlib, wave, time
import engine, script
from engine import *
engine.K.update(QUOTE=0x22,SLASH=0x2f)
for ch,snap,lines in script.C:
    if ch not in sys.argv[1:]: continue
    e=Eng(snap,ch=='a'); os.makedirs(W+'/rec',exist_ok=True); out=open(W+'/rec/%s.pic'%ch,'wb')
    idx=[]; seen={}; T0=time.time()
    def rec(s):
        p=s.pic(); h=hash(p)
        if h not in seen: z=zlib.compress(p,1); seen[h]=(out.tell(),len(z)); out.write(z)
        idx.append(seen[h])
    e.rec=rec; e.keys=[]; f0=0; cams=[]; starts=[]; over=[]
    def key(n):
        e.key(n); e.keys[-1]=(kf,n)
    for i,text,act in lines:
        w=wave.open(W+'/voice/%s.wav'%i); L=w.getnframes()/w.getframerate(); s=len(idx); starts.append((i,s)); gap=.45; e.pace=.1; late=[]
        now=lambda: (len(idx)-s)/e.hz
        for a in act.split():
            k,_,v=a.partition(':')
            if a[0]=='@':
                d=float(a[1:])-now()
                if d>0: e.wait(d)
                elif d<-.25: late.append((a,round(-d,1)))
            elif k=='z': cams.append((len(idx),[float(x) for x in v.split(',')]))
            elif k=='gap': gap=float(v)
            elif k=='free': e.rec=None; e.free(*[int(x,16) for x in v.split(',')]); e.rec=rec
            elif k=='disk': e.rec=None; e.disk(); e.rec=rec
            elif k=='x': e.rec=None; e.wait(float(v)); e.rec=rec
            elif k=='p' and v: e.pace=float(v)
            elif k=='w' and v: e.wait(float(v))
            elif k=='t' and v:
                for c in v:
                    kf=len(idx); key('SPACE' if c=='_' else c)
                    if len(set(v))>1: e.keys.pop()
            else:
                n,_,c=a.partition('*')
                for j in range(int(c or 1)): kf=len(idx); key(n)
        d=L+gap-now(); print(i,'voice %.1f'%L,'spare %.1f'%d,'late',late,flush=True)
        if d>0: e.wait(d)
        e.shot('L'+i)
    out.close(); e.rec=None
    json.dump(dict(hz=e.hz,idx=idx,keys=e.keys,cams=cams,starts=starts,pal=e.m.pal()),open(W+'/rec/%s.json'%ch,'w'))
    e.wait(.2) if ch!='a' else e.free(0x314,0x88); e.m.snap('ch_%s.vsf'%ch); e.close(); e.m.s.close(); print(ch,len(idx)/e.hz,'s of film in',round(time.time()-T0),'s')
