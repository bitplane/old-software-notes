"""stills.py - the parts of the film that aren't a recording: the finished drawing at the start and the end, closer looks, marks round buttons, the captions under the picture, and the end card"""
import functools
from PIL import Image,ImageDraw,ImageFont
import plan
R=plan.R; W,H=1920,1080; ROW=960; PW=1440; LEFT=240; BACK=(20,20,26); INK=(222,222,228); SANS='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'; MARK=(255,96,0)
def framed(q): im=Image.new('RGB',(W,H),BACK); im.paste(q,(LEFT,0)); return im
@functools.lru_cache(1)
def card():
    im=Image.new('RGB',(W,H),BACK); ImageDraw.Draw(im).text((W/2,H/2),'MegaCAD Lt 1.5, Windows, 1997',font=ImageFont.truetype(SANS,50),fill=INK,anchor='mm'); return im
def closer(im,b):
    """a part of the 1440x960 picture: left, top, width"""
    x,y,w=b; h=w*2/3; x0,y0=int(x),int(y); q=im.crop((x0,y0,min(PW,int(x+w)+2),min(ROW,int(y+h)+2))); k=2; q=q.resize((q.width*k,q.height*k),0)
    return framed(q.resize((PW,ROW),Image.LANCZOS,box=((x-x0)*k,(y-y0)*k,min(q.width,(x-x0+w)*k),min(q.height,(y-y0+h)*k))))
ALL=(0,0,1440); D16=(420,560,450); D22=(975,362,450); WALL=(600,240,600); LINES=(620,150,540); COPY=(560,460,740); KEEP=(636,110,790)
OPEN=[(0,ALL),(.2,ALL),(1.1,D16),(2.3,D16),(3.3,D22),(4.3,D22),(5.5,WALL),(99,WALL)]      # a2: seconds into the line, and the part of the screen
END=[(0,ALL),(.2,ALL),(1.2,KEEP),(99,KEEP)]                                                # h2
def between(V,u):
    for (a,p),(b,q) in zip(V,V[1:]):
        if a<=u<=b: e=(u-a)/(b-a); e=e*e*(3-2*e); return tuple(round(m+(n-m)*e,2) for m,n in zip(p,q))
@functools.lru_cache(4)
def picture(n): return Image.open(f'{R}plan/{n}.png').convert('RGB')
@functools.lru_cache(4)
def near(n,b): return framed(picture(n)) if b==ALL else closer(picture(n),b)
LOOKS=[]        # film seconds and parts of the screen, for closer looks at a recording
def view(t):
    for V in LOOKS:
        if V[0][0]<t<V[-1][0]: b=between(V,t); return None if b==ALL else b
def ringed(im,r):
    """a mark round a button: middle and size"""
    x,y,w,h=r; im=im.copy(); ImageDraw.Draw(im).rectangle((x-w/2-5,y-h/2-5,x+w/2+4,y+h/2+4),outline=MARK,width=4); return im
def frame(k,u):
    if k=='*picture': return near('picture',ALL)
    if k=='*open': return near('picture',between(OPEN,u))
    if k=='*dxf': return near('picture-dxf',ALL)
    if k=='*end': return near('picture',between(END,u))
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
    def still(k,l,extra=.35):
        nonlocal T,said
        t=max(said+plan.GAP,T); v.append((l,0,d(l),t)); said=t+d(l); e=said+extra; tl.extend([(k,0,0,T,t),(k,0,e-t,t,e)]); T=e
    still('*picture','a1'); still('*open','a2')
    for sc in 't0','t1','t2':
        if T<said+.3: k,x,y,s,e=tl[-1]; tl.append((k,y,y,T,said+.3)); T=said+.3      # the last picture stays until its words are said
        o,w,T,said=plan.build(T,said,verbose,(sc,)); tl.extend(o); v.extend(w)
    if T<said+.3: k,x,y,s,e=tl[-1]; tl.append((k,y,y,T,said+.3)); T=said+.3
    t=max(said+plan.GAP,T); v.append(('h1',0,d('h1'),t)); m=t+1.2; said=t+d('h1'); e=said+.35; tl+=[('*picture',0,0,T,m),('*dxf',0,0,m,e)]; T=e
    still('*end','h2',2.0); tl.append(('*card',0,1,T,T+4))
    w=lambda l,o: when(v,l,o)
    LOOKS[:]=[[(w(*a),ALL),(w(*a)+1.0,p),(w(*b)-1.0,p),(w(*b),ALL)] for a,b,p in plan.CLOSE]
    return tl,v,T+4
