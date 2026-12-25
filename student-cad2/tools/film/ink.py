"""ink.py - on the emulator machine: marks the frames of rec/film2.mkv in which the program is in the middle of redrawing the sheet; writes ok.json: for every frame the frame to show instead"""
import subprocess,json
import numpy as np
W,H=640,400; p=subprocess.Popen(['ffmpeg','-loglevel','error','-i','rec/film2.mkv','-vf',f'fps=30,scale={W}:{H}:flags=area,format=gray','-f','rawvideo','-'],stdout=subprocess.PIPE,bufsize=1<<22); I=[]
while len(b:=p.stdout.read(W*H))==W*H:
    f=np.frombuffer(b,np.uint8).reshape(H,W)[60:378,2:616]; I.append(int((255-f.astype(np.int32)).sum()))
I=np.array(I,float); n=len(I); K=20; ok=np.ones(n,bool)
for i in range(n):
    a=I[max(0,i-K):i+1].max(); b=I[i:i+K].max(); ok[i]=I[i]>=.985*min(a,b)
show=[]; last=0
for i in range(n):
    if ok[i]: last=i
    show.append(last)
json.dump(show,open('ok.json','w')); r=[]; i=0
while i<n:
    if not ok[i]:
        j=i
        while j<n and not ok[j]: j+=1
        r.append((round(i/30-1.5,1),j-i)); i=j
    else: i+=1
print(len(r),'redraws, longest in frames',sorted((x[1] for x in r),reverse=True)[:15]); print([x for x in r if x[1]>35])
