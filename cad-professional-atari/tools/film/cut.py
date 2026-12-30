#!/usr/bin/env python3
"""cut.py WORK OUT.mp4 [CUE...]     cuts the film from WORK/take/*.avi, WORK/voice/*.wav and cues.py (camera and pauses).
Every shot is fitted to its line: stretches in which nothing moves on the screen are shortened, and at the end the last picture stays."""
import io, json, struct, subprocess, sys, wave, array
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
sys.path.insert(0, str(Path(__file__).resolve().parent))
from cues import CUES, FULL
W=Path(sys.argv[1]); OUT=sys.argv[2]; only=sys.argv[3:]; FPS=30; SRC=2342103/32768; BG=(26,28,30); size=(1920,1080)
def frames(p):
    """positions of the PNG pictures in an AVI"""
    r=[]; n=p.stat().st_size
    with open(p,'rb') as f:
        h=f.read(32768); at=h.index(b'movi')+4
        while at+8<n:
            f.seek(at); c,l=struct.unpack('<4sI',f.read(8))
            if c in(b'LIST',b'RIFF'): at+=12; continue
            if c==b'00dc': r.append((at+8,l))
            if c==b'idx1' : break
            at+=8+l
    return r
def voice(c):
    w=wave.open(str(W/'voice'/(c+'.wav'))); return w.getframerate(),array.array('h',w.readframes(w.getnframes()))
def fit(v, fr, log, lead, tail, cut):
    """source picture for each picture of the film; long still stretches give way until the shot is as long as its line"""
    a,b=cut; f0=int(a*SRC); f1=min(len(fr),int(b*SRC)) if b else len(fr)
    src=list(range(f0,f1)); want=v+lead+tail
    keep=[]; data=open(v_path,'rb'); prev=None; same=[]
    for i in src:
        data.seek(fr[i][0]); d=data.read(fr[i][1]); same.append(d==prev); prev=d
    runs=[]; i=0
    while i<len(src):
        j=i
        while j+1<len(src) and same[j+1]: j+=1
        runs.append([i,j-i+1]); i=j+1
    over=len(src)-want*SRC; slack=[max(0,n-int(.30*SRC)) for _,n in runs]; tot=sum(slack)
    k=min(1,max(0,over/tot)) if tot else 0
    m=[]
    for (i,n),s in zip(runs,slack): m+=src[i:i+n-round(s*k)]
    count=max(round(want*FPS), round(len(m)/SRC*FPS))
    return [m[min(len(m)-1,int((q/FPS)*SRC))] for q in range(count)]
def ease(u): u=max(0,min(1,u)); return u*u*(3-2*u)
def main():
    cues=[c for c in CUES if not only or c['id'] in only]
    enc=subprocess.Popen(['nice','-n','10','ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s','1920x1080','-r','30','-i','-','-an',
        '-c:v','libx264','-preset','medium','-crf','17','-threads','4','-pix_fmt','yuv420p',str(W/'picture.mp4')],stdin=subprocess.PIPE)
    global v_path
    mix=array.array('h'); rate=None; cam=list(FULL); total=0; times=[]; pool=ThreadPoolExecutor(3)
    for c in cues:
        v_path=W/'take'/((c.get('take') or c['id'])+'.avi'); fr=frames(v_path)
        log=json.loads(v_path.with_suffix('.json').read_text())['log']
        r,s=voice(c['id']); rate=r; V=len(s)/r; lead=c.get('lead',.25); tail=c.get('tail',.55)
        idx=fit(V,fr,log,lead,tail,c.get('cut',(0,None))); n=len(idx)
        # camera: (when, x, y, width [, seconds]); when = seconds into the shot of the film, or 'eN' = the moment of the Nth event of the take
        keys=[]
        for k in c.get('cam',[]):
            w=k[0]
            if isinstance(w,str):
                t=log[int(w[1:].split('+')[0])][0]+float(w.split('+')[1] if '+' in w else 0); q=next((i for i,x in enumerate(idx) if x>=t*SRC),n-1)/FPS
            else: q=w
            keys.append((q,k[1:4],k[4] if len(k)>4 else 1.1))
        if c.get('jump'): cam=list(keys.pop(0)[1])
        rects=[]; cur=list(cam)
        for q in range(n):
            t=q/FPS; p=list(cam)
            for w,z,d in keys:
                if t>=w:
                    u=ease((t-w)/d); p=[a+(b-a)*u for a,b in zip(p,z)]
            rects.append(p)
        cam=rects[-1]
        cache={}
        def picture(q,fh=open(v_path,'rb')):
            import os
            o,l=fr[idx[q]]; im=Image.open(io.BytesIO(os.pread(fh.fileno(),l,o))).convert('L')
            x,y,w=rects[q]; h=w*9/16
            pad=Image.new('L',(712,472),30); pad.paste(im,(36,36))
            x0=min(max(x-w/2,-36),676-w)if w<=712 else 320-w/2; y0=min(max(y-h/2,-2),402-h) if h<=404 else 200-h/2
            l,t,r,b=x0+36,y0+36,x0+36+w,y0+36+h
            # only the part in view is blown up (four times, sharp dots), then brought to 1920x1080
            cl,ct=int(l//1)-2,int(t//1)-2; cr,cb=int(-(-r//1))+2,int(-(-b//1))+2
            big=pad.crop((cl,ct,cr,cb)); big=big.resize((big.width*4,big.height*4),Image.NEAREST)
            return big.resize(size,Image.BICUBIC,box=((l-cl)*4,(t-ct)*4,(r-cl)*4,(b-ct)*4)).convert('RGB').tobytes()
        last=None
        for a in range(0,n,60):
            qs=range(a,min(n,a+60)); todo=[q for q in qs if q==0 or idx[q]!=idx[q-1] or rects[q]!=rects[q-1] or q==a]
            got=dict(zip(todo,pool.map(picture,todo)))
            for q in qs:
                last=got.get(q,last); enc.stdin.write(last)
        S=array.array('h',[0])*round((total+n)/FPS*rate); S[:len(mix)]=mix; b=round((total/FPS+lead)*rate); S[b:b+len(s)]=s[:len(S)-b]; mix=S
        times.append((c['id'],total/FPS,n/FPS,V)); print(c['id'],f'{total/FPS:7.2f} {n/FPS:6.2f} voice {V:5.2f}  still at the end {(n-1-next(i for i in range(n) if idx[i]==idx[-1]))/FPS:5.2f}',flush=True)
        total+=n
    enc.stdin.close(); enc.wait()
    with wave.open(str(W/'voice.wav'),'wb') as w: w.setparams((1,2,rate,0,'NONE','')); w.writeframes(mix.tobytes())
    (W/'timeline.tsv').write_text(''.join(f'{a}\t{b:.3f}\t{d:.3f}\t{v:.2f}\n' for a,b,d,v in times))
    L=total/FPS
    subprocess.run(['ffmpeg','-y','-v','error','-i',W/'picture.mp4','-i',W/'voice.wav','-map','0:v','-map','1:a','-c:v','copy','-af',
        f'pan=stereo|c0=c0|c1=c0,loudnorm=I=-16.5:LRA=7:TP=-2','-ar','48000','-c:a','aac','-b:a','160k','-map_metadata','-1','-movflags','+faststart',OUT],check=True)
main()
