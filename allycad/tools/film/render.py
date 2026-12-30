"""Put pointer, zooms and voice to the recorded pictures: render.py OUT.mp4 TAKE... (takes follow one another)"""
import json, subprocess, sys, wave, os
import numpy as np
from PIL import Image
W0=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); FPS=30; RATE=22050; WD,HT=1280,720
out,takes=sys.argv[1],sys.argv[2:]
def shape(a):
    a=a.astype(np.uint32); al=(a>>24)&255; rgb=np.stack([(a>>16)&255,(a>>8)&255,a&255],-1).astype(float)
    return al[...,None]/255.,rgb          # Xfixes colours are premultiplied
def ease(t): t=min(1,max(0,t)); return t*t*t*(t*(6*t-15)+10)
total=0; audio=[]; jobs=[]
for t in takes:
    L=json.load(open(t+"/log.json")); jobs.append((t,L))
    audio+=[(total+f,n) for f,n in L["says"]]; total+=len(L["frames"])
pcm=np.zeros(total*RATE//FPS,np.int16)
for f,n in audio:
    with wave.open(f"{W0}/voice/{n}.wav") as w:
        assert w.getframerate()==RATE and w.getnchannels()==1; s=np.frombuffer(w.readframes(w.getnframes()),np.int16)
    a=f*RATE//FPS; pcm[a:a+len(s)]=s[:len(pcm)-a]
with wave.open(out+".wav","wb") as w: w.setparams((1,2,RATE,0,"NONE","")); w.writeframes(pcm.tobytes())
enc=subprocess.Popen(["ffmpeg","-nostdin","-loglevel","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s","1920x1080","-r","30","-i","-",
  "-i",out+".wav","-c:v","libx264","-preset","medium","-crf","17","-threads","4","-pix_fmt","yuv420p","-colorspace","bt709","-color_primaries","bt709","-color_trc","bt709",
  "-vf","scale=out_color_matrix=bt709:out_range=tv","-af","loudnorm=I=-16.5:TP=-1.8:LRA=7","-ar","48000","-c:a","aac","-b:a","160k","-movflags","+faststart",out],stdin=subprocess.PIPE)
done=0
for t,L in jobs:
    dec=subprocess.Popen(["ffmpeg","-nostdin","-loglevel","error","-i",t+"/screen.mkv","-f","rawvideo","-pix_fmt","rgb24","-"],stdout=subprocess.PIPE)
    cur={int(k):(v,shape(np.load(f"{t}/cursor{k}.npy"))) for k,v in L["shapes"].items()}
    cams=L["cams"]; have=-1; img=None; view=[640,360,1280]; z=0; dz=.0006; was=None; start=view; ci=-1; prev=None; buf=None
    for i,(n,x,y,ser,down) in enumerate(L["frames"]):
        while have<n: img=np.frombuffer(dec.stdout.read(WD*HT*3),np.uint8).reshape(HT,WD,3); have+=1
        while ci+1<len(cams) and cams[ci+1][0]<=i: ci+=1; start=list(view)
        if ci>=0:
            f0,k,*to=cams[ci]; e=ease((i-f0+1)/k) if k else 1; view=[a+(b-a)*e for a,b in zip(start,to)]
        fade=min(1,(i+1)/12) if done==0 else 1
        if done+i>=total-24: fade=(total-1-done-i)/24
        # a slow drift in and out while the program's picture and the camera rest, so the film never stands still
        now=(n,tuple(view))
        if now==was:
            z+=dz
            if z>=.045 or z<=0: dz=-dz; z=min(.045,max(0,z))
        else: z=max(0,z-.002); dz=.0006
        was=now
        state=(n,x,y,ser,tuple(view),fade,z)
        if state!=prev:
            prev=state; f=img.copy(); (hx,hy),(al,rgb)=cur[ser]; cx,cy=round(x)-hx,round(y)-hy; h,w=al.shape[:2]
            a,b,c,d=max(0,cx),max(0,cy),min(WD,cx+w),min(HT,cy+h)
            if c>a and d>b:
                sl=(slice(b-cy,d-cy),slice(a-cx,c-cx)); f[b:d,a:c]=np.clip(f[b:d,a:c]*(1-al[sl])+rgb[sl],0,255).astype(np.uint8)
            vx,vy,vw=view; vw*=1-z; vh=vw*9/16
            o=np.asarray(Image.fromarray(f).resize((1920,1080),Image.LANCZOS,box=(max(0,vx-vw/2),max(0,vy-vh/2),min(WD,vx+vw/2),min(HT,vy+vh/2))))
            buf=(o*fade).astype(np.uint8).tobytes() if fade<1 else o.tobytes()
        enc.stdin.write(buf)
    dec.kill(); done+=len(L["frames"])
enc.stdin.close(); sys.exit(enc.wait())
