"""flash.py FILM [TURNS] - where and when any place on the screen (of 64x36) turns lighter or darker TURNS times or more within a second (7 is more than three flashes)"""
import subprocess,sys,json
import numpy as np
f=sys.argv[1]; K=int(sys.argv[2]) if len(sys.argv)>2 else 7; W,H=64,36; p=subprocess.Popen(['ffmpeg','-loglevel','error','-i',f,'-an','-vf',f'scale={W}:{H}:flags=area','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE); T=[]; dirn=np.zeros((H,W),int); hi=lo=None
while len(b:=p.stdout.read(W*H*3))==W*H*3:
    x=np.frombuffer(b,np.uint8).reshape(H,W,3)/255.; x=np.where(x<=.04045,x/12.92,((x+.055)/1.055)**2.4)@np.array([.2126,.7152,.0722])
    if hi is None: hi=x.copy(); lo=x.copy()
    up=(x-lo>=.1)&(dirn<=0)&(lo<.8); dn=(hi-x>=.1)&(dirn>=0)&(x<.8); t=up|dn; dirn[up]=1; dirn[dn]=-1; hi=np.where(t,x,np.maximum(hi,x)); lo=np.where(t,x,np.minimum(lo,x)); T.append(t)
T=np.array(T); c=np.cumsum(np.concatenate([np.zeros((1,H,W),int),T]),0); s=c[30:]-c[:-30]; bad=s>=K; k=np.flatnonzero(bad.any(axis=(1,2))); g=np.split(k,np.flatnonzero(np.diff(k)>1)+1) if len(k) else []
for q in g: m=bad[q].any(axis=0); y,x=np.nonzero(m); print('%.1f-%.1f s: %d turns, %.1f%% of the screen, columns %d-%d rows %d-%d'%(q[0]/30,(q[-1]+30)/30,s[q].max(),bad[q].mean(axis=(1,2)).max()*100,x.min(),x.max(),y.min(),y.max()))
print('worst',s.max(),'places',len(g))
