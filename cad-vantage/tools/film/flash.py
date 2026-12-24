"""flash.py FILM - looks for flashes: parts of over 10% of the picture whose brightness goes up and down by over 10%, and how many in any second"""
import subprocess,sys
import numpy as np
w,h=192,108; p=subprocess.Popen(['ffmpeg','-loglevel','error','-i',sys.argv[1],'-vf',f'scale={w}:{h}:flags=area,format=gray','-f','rawvideo','-'],stdout=subprocess.PIPE)
F=np.frombuffer(p.stdout.read(),np.uint8).reshape(-1,h,w).astype(int); print(len(F),'frames')
last=np.zeros((h,w),int); ref=F[0].copy(); ev=[]
for n in range(1,len(F)):
    d=F[n]-ref; up=d>25; dn=d<-25; a=((up&(last<0))|(dn&(last>0))).mean()     # turned back the other way
    last[up]=1; last[dn]=-1; ref[up|dn]=F[n][up|dn]
    if a>.1: ev.append((n/30,round(a,2)))
print('big reversals',len(ev)); m=max(((sum(1 for y,_ in ev if x<=y<x+1),round(x,1)) for x,_ in ev),default=0); print('most in one second (reversals)',m); print([(int(t//60),round(t%60,1),a) for t,a in ev][:60])
