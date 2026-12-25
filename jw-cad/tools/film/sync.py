"""sync.py FILM - is the picture where the timeline says? Takes moments when something moves, and looks for each film frame in the raw recording around the planned place"""
import os,subprocess,sys; sys.path.insert(0,os.path.expanduser('~/tmp/jw-cad-film/film'))
import numpy as np, plan, stills
f=sys.argv[1]; tl,v,T=stills.whole_film(); W,H=320,240; lap={}
def get(path,a,n,vf): 
    b=subprocess.run(['ffmpeg','-loglevel','error','-ss',f'{max(0,a):.4f}','-i',path,'-frames:v',str(n),'-vf',vf+f'scale={W}:{H}:flags=area','-f','rawvideo','-pix_fmt','gray','-'],capture_output=True).stdout; return np.frombuffer(b,np.uint8).reshape(-1,H,W).astype(np.int16)
E=[]; rng=np.random.default_rng(1); C=[p for p in tl if not p[0].startswith('*') and p[4]-p[3]>.5 and 0<(p[2]-p[1])/(p[4]-p[3])<4]
for k in rng.permutation(len(C))[:60]:
    sc,a,b,s,e=C[k]; sp=(b-a)/(e-s); t=round((s+(e-s)*rng.uniform(.2,.8))*30)/30; u=a+(b-a)*(t-s)/(e-s)
    if any(x<=u<y for x,y,_ in lap.setdefault(sc,plan.lapses(sc))): continue
    im=get(f,t+.001,1,'crop=1280:960:320:0,')[0]; a0=max(0,u-1.2*sp); d=np.minimum(*[np.abs(get(f'{plan.R}rec/{sc}.mkv',a0,int(2.4*sp*30)+2,f'scale=1280:960:flags=neighbor,')-im).mean(axis=(1,2)) for h in (960,960)]); ok=np.flatnonzero(d<=d.min()+.05); 
    if len(ok)>.5*len(d): continue      # nothing moves here
    w=a0+ok/30; q=w[np.abs(w-u).argmin()]; E.append((round((q-u)/sp,2),sc,round(t,1),round(float(d.min()),2)))
E.sort(); print(len(E),'moments; film picture against plan, seconds:',E[:6],'...',E[-6:]); x=np.array([q[0] for q in E]); print('middle %.3f, within a tenth of a second: %d of %d, largest %.2f'%(np.median(x),(abs(x)<=.1).sum(),len(x),abs(x).max()))
