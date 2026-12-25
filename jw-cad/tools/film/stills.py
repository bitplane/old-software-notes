"""stills.py - the parts of the film that aren't a recording: the finished drawing at the start and the end, closer looks, the captions under the picture, and the end card"""
import functools
from PIL import Image,ImageDraw,ImageFont
import plan
R=plan.R; W,H=1920,1080; ROW=960; BACK=(20,20,26); INK=(222,222,228); SANS='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
def monitor(im): return im.resize((1280,960),0)
def framed(q): im=Image.new('RGB',(W,H),BACK); im.paste(q,(320,0)); return im
@functools.lru_cache(4)
def screen(f): return framed(monitor(Image.open(f).convert('RGB')))
@functools.lru_cache(1)
def card():
    im=Image.new('RGB',(W,H),BACK); ImageDraw.Draw(im).text((W/2,H/2),'Jw_cad 2.22B, DOS, 1998',font=ImageFont.truetype(SANS,50),fill=INK,anchor='mm'); return im
def closer(im,b):
    """a part of a 640x480 picture: left, top, width"""
    x,y,w=b; k=4; return framed(im.resize((2560,1920),0).resize((1280,960),Image.LANCZOS,box=(x*k,y*k,(x+w)*k,(y+w*.75)*k)))
ALL=(0,0,640); BED=(205,85,345); YARD=(148,80,490); SIZE=(272,132,264); TWO=(228,102,304)
OPEN=[(0,ALL),(.2,ALL),(1.3,BED),(3.0,BED),(4.2,YARD),(99,YARD)]           # a2: seconds into the line, and the part of the screen
END=[(0,ALL),(1.5,ALL),(2.7,TWO),(99,TWO)]                                  # j2
def between(V,u):
    for (a,p),(b,q) in zip(V,V[1:]):
        if a<=u<=b: e=(u-a)/(b-a); e=e*e*(3-2*e); return tuple(round(m+(n-m)*e,2) for m,n in zip(p,q))
@functools.lru_cache(1)
def picture(): return Image.open(R+'plan/picture.png').convert('RGB')
@functools.lru_cache(2)
def near(b): return screen(R+'plan/picture.png') if b==ALL else closer(picture(),b)
LOOKS=[]        # film seconds and parts of the screen, for closer looks at a recording
def view(t):
    for V in LOOKS:
        if V[0][0]<t<V[-1][0]: b=between(V,t); return None if b==ALL else b
def frame(k,u):
    if k=='*picture': return screen(R+'plan/picture.png')
    if k=='*open': return near(between(OPEN,u))
    if k=='*end': return near(between(END,u))
    if k=='*card': return card()
    raise ValueError(k)
def when(voice,l,o):
    """the second of the film when the voice is o seconds into line l"""
    P=sorted((a,b,t) for q,a,b,t in voice if q==l)
    for a,b,t in P:
        if o<b: return t+max(0,o-a)
    return P[-1][2]+P[-1][1]-P[-1][0]
def captions(voice):
    """[(from, to, the text so far, the whole text)]"""
    o=[]; L=sorted((min(t for q,a,b,t in voice if q==l),l) for l in {v[0] for v in voice})
    for i,(t0,l) in enumerate(L):
        c=plan.CAPS.get(l)
        if not c: continue
        end=when(voice,l,1e9)+max(.9,plan.EXTRA.get(l,0))
        if i+1<len(L): end=min(end,L[i+1][0]-.1)
        s=''; full=''.join(p for _,p in c); T=[when(voice,l,a) for a,_ in c]+[end]
        for (_,p),a,b in zip(c,T,T[1:]): s+=p; o.append((a,b,s,full))
    return o
FONT=ImageFont.truetype(SANS,42)
@functools.lru_cache(4)
def _strip(s,full):
    im=Image.new('RGB',(W,H-ROW),BACK); d=ImageDraw.Draw(im); d.text(((W-d.textlength(full,font=FONT))/2,(H-ROW)/2+15),s,font=FONT,fill=INK,anchor='ls'); return im.tobytes()
def strip(C,t):
    for a,b,s,full in C:
        if a<=t<b: return _strip(s,full)
def whole_film(verbose=False):
    d=plan.dur; tl=[]; v=[]; T=0.; said=.8-plan.GAP
    for k,l in ('*picture','a1'),('*open','a2'):
        t=max(said+plan.GAP,T); v.append((l,0,d(l),t)); said=t+d(l); e=said+.35
        if k=='*open': tl+=[(k,0,0,T,t),(k,0,e-t,t,e)]
        else: tl.append((k,0,0,T,e))
        T=e
    for sc in 't0','t1','t2':
        if T<said+.3: k,x,y,s,e=tl[-1]; tl.append((k,y,y,T,said+.3)); T=said+.3      # the last picture stays until its words are said
        o,w,T,said=plan.build(T,said,verbose,(sc,)); tl.extend(o); v.extend(w)
    if T<said+.3: k,x,y,s,e=tl[-1]; tl.append((k,y,y,T,said+.3)); T=said+.3
    t=max(said+plan.GAP,T); v.append(('j2',0,d('j2'),t)); said=t+d('j2'); E=said+2.0; tl+=[('*end',0,0,T,t),('*end',0,E-t,t,E),('*card',0,1,E,E+4)]
    a=when(v,'i1',3.7); b=min(t for q,_,_,t in v if q=='i2'); LOOKS[:]=[[(a,ALL),(a+1.0,SIZE),(b-.75,SIZE),(b-.02,ALL)]]
    return tl,v,E+4
