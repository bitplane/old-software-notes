"""stills.py - the parts of the film that aren't a recording: the finished drawing at the start and the end, a closer look at it, and the end card"""
import functools,re
from PIL import Image,ImageDraw,ImageFont
import plan
R=plan.R; W,H=1920,1080; BACK=(20,20,26); INK=(222,222,228); SANS='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
def monitor(im):
    """the program's screen, 640x400 in text and 640x480 in pictures, on the same 1280x960 of glass"""
    return im.resize((1280,960),0) if im.height==480 else im.resize((1280,4800),0).resize((1280,960),Image.BOX)
def framed(q): im=Image.new('RGB',(W,H),BACK); im.paste(q,(320,60)); return im
@functools.lru_cache(4)
def screen(f): return framed(monitor(Image.open(f).convert('RGB')))
@functools.lru_cache(1)
def card():
    im=Image.new('RGB',(W,H),BACK); ImageDraw.Draw(im).text((W/2,H/2),'T-Square 2.3 SS, DOS, 1990',font=ImageFont.truetype(SANS,50),fill=INK,anchor='mm'); return im
VIEWS=[(0,(0,0,640)),(2.3,(0,0,640)),(3.0,(40,12,330)),(3.9,(40,12,330)),(4.7,(300,205,340)),(5.8,(300,205,340)),(6.6,(80,110,466)),(99,(80,110,466))]      # a2: seconds into the line, and the part of the picture: left, top, width
@functools.lru_cache(1)
def large(): return Image.open(R+'plan/picture.png').convert('RGB').resize((2560,1920),0)
@functools.lru_cache(2)
def near(b): x,y,w=b; k=4; return framed(large().resize((1280,960),Image.LANCZOS,box=(x*k,y*k,(x+w)*k,min(1920,(y+w*.75)*k))))
def zoom(u):
    for (a,p),(b,q) in zip(VIEWS,VIEWS[1:]):
        if a<=u<=b: e=(u-a)/(b-a); e=e*e*(3-2*e); return near(tuple(round(m+(n-m)*e,2) for m,n in zip(p,q)))
def frame(k,u):
    if k=='*picture': return screen(R+'plan/picture.png')
    if k=='*zoom': return zoom(u)
    if k=='*card': return card()
    raise ValueError(k)
def whole_film(verbose=False):
    d=plan.dur; tl=[]; v=[]; T=0.; said=.8-plan.GAP
    for k,l in ('*picture','a1'),('*zoom','a2'):
        t=max(said+plan.GAP,T); v.append((l,0,d(l),t)); said=t+d(l); e=said+.35
        if k=='*zoom': tl+=[(k,0,0,T,t),(k,0,e-t,t,e)]
        else: tl.append((k,0,0,T,e))
        T=e
    for sc in 't0','t1','t2','t3':
        if T<said+.3: k,x,y,s,e=tl[-1]; tl.append((k,y,y,T,said+.3)); T=said+.3      # the last picture stays until its words are said
        o,w,T,said=plan.build(T,said,verbose,(sc,)); tl.extend(o); v.extend(w)
    E=max(T,said+3); tl.append(('*picture',0,0,T,E)); tl.append(('*card',0,1,E,E+4)); return tl,v,E+4
