#!/usr/bin/env python3
"""cut.py TAKE VOICEDIR OUT.mp4: put the film together from the changed screens, the event log and the voice lines"""
import sys,os,json,glob,bisect,subprocess,wave
import numpy as np
from PIL import Image
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import film
T,V,OUT=sys.argv[1:4]; FPS=30
L=json.load(open(V+'/lens.json')); st={}; end=0
for l in open(T+'/events.log'):
    f,_,s=l.rstrip('\n').partition('\t')
    if s.startswith('M '): st[int(s[2:])]=int(f)
    if s=='END': end=int(f)
fr=sorted(int(os.path.basename(p)[:6]) for p in glob.glob(T+'/f/*.png'))
seg=[]; t=0.
CAP=40; FAST=2.2
for i,c in enumerate(film.CUES):
    if 'cut' in c: continue
    a=st[i]; b=st.get(i+1,end)
    ch=[a]+[f for f in fr if a<f<b]+[b]
    d=[y-x for x,y in zip(ch,ch[1:])]; e=[min(x,CAP) for x in d]     # frames, long waits shortened
    need=(L[c['words']][1]+.15+c['gap'])*50
    extra=need-sum(e)
    for j in sorted(range(len(d)),key=lambda j:d[j]-e[j],reverse=True):   # not shorter than the line needs
        if extra<=0: break
        x=min(extra,d[j]-e[j]); e[j]+=x; extra-=x
    if extra>0: e[-1]+=extra
    cum=[0.]
    for x in e:
        o=cum[-1]; n=o+x
        if n>need: n=o+max(need-o,0)+(n-max(o,need))/FAST        # after the line is over, hurry
        cum.append(n)
    # cum must grow by the hurried lengths
    cum=[0.]; raw=0.
    for x in e:
        raw+=x; cum.append(raw if raw<=need else need+(raw-need)/FAST)
    dur=cum[-1]/50
    seg.append((t,a,b,c,[x/50 for x in cum],ch,dur)); t+=dur
total=t; N=round(total*FPS); print('length',total)
json.dump([(round(s[0],2),s[3]['words']) for s in seg],open(T+'/cues.json','w'),indent=1)
# sound
rate=wave.open(next(iter(L.values()))[0]).getframerate(); snd=np.zeros(int(total*rate)+rate,np.int16)
for s in seg:
    with wave.open(L[s[3]['words']][0]) as w: x=np.frombuffer(w.readframes(w.getnframes()),np.int16)
    p=int((s[0]+.05)*rate); snd[p:p+len(x)]=x
with wave.open(T+'/voice.wav','wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(rate); w.writeframes(snd[:round(N/FPS*rate)].tobytes())
if len(sys.argv)>4: sys.exit()
def box(z,W=768,H=540,B=412):
    cx,cy,k=z; h=B/k; w=h*16/9
    x=(W-w)/2 if w>W else min(max(cx-w/2,0),W-w); y=min(max(cy-h/2,0),H-h); return (x,y,w,h)
ff=subprocess.Popen(['nice','-n','10','ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s','1920x1080','-r',str(FPS),'-i','-','-i',T+'/voice.wav',
  '-af','loudnorm=I=-16.6:TP=-2.3:LRA=7,aresample=48000','-c:v','libx264','-threads','4','-preset','fast','-crf','19','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-movflags','+faststart','-shortest',OUT],stdin=subprocess.PIPE)
wide={}; starts=[s[0] for s in seg]; key=None; img=None; cur=None; data=None
MOVE=.9
mark={}
for l in open(T+'/events.log'):
    f,_,x=l.rstrip('\n').partition('\t')
    if x.startswith('S turn'): mark[x[2:]]=int(f)
def view(j,u):   # zoom of segment j at u (0..1 of its length): a slow push in, so no picture stands still
    cx,cy,k=seg[j][3]['z']; return np.array(box((cx,cy,k*(1+.06*u))))
for n in range(N):
    t=n/FPS; j=bisect.bisect_right(starts,t)-1; s0,a,b,c,cum,ch,dur=seg[j]; u=min((t-s0)/dur,1)
    if c['hook']=='final': f=fr[-1]
    elif c['hook']=='turn': f=fr[bisect.bisect_right(fr,mark['turn0']+int(u*(mark['turn1']-mark['turn0'])))-1]
    else: f=fr[bisect.bisect_right(fr,ch[min(bisect.bisect_right(cum,t-s0)-1,len(ch)-2)])-1]
    z=view(j,u)
    if c['z']==film.SAVE:   # stay wide while the projection screen (white panel) is still up
        if f not in wide: wide[f]=Image.open('%s/f/%06d.png'%(T,f)).convert('RGB').getpixel((66,300))[0]>200
        if wide[f]: z=np.array(box(film.ALL))
    if j and t-s0<MOVE and not (seg[j-1][3]['hook']=='final' and not c['hook']):
        v=(t-s0)/MOVE; v=v*v*(3-2*v); z=view(j-1,1)*(1-v)+z*v
    k=(f,tuple(np.round(z,3)))
    if k!=key:
        if f!=cur: cur=f; img=Image.open('%s/f/%06d.png'%(T,f)).convert('RGB').resize((768*4,540*4),Image.NEAREST)
        x,y,w,h=z*4
        data=img.resize((1920,1080),Image.BILINEAR if h<1500 else Image.LANCZOS,box=(max(x,0),y,min(x+w,3072),y+h),reducing_gap=None).tobytes(); key=k
    ff.stdin.write(data)
ff.stdin.close(); print('ffmpeg',ff.wait(),N)
