"""stills.py - what the film shows: the program's screen by whole steps of enlargement (2, 3 or 4 times), the two close views side by side, and the end card
layouts: ('full',) all of the screen x2.  ('wide',top) 336 rows from top x3, the two command lines below.  ('part',left,top) 640x360 x3.  ('near',left,top) 480x270 x4.  ('pair',) f3 and g2 side by side"""
import functools,json,pickle,zlib,bisect
import numpy as np
from PIL import Image,ImageDraw,ImageFont
import plan
R=plan.R; W,H=1920,1080; INK=235; SANS='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'; T=plan.TAKES
class Scene:
    def __init__(s,n): j=json.load(open(f'{R}rec/{n}.json')); s.F=pickle.load(open(f'{R}rec/{n}.pkl','rb')); s.T=[t for t,_ in s.F]; s.M=sorted(j['marks'],key=lambda m:m[1]); s.name=n; s.at=dict(s.M,**{n_:a for n_,a,_ in plan.MARKS.get(n,[])})
    def index(s,t): return max(0,bisect.bisect_right(s.T,t)-1)
    @functools.lru_cache(12)
    def frame(s,i): a=np.frombuffer(zlib.decompress(s.F[i][1]),np.uint8).reshape(480,640); return np.where(a>100,INK,0).astype(np.uint8)
def up(a,k): return a.repeat(k,0).repeat(k,1)
def lay(f,L,light=()):
    o=np.zeros((H,W,3),np.uint8); k=L[0]
    if k=='full': o[60:1020,320:1600]=up(f,2)[...,None]
    elif k=='wide':       # the drawing can glide by film pixels, the lines keep their thickness
        y=int(round(L[1]*3)); o[:1004]=up(f,3)[y:y+1004][...,None]; o[1008:]=up(f[456:480],3)[...,None]; o[1004:1006]=60
        for x0,y0,x1,y1 in light: q=o[max(0,3*y0-y):3*y1-y,3*x0:3*x1]; q[q[...,0]<60]=(38,70,112)
    elif k in('part','near'):       # a negative left leaves a margin
        z=4 if k=='near' else 3; m=max(0,-L[1]); g=np.zeros((480,640+m),np.uint8); b=np.zeros_like(g,bool); g[:,m:]=f
        for r,c0,c1 in light: b[15+19*r-9:15+19*r+10,m+8*c0-2:m+8*c1+2]=1
        x,y=L[1]+m,L[2]; w,h=W//z,H//z; g=g[y:y+h,x:x+w]; b=b[y:y+h,x:x+w]; q=np.repeat(g[...,None],3,2); q[b&(g<60)]=(38,70,112); a=q.repeat(z,0).repeat(z,1); o[:a.shape[0],:a.shape[1]]=a
    elif k=='pair':
        for i,(m,x) in enumerate((('f3.close',PAIR[0]),('g2.close',PAIR[0]))):
            s=scene(T[-1] if m not in scene(T[0]).at else T[0]); a=up(s.frame(s.index(s.at[m]+1))[PAIR[1]:PAIR[1]+336,x:x+316],3); o[36:36+1008,i*972:i*972+948]=a[...,None]
        o[:,958:962]=60
    return Image.fromarray(o)
PAIR=(180,45)
@functools.lru_cache(4)
def scene(n): return Scene(n)
@functools.lru_cache(1)
def card(): im=Image.new('RGB',(W,H),(0,0,0)); ImageDraw.Draw(im).text((W/2,H/2),'PC-DOGS 3.1B, DOS, 1988',font=ImageFont.truetype(SANS,50),fill=(222,222,228),anchor='mm'); return im
@functools.lru_cache(8)
def frame(k,u):
    if k=='*card': return card()
    if k=='*pair': return lay(None,('pair',))
    s=scene(T[-1]); m,L=plan.STILL[k]; return lay(s.frame(s.index(s.at[m]+.6)),L)
KEYS=[]; BANDS=[]        # (film second, layout); (from, to, (first row, last row))
def look(t):
    i=bisect.bisect_right([k[0] for k in KEYS],t+1e-6)-1; a=KEYS[max(0,i)]; p=KEYS[i-1] if i>0 else a
    if p[1][0]==a[1][0]=='wide' and p[1]!=a[1] and t<a[0]+.8 and not a[2]: e=(t-a[0])/.8; e=e*e*(3-2*e); return ('wide',p[1][1]+(a[1][1]-p[1][1])*e)
    return a[1]
def light(t): return tuple(sorted({r for a,b,r in BANDS if a<=t<b}))
class Shot:
    def __init__(s): s.key=None; s.im=None
    def at(s,k,u,t):
        q=scene(k); key=(k,q.index(u),look(t),light(t))
        if key!=s.key: s.im=lay(q.frame(key[1]),key[2],key[3]); s.key=key
        return s.im
def when(voice,l,o):
    P=sorted((a,b,t) for q,a,b,t in voice if q==l)
    for a,b,t in P:
        if o<b: return t+max(0,o-a)
    return P[-1][2]+P[-1][1]-P[-1][0]+max(0,o-P[-1][1] if o<50 else 0)
def whole_film(verbose=False):
    d=plan.dur; tl=[]; v=[]; T0=0.; said=.7-plan.GAP
    def still(k,l,extra=.3):
        nonlocal T0,said
        t=max(said+plan.GAP,T0); v.append((l,0,d(l),t)); said=t+d(l); e=said+extra; tl.extend([(k,0,0,T0,t),(k,0,e-t,t,e)]); T0=e
    def fill():
        nonlocal T0
        if T0<said+.3: k,x,y,s,e=tl[-1]; tl.append((k,y,y,T0,said+.3)); T0=said+.3
    still('*open','a1'); still('*open2','a2')
    for sc in dict.fromkeys(plan.TAKES): fill(); o,w,T0,said=plan.build(T0,said,verbose,(sc,)); tl.extend(o); v.extend(w)
    fill()
    if plan.PAIR:                   # the two close views side by side, during g2
        a,b=(when(v,*q) for q in plan.PAIR); n=[]
        for k,x,y,s,e in tl:
            if e<=a or s>=b: n.append((k,x,y,s,e)); continue
            f=lambda t: x+(y-x)*((t-s)/(e-s)) if e>s else x
            if s<a: n.append((k,x,f(a),s,a))
            n.append(('*pair',0,0,max(s,a),min(e,b)))
            if e>b: n.append((k,f(b),y,b,e))
        tl=n
    KEYS.clear()
    for m,L,cut in plan.LOOKS:
        for k,x,y,s,e in tl:
            if k[0]!='*' and m in scene(k).at and (x<=scene(k).at[m]<y or x==y==scene(k).at[m]): u=scene(k).at[m]; KEYS.append((s+(e-s)*((u-x)/(y-x) if y>x else 0),L,cut)); break
        else: raise SystemExit('no such moment in the film: '+m)
    KEYS.sort(key=lambda k:k[0]); BANDS[:]=[(when(v,*a),when(v,*b),r) for a,b,r in plan.LIGHT]
    tl.append(('*card',0,1,T0,T0+4)); return tl,v,T0+4
