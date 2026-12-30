#!/usr/bin/env python3
"""Cut the logged take: zooms, drawn pointer, narration. usage: render.py RUN OUT.mp4 [--sheet]"""
import sys, os, json, math, wave, subprocess, functools
from pathlib import Path
from PIL import Image, ImageDraw
HERE=Path(__file__).resolve().parent; W=Path(os.environ['WORK'])
RUN=W/'takes'/sys.argv[1]; OUT=Path(sys.argv[2]); FPS=30; LEAD=0.3
RECT=dict(full=(-140.5,0,948,533), top=(0,16,416,234), sel=(-106.7,18,746.7,420), cats=(-106.7,18,746.7,420),
    low=(-106.7,18,746.7,420), work=(80,40,534,300), count=(0,66,224,126), house=(156,134,328,185),
    planc=(152,134,344,194), photo=(222,110,416,234), set=(42,60,391,220), save=(0,50,534,300), withcount=(0,74,480,270),
    notice=(0,56,427,240), mid=(30,62,320,180))
log=json.load(open(RUN/'log.json'))
ORDER='hook intro purpose menus toolbar catalog washitsu rotate label decide place hall1 hall2 toilet movepick moveset bath kitchen closet sitting entry shoes door bay windows terrace photo unphoto hide units ken show save notice new open end'.split()
PAD=320; K=3
@functools.lru_cache(maxsize=12)
def big(h):
    im=Image.new('RGB',(667+2*PAD,533+2*PAD),(34,38,44))
    im.paste(Image.open(RUN/'img'/f'{h}.png'),(PAD,PAD))
    return im.resize((im.width*K,im.height*K),Image.NEAREST)
ARROW=[(0,0),(0,17),(4,13.2),(6.8,19.2),(9.6,18),(6.9,12.2),(12,12.2)]
@functools.lru_cache(maxsize=64)
def pointer(s):
    ss=4; n=Image.new('RGBA',(int(16*s*ss),int(23*s*ss)))
    d=ImageDraw.Draw(n); p=[((x+1.5)*s*ss,(y+1.5)*s*ss) for x,y in ARROW]
    d.polygon(p,fill=(255,255,255,255)); d.line(p+[p[0]],fill=(0,0,0,255),width=max(2,int(1.1*s*ss)),joint='curve')
    return n.resize((max(1,n.width//ss),max(1,n.height//ss)),Image.LANCZOS)
def frame(h,px,py,down,rect,ring):
    x,y,w,hh=rect; s=1080/hh
    out=big(h).resize((1920,1080),Image.BICUBIC if s<3 else Image.BOX,box=((x+PAD)*K,(y+PAD)*K,(x+w+PAD)*K,(y+hh+PAD)*K))
    ps=round(min(max(s*.95,2.0),3.6)*4)/4
    X=(px-x)*s; Y=(py-y)*s
    if ring is not None:
        r=14+ring*5; a=max(0,1-ring/10)
        o=Image.new('RGBA',(int(2*r+8),)*2); ImageDraw.Draw(o).ellipse((4,4,2*r+4,2*r+4),outline=(255,170,0,int(255*a)),width=6)
        out.paste(o,(int(X-r-4),int(Y-r-4)),o)
    a=pointer(ps); out.paste(a,(int(X-1.5*ps),int(Y-1.5*ps)),a)
    return out
def lerp(a,b,t): t=t*t*(3-2*t); return tuple(a[i]+(b[i]-a[i])*t for i in range(4))
# flatten to output frames
frames=[]; cues=[]; rect=RECT['planc']; lastclick=None; was=0
for name in ORDER:
    c=log[name]; start=len(frames); z={}
    for i,n,d in c['zoom']:
        if name=='open' and n=='notice': n='save'
        if name=='show' and n=='planc': n='withcount'
        if name=='menus' and i==0: d=0
        z.setdefault(i,[]).append((n,d))
    if name in ('intro','purpose'): c['frames']=[[log['hook']['frames'][-1][0]]+f[1:] for f in c['frames']]
    if name=='purpose': z={0:[('planc',24)]}
    src=rect; dst=rect; t0=0; td=0
    for i,(h,px,py,dn) in enumerate(c['frames']):
        for n,d in z.get(i,[]):
            src=rect; dst=RECT[n]; t0=i; td=d
        rect=dst if td<=0 or i-t0>=td else lerp(src,dst,(i-t0+1)/td)
        if dn and not was: lastclick=len(frames)
        was=dn
        ring=len(frames)-lastclick if lastclick is not None and len(frames)-lastclick<10 else None
        frames.append((h,px,py,dn,rect,ring))
    rect=dst
    need=LEAD+0.3
    for v in [W/'voice'/f'{name}{k}.wav' for k in ('','_2','_3','_4')]:
        if v.exists():
            with wave.open(str(v)) as w: need+=w.getnframes()/w.getframerate()+0.2
    while len(frames)-start<need*FPS: frames.append(frames[-1][:4]+(rect,None))
    cues.append((name,start,len(frames)))
# where the picture would stand still (bar the pointer) for over 2.5 s, draw slowly back; drawing back cuts nothing off
@functools.lru_cache(maxsize=None)
def small(h): return Image.open(RUN/'img'/f'{h}.png').convert('L')
@functools.lru_cache(maxsize=None)
def seen(h,r):
    x,y,w,hh=r
    return small(h).crop((round(x),round(y),round(x+w),round(y+hh))).resize((192,108),Image.BOX).tobytes()
def same(a,b):
    if a[4]!=b[4]: return False
    if a[0]==b[0]: return True
    u=seen(a[0],a[4]); v=seen(b[0],b[4]); return sum(abs(p-q) for p,q in zip(u,v))/len(u)<0.6
out=list(frames); i=0
while i<len(frames):
    j=i+1
    while j<len(frames) and same(frames[i],frames[j]): j+=1
    n=j-i
    if n>75:
        A=min(0.22,0.028*n/FPS); back=min(24,n//4)
        for k in range(i,j):
            if k-i<n-back: a=A*(k-i)/(n-back)
            else: t=(k-i-(n-back)+1)/back; a=A*(1-t*t*(3-2*t))
            x,y,w,h=frames[k][4]
            out[k]=frames[k][:4]+((x-w*a/2,y-h*a/2,w*(1+a),h*(1+a)),frames[k][5])
    i=j
frames=out
tl=lambda f:f'{int(f/FPS//60):02d}:{f/FPS%60:06.3f}'
words=dict(l.split('\t',1) for l in (HERE/'script.tsv').read_text().splitlines())
print(len(frames),'frames',tl(len(frames)))
if '--sheet' in sys.argv:
    idx=list(range(75,len(frames),150))
    cols=6; S=Image.new('RGB',(cols*320,((len(idx)+cols-1)//cols)*180))
    for k,i in enumerate(idx):
        im=frame(*frames[i]).resize((320,180),Image.LANCZOS); d=ImageDraw.Draw(im); d.rectangle((0,166,60,180),fill=(0,0,0)); d.text((3,168),tl(i)[:7],fill=(255,255,0))
        S.paste(im,((k%cols)*320,(k//cols)*180))
    S.save(RUN/'sheet.png'); sys.exit()
rate=22050; audio=bytearray(int(len(frames)/FPS*rate+0.5)*2)
spoken=[]
for n,a,b in cues:
    ids=[n]+[f'{n}_{k}' for k in (2,3,4) if f'{n}_{k}' in words]
    clips=[]
    for c in ids:
        with wave.open(str(W/'voice'/f'{c}.wav')) as v:
            assert (v.getnchannels(),v.getsampwidth(),v.getframerate())==(1,2,rate)
            clips.append(v.readframes(v.getnframes()))
    length=(b-a)/FPS; dur=[len(d)/2/rate for d in clips]
    free=length-LEAD-sum(dur); assert free>=0,(n,'voice overruns',free)
    gap=free/len(clips); t=a/FPS+LEAD
    for c,d,u in zip(ids,clips,dur):
        p=int(t*rate)*2; audio[p:p+len(d)]=d; spoken.append((t,t+u,c)); t+=u+gap
for (a0,a1,c0),(b0,b1,c1) in zip(spoken,spoken[1:]):
    if b0-a1>4.5: print(f'QUIET {b0-a1:.1f}s after {c0} at {a1:.1f}')
with open(RUN/'timeline.tsv','w') as t:
    for a,b,c in spoken: t.write(f'{a:.2f}\t{b:.2f}\t{c}\t{words[c]}\n')
if '--check' in sys.argv: sys.exit()
with wave.open(str(RUN/'narration.wav'),'wb') as m:
    m.setparams((1,2,rate,0,'NONE','x')); m.writeframes(bytes(audio))
enc=subprocess.Popen(['ffmpeg','-hide_banner','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1920x1080','-r',str(FPS),'-i','-',
    '-i',str(RUN/'narration.wav'),'-af','highpass=f=70,loudnorm=I=-14.9:TP=-3:LRA=6,aresample=48000','-c:v','libx264','-preset','medium','-crf','19','-threads','4',
    '-pix_fmt','yuv420p','-c:a','aac','-b:a','128k','-ac','1','-t',f'{len(frames)/FPS:.3f}','-movflags','+faststart','-metadata','title=A little house out back, laid out in Madori Windows 1.42',str(OUT)],stdin=subprocess.PIPE)
prev=None; buf=None
for f in frames:
    if f!=prev: buf=frame(*f).tobytes(); prev=f
    enc.stdin.write(buf)
enc.stdin.close(); sys.exit(enc.wait())
