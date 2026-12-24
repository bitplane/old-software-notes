"""flash.py FILM - counts flashes: a quarter of the picture turning clearly lighter and back, or darker and back; prints the most in any second, and where"""
import subprocess,sys
import numpy as np
W,H=192,108; p=subprocess.Popen(['ffmpeg','-loglevel','error','-i',sys.argv[1],'-vf',f'scale={W}:{H}:flags=area','-f','rawvideo','-pix_fmt','gray','-'],stdout=subprocess.PIPE); ref=None; n=0; ev=[]; big=[]; l=None
while len(b:=p.stdout.read(W*H))==W*H:
    a=np.frombuffer(b,np.uint8).astype(int)
    if ref is None: ref=a.copy(); way=np.zeros(W*H,int); flips=np.zeros(W*H,int)
    d=a-ref; up=d>25; dn=d<-25
    if up.mean()>.1: ev.append((n,1,round(float(up.mean()),2)))
    if dn.mean()>.1: ev.append((n,-1,round(float(dn.mean()),2)))
    m=up|dn; ref[m]=a[m]; n+=1
f=[]; w=0
for e in ev:
    if e[1]!=w: f.append(e); w=e[1]
print('frames',n,'large changes',[(round(a/30,2),s,q) for a,s,q in f]); print('most changes of direction within a second',max([sum(1 for y in f if x[0]<=y[0]<x[0]+30) for x in f] or [0]),'(two make a flash)')
