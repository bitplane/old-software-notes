"""flash.py FILM - on the emulator machine: how much of the picture flashes, and how often in one second. A flash is a tenth of full light up and down again. More than 3 in a second over a quarter of the picture is too much"""
import subprocess,sys
import numpy as np
w,h=64,36; p=subprocess.run(['ffmpeg','-loglevel','error','-i',sys.argv[1],'-vf',f'scale={w}:{h}:flags=area','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
x=np.frombuffer(p,np.uint8).reshape(-1,h*w,3).astype(np.float32)/255; x=np.where(x<=.04045,x/12.92,((x+.055)/1.055)**2.4)@np.array([.2126,.7152,.0722],np.float32); N=len(x)
ref=x[0].copy(); d=np.zeros(w*h,int); TU=np.zeros((N,w*h),np.uint8)       # TU: where and when a place turned from lighter to darker or back
for n in range(1,N):
    up=(x[n]-ref>=.1); dn=(ref-x[n]>=.1); TU[n]=(up&(d==-1))|(dn&(d==1))|((up|dn)&(d==0)); s=np.where(up,1,np.where(dn,-1,0)); d=np.where(s!=0,s,d); ref=np.where(s!=0,x[n],np.where(d>0,np.maximum(ref,x[n]),np.where(d<0,np.minimum(ref,x[n]),x[n])))
c=np.cumsum(TU.astype(np.int32),axis=0); c=c[30:]-c[:-30]       # turns at each place in each second; two make a flash
for k in (2,3,4):
    a=(c>=2*k).mean(axis=1).copy(); o=[]
    for _ in range(5): n=int(a.argmax()); o.append(f'{a[n]*100:.1f}% at {n/30:.1f} s'); a[max(0,n-60):n+60]=0
    print(k,'flashes in a second or more, the largest parts of the picture:',', '.join(o))
