#!/usr/bin/env python3
# take/*/take.json (frames grabbed at 30/s) + audio/*.wav -> film/macdraft-1.mp4, 1920x1080, 30/s.
# Each step is cut to its narration: still stretches are shortened, long actions sped up a little,
# the view zooms on what is talked about, and a ring marks each press of the mouse button.
import json, os, wave, array, subprocess, functools, sys
from PIL import Image, ImageDraw
W=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); F=30
takes={k:json.load(open(f'{W}/take/{k}/take.json')) for k in ('a','a2','b','c','c2')}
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
FULL=(320,240,480); DRAW=(320,256,440)
# segment: (source pieces, [(voice line, earliest start as a fraction)], [(fraction, view)], extra options)
S=[]
def s(src,lines,views,**o): S.append((src,lines,views,o))
t2=('c2','tour2')
s([t2],[('intro1',0),('intro2',.2),('intro3',.52)],[(0,(320,256,436)),(.22,FULL),(.5,(320,256,420)),(.78,(320,190,330)),(.9,(320,200,345)),(1,(320,256,440))],drift=True)
def a(n,lines,views,tk='a',**o): s([(tk,n)],[(l,f) for l,f in lines],views,**o)
a('scale',[('scale',0)],[(0,FULL),(.2,(254,150,300)),(.7,(254,150,265)),(.76,FULL),(1,(320,240,430))],drift=True)
a('showsize',[('showsize',0)],[(0,(340,150,320))])
a('box',[('box',0)],[(0,(320,250,400)),(.3,(324,290,280)),(.85,(324,270,360))])
a('boards',[('boards',0)],[(0,(320,200,370)),(.6,(324,280,300))])
a('wheels',[('wheels',0)],[(0,(320,230,450)),(.3,(320,305,340))])
a('align',[('align',0)],[(0,(320,300,330)),(.28,(310,225,390)),(.78,(324,320,270))])
a('spokes',[('spokes',0),('spokes2',.34),('spokes3',.68)],[(0,(320,300,350)),(.35,(320,320,290)),(.7,(320,300,350))])
a('canvas',[('canvas',0),('canvas2',.66)],[(0,(320,200,400)),(.2,(320,190,360))])
a('smooth',[('smooth',0)],[(0,(320,200,410)),(.75,(320,170,320))])
a('back',[('back',0)],[(0,(320,240,370))])
a('bows',[('bows',0)],[(0,(320,215,370)),(.8,(324,190,300))],tk='a2')
a('tongue',[('tongue',0),('tongue2',.35)],[(0,(320,240,450)),(.2,(360,300,350)),(.8,(320,240,450))],tk='b')
a('xx',[('xx',0)],[(0,FULL),(.3,(270,250,300)),(.62,(245,285,200)),(.93,FULL)],tk='b',hold=.45)
a('dimbox',[('dimbox',0),('dimbox2',.55)],[(0,(320,360,300)),(.55,(324,400,220))],tk='b')
a('dimtop',[('dimtop',0)],[(0,(324,140,300))],tk='b')
a('dimbow',[('dimbow',0)],[(0,(250,160,240))],tk='b')
a('dimhigh',[('dimhigh',0)],[(0,(260,250,440))],tk='b')
a('title',[('title',0),('title2',.4)],[(0,FULL),(.45,(320,380,250)),(.85,DRAW)],tk='b',cut=True)
a('save',[('save',0)],[(0,FULL),(.2,(320,200,370)),(.85,FULL)],tk='b')
a('quit',[('quit',0)],[(0,FULL)],tk='b')
a('restart',[('restart',0)],[(0,FULL)],tk='b')
a('open',[('open',0)],[(0,FULL),(.15,(320,200,370)),(.85,FULL)],tk='b')
s([('c','tidy'),('c2','tidy')],[('open2',0)],[(0,FULL)])
s([('c2','tour1')],[('tour1',0)],[(0,(320,256,478)),(1,(320,256,432))],tail=3.0,drift=True)
out=[]; say=[]; rings=[]
for src,lines,views,o in S:
    fr=[]
    for tk,n in src:
        f,clicks,length=seg(tk,n)
        if o.get('cut'):   # title: stop after the text is let go of, leaving out a menu pick that changed nothing
            f=f[:int((clicks[-2]-.9)*F)]+f[int((clicks[-1]-.7)*F):]
        if n=='box':   # let the finished size be read before the button comes up
            i=int((clicks[-1]+3.05)*F); f=f[:i+1]+[f[i][:2]+((1.0,-2000,-2000),)]*40+f[i+1:]
        fr+=f
    # shorten still stretches
    hold=o.get('hold',.6); short=[]; run=0; prev=None
    for x in fr:
        key=(x[0],x[1]); run=run+1 if key==prev else 0; prev=key
        if run<int(hold*F) or x[2]: short.append(x)
    voice=sum(dur(l) for l,_ in lines)+.6*len(lines)
    n=len(short)
    target=max(int((voice+2.0*len(lines))*F),int(n/1.7))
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
        v=[v for f,v in views if f<=p+1e-9][-1]
        if o.get('drift'):   # glide from each keyframe to the next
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
    pos=tuple(start[j]+(tgt[j]-start[j])*e for j in range(3)); path.append(pos)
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
    '-t',f'{total/F:.3f}','-movflags','+faststart',W+'/film/macdraft-1.mp4'],stdin=subprocess.PIPE)
for i,((tk,idx,ring),_,_) in enumerate(out):
    cx,cy,h=path[i]
    im,(ox,oy,k)=view(tk,idx,round(cx,1),round(cy,1),round(h,1))
    if ring:
        age,px,py=ring; im=im.copy(); d=ImageDraw.Draw(im)
        r=(7+40*age)*k; X,Y=(px-ox)*k,(py-oy)*k
        d.ellipse([X-r,Y-r,X+r,Y+r],outline=(255,170,0),width=max(2,int(8-18*age)))
    enc.stdin.write(im.tobytes())
enc.stdin.close(); assert enc.wait()==0
print('done')
