#!/usr/bin/env python3
# take/*/take.json (frames grabbed at 30/s) + audio/*.wav -> film/minicad-mac-1.mp4, 1920x1080, 30/s.
# Each step is cut to its narration: still stretches are shortened, long actions sped up a little,
# the view zooms on what is talked about, and a ring marks each press of the mouse button.
import json, os, wave, array, subprocess, functools, sys
from PIL import Image, ImageDraw
W=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); F=30
takes={k:json.load(open(f'{W}/take/{k}/take.json')) for k in ('a1','a2','b','c')}
def seg(tk,name):
    t=takes[tk]; cues=t['cues']; i=[c[0] for c in cues].index(name)
    t0=cues[i][1]; t1=cues[i+1][1] if i+1<len(cues) else t['frames'][-1][0]
    clicks=[c for c in t['clicks'] if t0<=c[0]<t1]
    out=[]
    for ts,idx in t['frames']:
        if t0<=ts<t1:
            ring=[(ts-c[0],c[1],c[2]) for c in clicks if 0<=ts-c[0]<0.36]
            out.append((tk,idx,ring[-1] if ring else None))
    return out,[c[0]-t0 for c in clicks],t1-t0
def vo(k):
    with wave.open(f'{W}/audio/{k}.wav') as w: return w.getframerate(), array.array('h',w.readframes(w.getnframes()))
def dur(k): r,d=vo(k); return len(d)/r
FULL=(320,240,480); WHEEL=(350,245,345); BIG=(350,245,322); NEAR=(350,235,290)
FIN=(takes['c']['frames'][-1][1])   # the drawing as it was opened again, finished
S=[]
def s(src,lines,views,**o): S.append((src,lines,views,o))
def a(tk,n,lines,views,**o): s([(tk,n)],[(l,0) for l in lines],views,**o)
s([('still',FIN)],[('intro',0)],[(0,WHEEL),(.3,NEAR),(.6,(330,250,330)),(1,(320,256,450))],drift=True,secs=16.2)
a('a1','scale',['scale'],[(0,FULL),(.3,(320,180,330)),(.85,FULL)])
a('a1','rim',['rim'],[(0,(200,200,380)),(.15,(320,200,350)),(.85,(335,250,340))])
a('a1','rim2',['rim2'],[(0,(320,200,350)),(.8,(335,250,330))])
a('a1','nofill',['nofill'],[(0,(340,170,330))])
a('a1','hub2',['hub','axle'],[(0,(340,180,350)),(.3,(320,200,350)),(.85,(335,250,320))])
a('a2','arm',['spoke'],[(0,(320,185,330)),('ok',(335,215,290))])
a('a2','arms',['arr'],[(0,(320,175,300)),('ok',(335,250,300))],push=True)
a('a2','float',['float'],[(0,(320,185,330)),('ok',(335,170,290))])
a('a2','floats8',['floats','turned'],[(0,(320,175,300)),('ok',(335,250,345))])
a('a2','savef',['save'],[(0,FULL),(.25,(285,190,300)),(.85,(320,240,400))])
a('b','extrude2',['extrude'],[(0,(320,220,400)),(.2,(330,150,330)),(.8,(335,250,350))])
a('b','resh',['depth'],[(0,(335,250,350)),(.25,(320,160,290)),(.85,(335,250,345))],push=True)
a('b','rot',['view'],[(0,(320,140,330)),(.25,(310,172,300)),(.75,WHEEL)])
a('b','render',['render','there'],[(0,FULL),(.2,(260,170,290)),(.6,WHEEL),(.85,NEAR)],tail=2.0)
a('b','save2',['save2'],[(0,(320,240,430)),(.75,WHEEL)])
a('c','quit',['quit'],[(0,FULL),(.6,(250,160,330))])
s([('c','launch'),('c','open')],[('open',0)],[(0,(250,160,330)),(.2,FULL),(.55,(285,200,310)),(.8,WHEEL)],tail=1.0)
s([('still',FIN)],[('outro',0)],[(0,WHEEL),(.5,BIG),(1,(350,240,300))],drift=True,secs=8.0)
out=[]; say=[]
for src,lines,views,o in S:
    fr=[]
    for tk,n in src:
        if tk=='still': fr+=[('c',n,None)]*int(o['secs']*F); continue
        f,clicks,length=seg(tk,n); fr+=f
    # shorten still stretches
    hold=o.get('hold',.6); short=[]; run=0; prev=None
    for x in fr:
        key=(x[0],x[1]); run=run+1 if key==prev else 0; prev=key
        if run<int(hold*F) or x[2] or o.get('secs'): short.append(x)
    voice=sum(dur(l) for l,_ in lines)+.6*len(lines)
    n=len(short)
    if not o.get('secs'):
        target=max(int((voice+1.6*len(lines))*F),int(n/1.25))
        if n>target: short=[short[int(i*n/target)] for i in range(target)]; n=target
    need=int((voice+.25)*F)
    # place the lines, then make sure the picture lasts as long as they do
    t=.2; at=[]
    for l,frac in lines:
        t=max(t,frac*max(n,need)/F); at.append((l,t)); t+=dur(l)+.45
    L=max(n,int(t*F))
    if L>n:
        stills=[i for i in range(1,n) if short[i][:2]==short[i-1][:2]] or [n-1]
        add={}
        for k in range(L-n): i=stills[(k*len(stills))//(L-n)]; add[i]=add.get(i,0)+1
        new=[]
        for i,x in enumerate(short):
            new.append(x); new+=[(x[0],x[1],None)]*add.get(i,0)
        short=new
    short+=[short[-1][:2]+(None,)]*int(o.get('tail',0)*F)
    base=len(out)
    for l,t in at: say.append((base/F+t,l))
    for i,x in enumerate(short):
        p=i/max(1,len(short)-1)
        ok=max([j for j,y in enumerate(short) if y[2]] or [0])+6   # 'ok' = just after the last press
        v=[v for f,v in views if (i>=ok if f=='ok' else f<=p+1e-9)][-1]
        if o.get('drift'):   # glide from each keyframe to the next
            for (f0,v0),(f1,v1) in zip(views,views[1:]):
                if f0<=p<=f1: e=(p-f0)/(f1-f0); v=tuple(v0[j]+(v1[j]-v0[j])*e for j in range(3))
        out.append((x,v,bool(o.get('drift')),0.08*p if o.get('push') else 0.0))
# no quiet stretch: take frames out of long gaps between lines, last gap first
for k in range(len(say)-2,-1,-1):
    end=say[k][0]+dur(say[k][1]); nxt=say[k+1][0]; gap=nxt-end
    if gap<=3.6: continue
    a,b=int((end+.3)*F),int((nxt-.3)*F); cut=min(int((gap-3.6)*F),b-a-1)
    drop={a+(j*(b-a))//cut for j in range(cut)}
    out=[x for i,x in enumerate(out) if i not in drop]
    say[k+1:]=[(t-len(drop)/F,l) for t,l in say[k+1:]]
total=len(out); print('seconds',round(total/F,1))
for t,l in say: print(l,round(t,1),end='; ')
print()
# zoom: 0.8 s from one view to the next
pos=start=tgt=out[0][1]; t=1.0; path=[]
for x,v,drift,_ in out:
    if drift: pos=start=tgt=v; t=1.0; path.append(pos); continue
    if v!=tgt: start=pos; tgt=v; t=0.0
    t=min(1.0,t+1/(F*.8)); e=t*t*(3-2*t)
    pos=tuple(start[j]+(tgt[j]-start[j])*e for j in range(3)); path.append(pos)
# 'push': creep in slowly while the program is working, so the picture does not stand
zc=0.0
for i,o_ in enumerate(out):
    zc+=max(-.004,min(.004,o_[3]-zc))
    path[i]=(path[i][0],path[i][1],path[i][2]*(1-zc))
rate=vo('intro')[0]; buf=array.array('h',bytes(2*int(total*rate/F+rate)))
for t,l in say:
    r,d=vo(l); assert r==rate; o=int(t*rate); buf[o:o+len(d)]=d
del buf[int(total*rate/F):]
os.makedirs(W+'/film',exist_ok=True)
with wave.open(W+'/film/voice.wav','wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(rate); w.writeframes(buf.tobytes())
m=subprocess.run(['ffmpeg','-hide_banner','-nostats','-i',W+'/film/voice.wav','-af','loudnorm=I=-17:TP=-2:LRA=11:print_format=json','-f','null','-'],capture_output=True,text=True,check=True).stderr
m=json.loads('{'+m.rsplit('{',1)[1].split('}')[0]+'}')
af=(f"loudnorm=I=-17:TP=-2:LRA=11:linear=true:measured_I={m['input_i']}:measured_TP={m['input_tp']}:"
    f"measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:offset={m['target_offset']},aresample=48000")
BG=(32,36,40)
@functools.lru_cache(maxsize=6)
def big(tk,idx):
    im=Image.open(f'{W}/take/{tk}/{idx}.png').convert('RGB')
    ImageDraw.Draw(im).rectangle([508,2,576,17],fill=im.getpixel((470,9)))   # the Mac's clock
    c=Image.new('RGB',(960,480),BG); c.paste(im,(160,0))
    return c.resize((3840,1920),Image.NEAREST)
@functools.lru_cache(maxsize=16)
def view(tk,idx,cx,cy,h):
    w=h*16/9
    cx=320 if w>=640 else min(max(cx,w/2),640-w/2)
    cy=min(max(cy,h/2),480-h/2)
    box=((cx+160-w/2)*4,(cy-h/2)*4,(cx+160+w/2)*4,(cy+h/2)*4)
    return big(tk,idx).resize((1920,1080),Image.BOX,box=box),(cx-w/2,cy-h/2,1080/h)
enc=subprocess.Popen(['nice','-n','10','ffmpeg','-hide_banner','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1920x1080','-r','30','-i','-',
    '-i',W+'/film/voice.wav','-af',af,'-c:v','libx264','-preset','medium','-crf','20','-threads','4','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-ac','2',
    '-t',f'{total/F:.3f}','-movflags','+faststart',W+'/film/minicad-mac-1.mp4'],stdin=subprocess.PIPE)
for i,((tk,idx,ring),_,_,_) in enumerate(out):
    cx,cy,h=path[i]
    im,(ox,oy,k)=view(tk,idx,round(cx,1),round(cy,1),round(h,1))
    if ring:
        age,px,py=ring; im=im.copy(); d=ImageDraw.Draw(im)
        r=(7+40*age)*k; X,Y=(px-ox)*k,(py-oy)*k
        d.ellipse([X-r,Y-r,X+r,Y+r],outline=(255,170,0),width=max(2,int(8-18*age)))
    enc.stdin.write(im.tobytes())
enc.stdin.close(); assert enc.wait()==0
print('done')
