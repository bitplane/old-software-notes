#!/usr/bin/env python3
# take/*/take.json (frames grabbed at 30/s) + audio/*.wav -> film/versacad-mac.mp4, 1920x1080, 30/s.
# Each step is cut to its narration: still stretches are shortened, long actions sped up a little,
# the view zooms on what is talked about, and a ring marks each press of the mouse button.
import json, os, wave, array, subprocess, functools, sys
from PIL import Image, ImageDraw
W=os.environ['WORK']; F=30
takes={k:json.load(open(f'{W}/take/{k}/take.json')) for k in ('a','b','b2','b3','c','d','e','f','g')}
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
@functools.lru_cache(maxsize=None)
def pink(idx):
    im=Image.open(f'{W}/take/g/{idx}.png').convert('RGB').crop((205,135,510,170))
    return any(c[0]>240 and 120<c[1]<200 and 120<c[2]<200 for _,c in im.getcolors(100000))
FULL=(320,240,480); DRAW=(322,250,312); WHOLE=(320,238,372)
S=[]
def s(src,lines,views,**o): S.append((src,lines,views,o))
g=('g','end')
s([g],[('intro1',0)],[(0,(322,250,330)),(1,DRAW)],drift=True,tail=0)
s([g],[('intro2',0)],[(0,DRAW),(.5,FULL),(1,WHOLE)],drift=True)
s([g],[('why',0)],[(0,WHOLE),(.5,(300,250,318)),(1,DRAW)],drift=True)
def a(tk,n,lines,views,**o): s([(tk,n)],lines,views,**o)
a('a','view',[('view',0)],[(0,FULL),(.12,(320,120,300)),(.9,FULL)])
a('a','colour',[('colour',0)],[(0,FULL),(.12,(320,110,260)),(.92,FULL)])
a('a','line',[('line',0)],[(0,(230,130,270))])
a('a','abs',[('abs',0)],[(0,(300,190,360))])
a('a','polar',[('polar',0)],[(0,(300,170,340))])
a('a','rel',[('rel',0)],[(0,(320,180,350))])
a('a','toe',[('toe',0),('toeb',.55)],[(0,(330,190,350)),(.7,(318,200,320))])
a('b','fillet',[('fillet',0)],[(0,FULL),(.45,(320,150,300))])
a('b','fillet2',[('fillet2',0)],[(0,(322,215,320))])
a('b','toe2',[('toe2',0)],[(0,FULL),(.5,(440,210,260))])
a('b','chamfer',[('chamfer',0)],[(0,FULL),(.45,(200,230,240))])
a('b2','bars',[('bars',0),('barsb',.3),('barsc',.7)],[(0,(340,190,360))])
a('b3','mirror1',[('mirror1',0)],[(0,FULL),(.3,(270,200,400)),(.7,FULL)])
a('b3','mirror2',[('mirror2',0)],[(0,FULL),(.8,WHOLE)])
a('c','lacing',[('lacing',0),('lacingb',.6)],[(0,FULL),(.35,(330,200,340))])
a('c','hatch1',[('hatch1',0),('hatch1b',.55)],[(0,FULL),(.75,(340,190,340))])
a('c','hatch2',[('hatch2',0)],[(0,(340,190,340)),(.7,(370,260,240))])
a('d','dim',[('dim',0),('dimb',.55)],[(0,FULL)])
a('d','dim2',[('dim2',0)],[(0,(322,240,360)),(.75,(318,320,240))])
a('d','dim3',[('dim3',0)],[(0,(340,230,370)),(.8,(520,270,240))])
a('e','title',[('title',0),('titleb',.55)],[(0,FULL)])
s([('e','title2'),('f','save#title')],[('titlec',0),('titled',.45)],[(0,FULL),(.75,WHOLE)])
a('f','save',[('save',0)],[(0,FULL)])
a('f','quit',[('quit',0)],[(0,FULL)])
a('f','restart',[],[(0,FULL)])
a('f','open',[('open',0)],[(0,FULL),(.75,WHOLE)])
s([g],[('end1',0)],[(0,WHOLE),(1,DRAW)],drift=True)
s([g],[('end2',0)],[(0,DRAW),(1,(322,250,336))],drift=True,tail=2.0)
out=[]; say=[]
for src,lines,views,o in S:
    fr=[]
    for tk,n in src:
        if n=='save#title':
            f,_,_=seg(tk,'save'); fr+=[f[0][:2]+(None,)]*75; continue
        f,clicks,length=seg(tk,n)
        if tk=='g':   # only the frames with the title no longer selected
            f=[x for x in f if not pink(x[1])]
        fr+=f
    hold=o.get('hold',.5); short=[]; run=0; prev=None
    for x in fr:
        key=(x[0],x[1]); run=run+1 if key==prev else 0; prev=key
        if run<int(hold*F) or x[2] or src[-1][1]=='save#title': short.append(x)
    voice=sum(dur(l) for l,_ in lines)+.45*len(lines)
    n=len(short)
    still=src==[g]
    if still:   # the finished drawing: as long as the words need
        need=int((voice+.2)*F); short=(short*(need//max(1,n)+2))[:need]; short=[x[:2]+(None,) for x in short]; n=need
    elif src[-1][1]!='save#title':
        target=max(int((voice+1.2)*F),int(n/1.12))
        if n>target: short=[short[int(i*n/target)] for i in range(target)]; n=target
    need=int((voice+.15)*F)
    t=.15; at=[]
    for l,frac in lines:
        t=max(t,frac*max(n,need)/F); at.append((l,t)); t+=dur(l)+.3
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
        v=[v for f,v in views if f<=p+1e-9][-1]
        if o.get('drift'):
            for (f0,v0),(f1,v1) in zip(views,views[1:]):
                if f0<=p<=f1: e=(p-f0)/(f1-f0); v=tuple(v0[j]+(v1[j]-v0[j])*e for j in range(3))
        out.append((x,v,bool(o.get('drift'))))
total=len(out); print('seconds',round(total/F,1))
for t,l in say: print(l,round(t,1),end='; ')
print()
# zoom: 0.8 s from one view to the next
pos=start=tgt=out[0][1]; t=1.0; path=[]
for x,v,drift in out:
    if drift: pos=start=tgt=v; t=1.0; path.append(pos); continue
    if v!=tgt: start=pos; tgt=v; t=0.0
    t=min(1.0,t+1/(F*.8)); e=t*t*(3-2*t)
    pos=tuple(start[j]+(tgt[j]-start[j])*e for j in range(3))
    k=len(path)/F; br=1-.012*(1-abs((k/6)%2-1)); path.append((pos[0],pos[1],pos[2]*br))
rate=vo('intro1')[0]; buf=array.array('h',bytes(2*int(total*rate/F+rate)))
for t,l in say:
    r,d=vo(l); assert r==rate; o=int(t*rate); buf[o:o+len(d)]=d
del buf[int(total*rate/F):]
os.makedirs(W+'/film',exist_ok=True)
with wave.open(W+'/film/voice.wav','wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(rate); w.writeframes(buf.tobytes())
m=subprocess.run(['ffmpeg','-hide_banner','-nostats','-i',W+'/film/voice.wav','-af','loudnorm=I=-16.5:TP=-2:LRA=11:print_format=json','-f','null','-'],capture_output=True,text=True,check=True).stderr
m=json.loads('{'+m.rsplit('{',1)[1].split('}')[0]+'}')
af=(f"loudnorm=I=-16.5:TP=-2:LRA=11:linear=true:measured_I={m['input_i']}:measured_TP={m['input_tp']}:"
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
    '-i',W+'/film/voice.wav','-af',af,'-c:v','libx264','-preset','medium','-crf','18','-threads','4','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-ac','2',
    '-t',f'{total/F:.3f}','-movflags','+faststart',W+'/film/versacad-mac.mp4'],stdin=subprocess.PIPE)
for i,((tk,idx,ring),_,_) in enumerate(out):
    cx,cy,h=path[i]
    im,(ox,oy,k)=view(tk,idx,round(cx,1),round(cy,1),round(h,2))
    if ring:
        age,px,py=ring; im=im.copy(); d=ImageDraw.Draw(im)
        r=(7+40*age)*k; X,Y=(px-ox)*k,(py-oy)*k
        d.ellipse([X-r,Y-r,X+r,Y+r],outline=(255,170,0),width=max(2,int(8-18*age)))
    enc.stdin.write(im.tobytes())
enc.stdin.close(); assert enc.wait()==0
print('done')
