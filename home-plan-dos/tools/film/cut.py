#!/usr/bin/env python3
"""cut.py OUT.mp4 [FROM TO] - puts the pictures of take.py to the voice lines, with the camera moves."""
import sys,os,pickle,zlib,wave,subprocess
import numpy as np
from PIL import Image
W=os.path.expanduser('~/work/home-plan-dos')
if not os.path.isdir(W): W=os.path.expanduser('~/work/home-plan-dos')
L=[l.rstrip('\n').split('|') for l in open(W+'/scr/script.txt')]
out=sys.argv[1]; ids=[l[0] for l in L]
a=ids.index(sys.argv[2]) if len(sys.argv)>2 else 0; b=ids.index(sys.argv[3]) if len(sys.argv)>3 else len(ids)-1
GAP=.55; LEAD=.25; SR=22050
# views widened after looking at the first cut, so that the drawing stays whole
FIX={(0,0,640):(0,10,640),(300,300,320):(320,300,320),(120,140,427):(0,130,560),(0,120,480):(0,158,524)}
cur=[0.,110.,640.]   # x, y, width of the view
plan=[]; snd=[]; pics=[]; n=0; marks=[]
for i in ids[a:b+1]:
    fr,ev=pickle.load(open(f'{W}/take/{i}.pkl','rb')); base=len(pics); pics+=fr
    w=wave.open(f'{W}/wav/{i}.wav'); SR=w.getframerate(); v=np.frombuffer(w.readframes(w.getnframes()),np.int16)
    voice=len(v)/SR; f0=0; c=0; lastf=base; tl=[]; cams=[]
    for e in ev:
        if e[0]=='f': lastf=base+e[1]; tl+=[lastf]*e[2]
        elif e[0]=='u': tl+=[lastf]*max(0,round((LEAD+e[1])*30)-len(tl))
        elif e[0]=='cam':
            a_=list(e[1:]); a_[:3]=FIX.get(tuple(a_[:3]),a_[:3]); cams.append((len(tl),a_))
    need=round((LEAD+voice+GAP)*30); print(f'{i} at {n/30:.1f}: voice {voice:.1f}, movement {len(tl)/30:.1f}, stands still at the end {max(0,need-len(tl))/30:.1f}')
    tl+=[tl[-1]]*max(0,need-len(tl)); marks.append((i,n/30))
    k=0; act=None
    for t,f in enumerate(tl):
        while k<len(cams) and cams[k][0]<=t: act=(t,list(cur),cams[k][1]); k+=1
        if act:
            t0,c0,(x,y,wd,d)=act; q=1 if d<=0 else min(1,(t-t0)/(d*30)); q=q*q*(3-2*q); cur=[c0[j]+((x,y,wd)[j]-c0[j])*q for j in range(3)]
        view=tuple(cur)
        if i=='s3':                       # the list of saved plans fills the whole screen
            r_,g_,b_=Image.frombytes('RGB',(640,480),zlib.decompress(pics[f])).getpixel((5,240))
            if b_>110 and r_<80: view=(-107.,0.,853.)
        plan.append((f,view))
    s=np.zeros(round(len(tl)/30*SR),np.float32); o=round(LEAD*SR); s[o:o+len(v)]=v[:len(s)-o]; snd.append(s); n+=len(tl)
open(W+'/out/timeline.tsv','w').writelines(f'{t:.2f}\t{i}\n' for i,t in marks)
s=np.clip(np.concatenate(snd),-32767,32767).astype(np.int16); ww=wave.open(W+'/out/voice.wav','wb'); ww.setnchannels(1); ww.setsampwidth(2); ww.setframerate(SR); ww.writeframes(s.tobytes()); ww.close()
print('frames',n,n/30)
if out=='-': sys.exit()
ff=subprocess.Popen(['nice','-n','10','ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s','1920x1080','-r','30','-i','-','-i',W+'/out/voice.wav','-af','loudnorm=I=-16.0:TP=-2.0:LRA=11,aresample=48000','-c:v','libx264','-preset',os.environ.get('PRESET','medium'),'-crf','16','-pix_fmt','yuv420p','-threads','4','-c:a','aac','-b:a','160k','-ac','2','-movflags','+faststart','-shortest',out],stdin=subprocess.PIPE)
# nothing stands dead still: where picture and view hold for more than a second, creep in slowly, and back out when work goes on
k=0.; held=0; prev=None; drift=[]
for f,c in plan:
    held=held+1 if (f,c)==prev else 0; prev=(f,c)
    k=min(.09,k+.0004) if held>30 else max(0.,k-.003)
    x,y,wd=c; nw=wd*(1-k); drift.append((f,(x+(wd-nw)/2,y+(wd-nw)*9/32,nw)))
plan=drift
BG=(24,28,36); big=None; bf=None; lk=None; data=None
for f,(x,y,wd) in plan:
    key=(f,round(x,2),round(y,2),round(wd,2))
    if key!=lk:
        if f!=bf:
            im=Image.frombytes('RGB',(640,480),zlib.decompress(pics[f])).resize((1920,1440),Image.NEAREST); bf=f
            big=Image.new('RGB',(1920+720,1440),BG); big.paste(im,(360,0))
        X=360+x*3; Y=y*3; Q=wd*3; H=Q*9/16
        X=max(0,min(X,2640-Q)); Y=max(0,min(Y,1440-H))
        data=big.resize((1920,1080),Image.BICUBIC,box=(X,Y,X+Q,Y+H)).tobytes(); lk=key
    ff.stdin.write(data)
ff.stdin.close(); sys.exit(ff.wait())
