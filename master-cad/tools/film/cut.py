"""Cut the film: cut.py OUT.mp4 [SCENE...]   takes/*.avi + takes/*.json + the voice -> 1920x1080, 30 a second.
Every AVI frame is one picture of the Atari (one VBL, 71.2 a second), so a mark's frame is its VBL number less the start's."""
import json,subprocess,sys,wave
from pathlib import Path
import numpy as np
from PIL import Image
W=Path(__file__).resolve().parent.parent; HZ=71.2; FPS=30; SW,SH=640,400
INK=np.array([24,24,28],np.float32); PAPER=np.array([238,239,232],np.float32)
RATE=22050
class Scene:
    def __init__(s,name):
        s.name=name; s.log=json.load(open(W/f'takes/{name}.json')); s.v0=s.log[0][0]; s.end=s.log[-1][0]
        s.skips=[(e[0],e[2],e[3]) for e in s.log if e[1]=='skip']
        s.map=[]; t=0.; v=s.v0                        # (film t, vbl, film length, vbl length)
        for a,b,out in s.skips:
            if a>v: s.map.append((t,v,(a-v)/HZ,a-v)); t+=(a-v)/HZ
            if out: s.map.append((t,a,out,b-a)); t+=out
            v=b
        s.map.append((t,v,(s.end-v)/HZ,s.end-v)); s.len=t+(s.end-v)/HZ
    def vbl(s,t):
        for a,v,d,n in reversed(s.map):
            if t>=a: return v+min(1,(t-a)/d)*n if d else v
        return s.v0
    def film(s,v):
        for a,b,d,n in s.map:
            if v<=b+n: return a+(max(0,v-b)/n*d if n else 0)
        return s.len
    def cams(s):
        c=[(s.film(e[0]),*e[2:]) for e in s.log if e[1]=='cam']
        return [(0,320,180,640,.1)]+sorted(c)
    def says(s): return [(s.film(e[0]),e[2]) for e in s.log if e[1]=='say']
def camera(cams,t):
    cur=np.array(cams[0][1:4],float)
    for c in cams:
        if t<c[0]: break
        k=min(1,(t-c[0])/max(c[4],.01)); k=k*k*(3-2*k)
        to=np.array(c[1:4],float); base=cur; cur=base+(to-base)*k
        if k<1:                                       # later cams start from where this one has got to
            continue
    return cur
def view(g,cam):
    """g: 400x640 of 0..1.  The camera's part of the screen, as sharp as whole pixels allow"""
    x,y,w=cam; h=w*9/16; x=min(max(x,w/2),SW-w/2) if w<=SW else SW/2; y=min(max(y,h/2),SH-h/2)
    x0,y0=x-w/2,y-h/2; z=1920/w
    if abs(z-round(z))<1e-6 and abs(x0*z-round(x0*z))<.02:
        z=round(z); X=(np.arange(1920)+round(x0*z))//z; Y=(np.arange(1080)+round(y0*z))//z
        return g[np.clip(Y,0,SH-1)][:,np.clip(X,0,SW-1)]
    def axis(n,o,N):                                  # pixel edges softened over one screen pixel only
        p=(np.arange(n)+.5)/z+o; i=np.floor(p).astype(int); f=p-i; e=.5/z
        a=np.clip((f-(1-e))/(2*e),0,1); b=np.clip((e-f)/(2*e),0,1)
        j=np.where(a>0,i+1,np.where(b>0,i-1,i)); k=np.where(a>0,a,b)
        return np.clip(i,0,N-1),np.clip(j,0,N-1),k.astype(np.float32)
    i,j,k=axis(1080,y0,SH); r=g[i]*(1-k[:,None])+g[j]*k[:,None]
    i,j,k=axis(1920,x0,SW); return r[:,i]*(1-k)+r[:,j]*k
class Reader:
    def __init__(s,name):
        s.p=subprocess.Popen(['ffmpeg','-v','error','-threads','2','-i',str(W/f'takes/{name}.avi'),'-vsync','0','-vf',f'crop={SW}:{SH}:0:0','-f','rawvideo','-pix_fmt','gray','-'],stdout=subprocess.PIPE); s.n=-1; s.g=None
    def get(s,n):
        while s.n<n:
            b=s.p.stdout.read(SW*SH)
            if len(b)<SW*SH: break
            s.g=b; s.n+=1
        return np.frombuffer(s.g,np.uint8).reshape(SH,SW).astype(np.float32)/255
def still(name): return np.asarray(Image.open(W/name).convert('L').crop((0,0,SW,SH)),np.float32)/255
SPEED,STILL=1.7,.8
def seconds(c):
    w=wave.open(str(W/f'v2/{c}.wav')); return w.getnframes()/w.getframerate()
def warp(s,n):
    """film samples (30 a second) -> cumulative output samples: silent waiting is squeezed, never under a line's length"""
    r=Reader(s.name); ch=[]; prev=None; ch_n=0
    while True:
        b=r.p.stdout.read(SW*SH)
        if len(b)<SW*SH: break
        ch.append(b!=prev); prev=b
    ch=np.array(ch); src=[min(len(ch)-1,int(round(s.vbl(i/FPS)-s.v0))) for i in range(n)]
    mov=np.array([ch[(src[i-1] if i else 0)+1:src[i]+1].any() for i in range(n)])
    w=np.full(n,1/SPEED); i=0
    while i<n:
        j=i
        while j<n and not mov[j]: j+=1
        if j>i: w[i:j]=min(1/SPEED,STILL*FPS/(j-i))
        i=max(j,i+1)
    says=[(int(round(t*FPS)),c) for t,c in s.says()]
    for k,(a,c) in enumerate(says):
        b=says[k+1][0] if k+1<len(says) else n
        need=(seconds(c)+.35)*FPS; have=w[a:b].sum()
        if have<need and b-a>have: w[a:b]+=min(1,(need-have)/(b-a-have))*(1-w[a:b])
    return np.cumsum(w),says
def main():
    out=sys.argv[1]; names=sys.argv[2:]
    plan=json.load(open(W/'edit.json')); 
    if names: plan=[p for p in plan if p.get('scene') in names]
    enc=subprocess.Popen(['nice','-n','10','ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1920x1080','-r',str(FPS),'-i','-','-an','-c:v','libx264','-preset','medium','-crf','19','-threads','4','-pix_fmt','yuv420p','-color_range','tv','-colorspace','bt709','-vf','scale=out_color_matrix=bt709',str(W/'picture.mp4')],stdin=subprocess.PIPE)
    voice=[]; T=0; F=0; last=None; key=None; buf=None; prev=None
    def put(g,cam,mix=None):
        nonlocal key,buf,F,prev
        k=(g.tobytes(),tuple(np.round(cam,4)),mix is not None)
        if k!=key or mix:
            p=view(g,cam)
            if mix: p=p*mix[1]+mix[0]*(1-mix[1])
            buf=(INK+(PAPER-INK)*p[...,None]).astype(np.uint8).tobytes(); key=k; prev=p
        enc.stdin.write(buf); F+=1
    marks={}
    for e in plan:
        fade=e.get('fade',0); old=prev
        if 'still' in e:
            g=still(e['still']); n=round(e['len']*FPS); t0=F/FPS
            if e.get('say'): voice.append((t0+e.get('at',.5),e['say']))
            c0,c1=np.array(e['cam'][0],float),np.array(e['cam'][-1],float)
            for i in range(n):
                k=i/max(1,n-1); k=k*k*(3-2*k); m=(old,min(1,(i+1)/(fade*FPS))) if fade and old is not None and i<fade*FPS else None
                put(g,c0+(c1-c0)*k,m)
            continue
        s=Scene(e['scene']); n=round(s.len*FPS); cum,says=warp(s,n); r=Reader(s.name); cams=s.cams(); t0=F/FPS; marks[s.name]=t0
        u0=next((int(cum[a-1]) if a else 0 for a,c in says if c==e.get('start')),0); t0-=u0/FPS
        voice+=[(t0+(cum[a-1] if a else 0)/FPS,c) for a,c in says if (int(cum[a-1]) if a else 0)>=u0]
        quiet=0; d=0.; was=None
        for u in range(u0,int(cum[-1])):
            i=min(n-1,int(np.searchsorted(cum,u+.5))); t=i/FPS
            m=(old,min(1,(u-u0+1)/(fade*FPS))) if fade and old is not None and u-u0<fade*FPS else None
            g=r.get(int(round(s.vbl(t)-s.v0))); quiet=quiet+1 if was is not None and r.g==was else 0; was=r.g
            d=min(.09,d+.045/FPS) if quiet>.8*FPS else max(0,d-.05/FPS)
            c=camera(cams,t).copy(); c[2]*=1-d; put(g,c,m)
        r.p.kill(); print(s.name,round(t0,2),round(cum[-1]/FPS,2),'of',round(s.len,2),flush=True)
    enc.stdin.close(); enc.wait()
    mix=np.zeros(round(F/FPS*RATE),np.float32); e0=0
    for t,c in sorted(voice):
        w=wave.open(str(W/f'v2/{c}.wav')); d=np.frombuffer(w.readframes(w.getnframes()),np.int16)/32768; i=round(t*RATE)
        if i<e0-200: print('OVERLAP',c,(e0-i)/RATE)
        d=d[:len(mix)-i]; mix[i:i+len(d)]+=d; e0=i+len(d); print(f'{int(t//60)}:{t%60:05.2f} {c}')
    w=wave.open(str(W/'mix.wav'),'wb'); w.setparams((1,2,RATE,0,'NONE','')); w.writeframes((np.clip(mix,-1,1)*32767).astype(np.int16).tobytes()); w.close()
    json.dump({'voice':sorted(voice),'scenes':marks,'len':F/FPS},open(W/'times.json','w'))
    subprocess.run(['nice','-n','10','ffmpeg','-v','error','-y','-i',str(W/'picture.mp4'),'-i',str(W/'mix.wav'),'-map','0:v','-map','1:a','-map_metadata','-1','-c:v','copy','-af','pan=stereo|c0=c0|c1=c0,loudnorm=I=-16.5:LRA=7:TP=-2,apad','-ar','48000','-c:a','aac','-b:a','160k','-shortest','-movflags','+faststart',out],check=True)
main()
