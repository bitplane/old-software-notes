# pointer, keys and native 640x256 pictures of LandScape; run in the box. With rec(dir) on, every step is logged.
import os, sys, time, json, hashlib, subprocess, math, numpy as np
from PIL import Image
W=os.path.dirname(os.path.abspath(__file__)); os.environ['DISPLAY']=':295'
XS=np.floor(86+(np.arange(640)+.5)*4/3+1e-3).astype(int); YS=(42.667+(np.arange(256)+.5)*8/3).astype(int)
OFF=(3,0)            # asked position minus pointer hot spot, Amiga pixels
_fb=None; REC=None; EV=[]; CUE=None; POS=[320,128]
def grab():
    global _fb
    if _fb is None:
        p=W+'/fb/Xvfb_screen0'; h=np.fromfile(p,dtype='>u4',count=25)
        _fb=(np.memmap(p,dtype=np.uint8,mode='r'), int(h[0])+int(h[19])*12, int(h[12]))
    m,off,bpl=_fb
    a=np.stack([m[off+y*bpl:off+y*bpl+4096] for y in YS]).reshape(256,1024,4)
    return a[:,XS][:,:,[2,1,0]].copy()
import ctypes
_X=ctypes.CDLL('libX11.so.6'); _T=ctypes.CDLL('libXtst.so.6'); _X.XOpenDisplay.restype=ctypes.c_void_p; _dp=None
def x(*a):
    global _dp
    if _dp is None: _dp=ctypes.c_void_p(_X.XOpenDisplay(b':295'))
    if a[0]=='mousemove': _T.XTestFakeMotionEvent(_dp,0,int(a[1]),int(a[2]),0); _X.XFlush(_dp)
    elif a[0] in('mousedown','mouseup'): _T.XTestFakeButtonEvent(_dp,int(a[1]),a[0]=='mousedown',0); _X.XFlush(_dp)
    else: subprocess.run(['xdotool',*map(str,a)],check=True,timeout=30)
def settle(prev=None, hold=.2, limit=8.0, need=1.5):
    t=time.time(); last=grab(); since=time.time()
    while time.time()-t<limit:
        time.sleep(.025); cur=grab()
        if not np.array_equal(cur,last): last=cur; since=time.time()
        elif time.time()-since>=hold and (prev is None or not np.array_equal(cur,prev) or time.time()-t>need): break
    return last
def rec(d):
    global REC; REC=d; os.makedirs(d,exist_ok=True)
def emit(a,d,kind='act'):
    if REC is None: return
    k=hashlib.md5(a.tobytes()).hexdigest()[:16]; p=f'{REC}/{k}.png'
    if not os.path.exists(p): Image.fromarray(a).save(p,compress_level=1)
    EV.append({'f':k,'d':round(d,4),'kind':kind,'cue':CUE,'p':list(POS)})
def cue(c):
    global CUE; CUE=c
def dump():
    if REC: json.dump(EV,open(REC+'/events.json','w'))
def disp(ax,ay): return (round(85.333+(ax+OFF[0]+.5)*4/3), round(42.667+(ay+OFF[1]+.5)*8/3))
def mv(ax,ay,dur=None):
    x0,y0=POS; dist=math.hypot(ax-x0,(ay-y0)*2)
    if dist<1: return
    if dur is None: dur=min(1.1,.3+dist/700)
    if REC is None:
        POS[:]=[ax,ay]; prev=grab(); x('mousemove',*disp(ax,ay)); settle(prev,.15); return
    n=max(3,round(dur*30))
    for i in range(1,n+1):
        u=i/n; e=u*u*(3-2*u)
        px,py=x0+(ax-x0)*e, y0+(ay-y0)*e
        if (round(px),round(py))==(round(POS[0]),round(POS[1])): emit(grab(),1/30); continue
        POS[:]=[round(px),round(py)]; prev=grab(); x('mousemove',*disp(*POS))
        emit(settle(prev,.07,3.0,.6),1/30)
def hold(d,kind='hold'):
    emit(settle(hold=.2),d,kind)
def click(ax=None,ay=None,after=.3,dur=None):
    if ax is not None: mv(ax,ay,dur)
    emit(grab(),.08); time.sleep(.15); prev=grab(); x('mousedown',1); time.sleep(.4); x('mouseup',1); time.sleep(.25)
    emit(settle(prev,.5,need=1.0),after,'hold')
def rdown():
    prev=grab(); x('mousedown',3); emit(settle(prev,.4,need=2),.25,'hold')
def rup():
    prev=grab(); x('mouseup',3); emit(settle(prev,.5,need=2),.35,'hold')
def key(k,d=.12):
    prev=grab(); x('keydown',k); time.sleep(.2); x('keyup',k); time.sleep(.12); emit(settle(prev,.12,need=.6),d)
def typ(s,d=.14):
    for c in s:
        k={':':'colon','.':'period',' ':'space','-':'minus','/':'slash'}.get(c,c)
        if c==':' or c.isupper():
            x('keydown','Shift_L'); time.sleep(.08); key('semicolon' if c==':' else c.lower(),d); x('keyup','Shift_L'); time.sleep(.08)
        else: key(k,d)
def view(name,a=None):
    a=grab() if a is None else a
    Image.fromarray(a).resize((1280,1024),0).save(f'{W}/shots/{name}.png')
def cli(args):
    pf=W+'/pos.json'
    if os.path.exists(pf): POS[:]=json.load(open(pf))
    for s in args:
        k,_,v=s.partition(':')
        if k=='m': mv(*map(int,v.split(',')))
        elif k=='c':
            if v: mv(*map(int,v.split(',')))
            click()
        elif k=='rd': rdown()
        elif k=='ru': rup()
        elif k=='key': key(v)
        elif k=='type': typ(v)
        elif k=='sleep': time.sleep(float(v))
        elif k=='shot': view(v,settle(hold=.3))
    json.dump(POS,open(pf,'w'))
if __name__=='__main__': cli(sys.argv[1:])
