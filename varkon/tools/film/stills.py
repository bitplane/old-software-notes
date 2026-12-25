"""stills.py - what the film shows: the screen recording laid out for reading (menus and boxes large beside the drawing, or the editor's text large beside it), the finished drawings, and the end card"""
import functools,json,os,pickle,zlib,bisect
import numpy as np
from PIL import Image,ImageDraw,ImageFont
import plan
R=plan.R; W,H=1920,1080; BLACK=(0,0,0); BACK=(20,20,26); INK=(222,222,228); SANS='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
DR=(291,22,900,764)                 # the drawing window on the screen: left, top, width, height
K=1080/764
class Scene:
    def __init__(s,n):
        j=json.load(open(f'{R}rec/{n}.json')); s.F=pickle.load(open(f'{R}rec/{n}.pkl','rb')); s.T=[t for t,_ in s.F]; s.lut=np.array(j['colours'],np.uint8); s.M=j['marks']; s.ptr=j['ptr']; s.pt=[p[0] for p in s.ptr]; s.clk=[c[0] for c in j['clicks']]; s.skip=j['skip']; s.name=n
        a=dict(s.M); s.ed=[] if n!='t0' else [(a['c1.open'],a['d5.go']),(a['e1.on1'],a['e2.go']),(a['f2.on2'],a['f3.go']),(a['f4.on3'],a['f4.go'])]; s.c={}
    def index(s,t):
        for a,b in s.skip:
            if a<=t<b: t=a
        return max(0,bisect.bisect_right(s.T,t)-1)
    @functools.lru_cache(12)
    def frame(s,i): return np.frombuffer(zlib.decompress(s.F[i][1]),np.uint8).reshape(960,1280)
    def pointer(s,t):
        i=bisect.bisect_right(s.pt,t)-1
        if i<0: return None
        return s.ptr[i][1:]
    def editor(s,t): return any(a<=t<b for a,b in s.ed)
def grow(a,k,w,h):
    "enlarges a piece of the screen: by whole pixels first, then to size, so that thin lines and dots stay even"
    im=Image.fromarray(a); return im.resize((a.shape[1]*k,a.shape[0]*k),0).resize((w,h),Image.BOX if a.shape[1]*k>=w else Image.LANCZOS)
class Shot:
    "one recorded frame, laid out: 'menu', 'text' or 'full' (the drawing alone on white)"
    def __init__(s,sc): s.sc=sc; s.key=None; s.im=None
    def base(s,i,lay,view,light):
        key=(i,lay,view,light)
        if key==s.key: return s.im
        f=s.sc.frame(i); L=s.sc.lut; im=Image.new('RGB',(W,H),BLACK)
        if lay=='menu':
            im.paste(grow(L[f[22:562,0:290]],2,580,1080),(17,0)); x,y,w=view or DR[:3]; h=w*DR[3]/DR[2]; x0,y0,x1,y1=int(x),int(y),min(1191,int(x+w)+2),min(786,int(y+h)+2)
            q=Image.fromarray(L[f[y0:y1,x0:x1]]); q=q.resize((q.width*3,q.height*3),0).resize((1272,1080),Image.BOX if w>420 else Image.LANCZOS,box=((x-x0)*3,(y-y0)*3,min(q.width,(x-x0+w))*3,min(q.height,(y-y0+h))*3)); im.paste(q,(631,0))
        elif lay=='text':
            g=L[f[640:953,2:362]].copy(); u=f[640:953,2:362]; bg=1
            p=u[302:312,2:7]!=bg
            if p[0:4].any() and not p[4:].any(): g[301:313,0:300]=L[bg]            # the editor's bottom line, while it names its file
            for a,b in light:
                z=g[13*a:13*(b+1)+1]; m=(u[13*a:13*(b+1)+1]==bg); z[m]=(255,240,150)
            im.paste(grow(g[:,:352],3,1056,939),(24,70)); im.paste(grow(L[f[22:786,500:1080]],3,820,1080),(1100,0))
        s.key=key; s.im=im; return im
def spot(p,lay,view):
    "where a point of the screen is in the film's picture, and how much larger"
    x,y=p
    if lay=='menu':
        if x<290 and 22<=y<562: return 17+2*x,2*(y-22),2
        vx,vy,vw=view or DR[:3]; k=1272/vw
        if x>=291 and y>=22: X,Y=631+(x-vx)*k,(y-vy)*k; return (X,Y,2) if 631<=X<1900 and 0<=Y<1080 else None
    return None
ARROW=[(0,0),(0,14.5),(3.4,11.4),(5.8,17),(8.3,15.9),(5.9,10.5),(10.4,10.5)]
def point(im,q,press):
    x,y,k=q; im=im.copy(); d=ImageDraw.Draw(im)
    if press<.28: r=10+press*70; d.ellipse((x-r,y-r,x+r,y+r),outline=(255,110,0),width=4)
    d.polygon([(x+a*k,y+b*k) for a,b in ARROW],fill=(0,0,0),outline=(255,255,255),width=2); return im
# --- pictures that stand still
@functools.lru_cache(4)
def scene(n): return Scene(n)
def drawing(n,mark,x0=345,x1=1189): sc=scene(n); f=sc.frame(sc.index(dict(sc.M)[mark]+.3)); return sc.lut[f[22:779,x0:x1]]
WHOLE=(0,0,1920)
@functools.lru_cache(4)
def sheet(k):
    "the finished drawings on a white sheet of 3840x2160"
    im=Image.new('RGB',(3840,2160),(255,255,255)); s=2.75
    def put(a,cx): h=int(a.shape[0]*s); w=int(a.shape[1]*s); im.paste(grow(a,3,w,h),(int(cx-w/2),(2160-h)//2))
    if k=='*solid': put(drawing('t1','i2.front',600,935),1920)
    if k=='*both': put(drawing('t0','h5.still',530,960),1240); put(drawing('t1','i4.small',600,935),2650)
    return im
def between(V,u):
    for (a,p),(b,q) in zip(V,V[1:]):
        if a<=u<=b: e=(u-a)/(b-a); e=e*e*(3-2*e); return tuple(round(m+(n-m)*e,2) for m,n in zip(p,q))
JARS=(560,430,800)                                  # the shelf where the beans end and the jam starts
OPEN=[(0,WHOLE),(1.2,WHOLE),(3.2,JARS),(99,JARS)]
@functools.lru_cache(4)
def near(k,b): x,y,w=b; return sheet(k).resize((W,H),Image.LANCZOS,box=(2*x,2*y,2*(x+w),2*(y+w*9/16)))
@functools.lru_cache(1)
def card(): im=Image.new('RGB',(W,H),BACK); ImageDraw.Draw(im).text((W/2,H/2),'Varkon, Linux, 1997',font=ImageFont.truetype(SANS,50),fill=INK,anchor='mm'); return im
def frame(k,u):
    if k=='*open': return near('*solid',between(OPEN,u))
    if k=='*card': return card()
    return near(k,WHOLE)
def when(voice,l,o):
    """the second of the film when the voice is o seconds into line l"""
    P=sorted((a,b,t) for q,a,b,t in voice if q==l)
    for a,b,t in P:
        if o<b: return t+max(0,o-a)
    return P[-1][2]+P[-1][1]-P[-1][0]+max(0,o-P[-1][1] if o<50 else 0)
LOOKS=[]; LIGHTS=[]
ALL=DR[:3]
def view(t):
    for V in LOOKS:
        if V[0][0]<t<V[-1][0]: b=between(V,t); return None if b==ALL else b
def light(t): return tuple(sorted({r for a,b,r in LIGHTS if a<=t<b}))
def whole_film(verbose=False):
    d=plan.dur; tl=[]; v=[]; T=0.; said=.7-plan.GAP
    def still(k,l,extra=.3):
        nonlocal T,said
        t=max(said+plan.GAP,T); v.append((l,0,d(l),t)); said=t+d(l); e=said+extra; tl.extend([(k,0,0,T,t),(k,0,e-t,t,e)]); T=e
    still('*solid','a1'); still('*open','a2')
    for sc in 't0','t1':
        if T<said+.3: k,x,y,s,e=tl[-1]; tl.append((k,y,y,T,said+.3)); T=said+.3
        o,w,T,said=plan.build(T,said,verbose,(sc,)); tl.extend(o); v.extend(w)
    if T<said+.3: k,x,y,s,e=tl[-1]; tl.append((k,y,y,T,said+.3)); T=said+.3
    still('*both','j1'); still('*both','j2'); still('*both','j3',2.0); tl.append(('*card',0,1,T,T+4))
    w=lambda l,o: when(v,l,o)
    LOOKS[:]=[[(w(*a),ALL),(w(*a)+.9,p),(w(*b)-.9,p),(w(*b),ALL)] for a,b,p in plan.CLOSE]
    LIGHTS[:]=[(w(*a),w(*b),r) for a,b,r in plan.LIGHT]
    return tl,v,T+4
