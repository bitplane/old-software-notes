"""thin.py FILM - counts, for each small spot (8x8 of 1920x1080), how often it goes bright-dark-bright within one second, also for thin lines, and lists the seconds with much blue (text screens)"""
import subprocess,sys
import numpy as np
W,H=240,135
p=subprocess.Popen(['ffmpeg','-loglevel','error','-i',sys.argv[1],'-vf','scale=240:135:flags=area','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE)
ref=None; ev=[]; worst=[]; blue=[]; n=0
while len(q:=p.stdout.read(W*H*3))==W*H*3:
    x=np.frombuffer(q,np.uint8).reshape(H,W,3).astype(np.int16); y=x.max(2)
    if ((x[...,2]>110)&(x[...,0]<60)&(x[...,1]<60)).mean()>.05: blue.append(n)
    if ref is None: ref=y.copy(); d=np.zeros((H,W),int)
    up=(y-ref>14); dn=(ref-y>14); turn=(up&(d!=1))|(dn&(d!=-1)); d[up]=1; d[dn]=-1
    # follow the extreme in the current direction
    ref=np.where(up|dn,y,np.where(d==1,np.maximum(ref,y),np.where(d==-1,np.minimum(ref,y),ref)))
    ev.append(turn); ev=ev[-30:]; c=sum(e.astype(int) for e in ev); worst.append((int(c.max()),int((c>=7).sum()))); n+=1
r=[]
for i,(m,k) in enumerate(worst):
    if m>=7:
        if r and i-r[-1][1]<=15: r[-1][1]=i; r[-1][2]=max(r[-1][2],m); r[-1][3]=max(r[-1][3],k)
        else: r.append([i,i,m,k])
print('frames',n,'worst',max(m for m,_ in worst)); [print(f'{(a-29)/30:.1f}-{b/30:.1f} s: {m} turns, {k} spots of {W*H}') for a,b,m,k in r]
s=[]
for i in blue:
    if s and i-s[-1][1]<=1: s[-1][1]=i
    else: s.append([i,i])
print('blue',[(round(a/30,2),round(b/30,2)) for a,b in s])
