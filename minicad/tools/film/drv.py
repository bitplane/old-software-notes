"""Drives MiniCAD on a hidden display and records it in its own time: a picture per step, never a live recording.
REC=folder records; without it the same steps run fast, for rehearsal."""
import ctypes as C, os, time, json, hashlib, math
from PIL import Image
D=os.environ.get('DISPLAY',':350'); W,H=1024,576; FPS=15
X=C.CDLL('libX11.so.6'); T=C.CDLL('libXtst.so.6'); F=C.CDLL('libXfixes.so.3')
X.XOpenDisplay.restype=C.c_void_p; X.XGetImage.restype=C.c_void_p; X.XDefaultRootWindow.restype=C.c_ulong
X.XKeysymToKeycode.argtypes=[C.c_void_p,C.c_ulong]; X.XStringToKeysym.restype=C.c_ulong; X.XStringToKeysym.argtypes=[C.c_char_p]
X.XKeysymToKeycode.restype=C.c_ubyte
d=C.c_void_p(X.XOpenDisplay(D.encode())); root=X.XDefaultRootWindow(d)
class XI(C.Structure): _fields_=[('w',C.c_int),('h',C.c_int),('xo',C.c_int),('fmt',C.c_int),('data',C.c_void_p),('bo',C.c_int),('u',C.c_int),('bbo',C.c_int),('pad',C.c_int),('depth',C.c_int),('bpl',C.c_int),('bpp',C.c_int)]
class CI(C.Structure): _fields_=[('x',C.c_short),('y',C.c_short),('w',C.c_ushort),('h',C.c_ushort),('xh',C.c_ushort),('yh',C.c_ushort),('serial',C.c_ulong),('px',C.POINTER(C.c_ulong)),('atom',C.c_ulong),('name',C.c_char_p)]
F.XFixesGetCursorImage.restype=C.POINTER(CI); F.XFixesGetCursorImage.argtypes=[C.c_void_p]
F.XFixesQueryExtension(d,C.byref(C.c_int()),C.byref(C.c_int())); F.XFixesQueryVersion(d,C.byref(C.c_int(4)),C.byref(C.c_int()))
X.XFree.argtypes=[C.c_void_p]; X.XDestroyImage if 0 else None
REC=os.environ.get('REC'); ev=[]; vt=0.0; px,py=600,300; last=None; seg=None; segs=[]; curs={}
if REC: os.makedirs(REC,exist_ok=True)
def raw():
    p=X.XGetImage(d,C.c_ulong(root),0,0,W,H,C.c_ulong(0xffffffff),2); i=C.cast(p,C.POINTER(XI)).contents
    b=C.string_at(i.data,i.bpl*i.h); C.CDLL(None).free(C.c_void_p(i.data)); X.XFree(p); return b
def img(b=None): return Image.frombuffer('RGB',(W,H),b or raw(),'raw','BGRX',0,1)
def shot(n): img().save(f'shots/{n}.png',compress_level=3)
def cursor():
    q=F.XFixesGetCursorImage(d); c=q.contents; n=c.w*c.h
    b=b''.join(int(c.px[k]&0xffffffff).to_bytes(4,'little') for k in range(n)); h=hashlib.md5(b).hexdigest()[:8]
    if h not in curs:
        curs[h]=[c.xh,c.yh]
        if REC: Image.frombuffer('RGBA',(c.w,c.h),b,'raw','BGRA',0,1).save(f'{REC}/cur_{h}.png')
    X.XFree(q); return h
def np_black(b):
    import numpy as np
    a=np.frombuffer(b,np.uint32)&0xffffff; return float((a==0).mean())
def cap():
    """one picture at the present film time"""
    global last
    if not REC: return
    b=raw()
    for _ in range(60):                      # a closing dialog leaves a black hole for a moment: wait until it's painted
        if np_black(b)<.05: break
        time.sleep(.1); b=raw()
    h=hashlib.md5(b).hexdigest()[:12]; f=f'{REC}/{h}.png'
    if not os.path.exists(f): img(b).save(f,compress_level=1)
    ev.append(dict(t=round(vt,3),img=h,x=px,y=py,cur=cursor(),seg=seg))
def _mv(x,y): T.XTestFakeMotionEvent(d,-1,int(round(x)),int(round(y)),C.c_ulong(0)); X.XFlush(d)
def btn(n,down): T.XTestFakeButtonEvent(d,n,down,C.c_ulong(0)); X.XFlush(d)
def mv(x,y,dur=None,live=1):
    global px,py,vt
    if (x,y)==(px,py): return
    if not REC:
        for k in (.5,1): _mv(px+(x-px)*k,py+(y-py)*k); time.sleep(.08)
        px,py=x,y; time.sleep(.2); return
    L=math.hypot(x-px,y-py); dur=dur or min(1.25,.35+L/650); n=max(3,int(dur*FPS)); x0,y0=px,py
    nx,ny=(y-y0)/(L or 1),-(x-x0)/(L or 1); bow=min(14,L*.04)
    for k in range(1,n+1):
        s=k/n; e=s*s*(3-2*s); w=math.sin(math.pi*e)*bow; px,py=x0+(x-x0)*e+nx*w,y0+(y-y0)*e+ny*w
        if k==n: px,py=x,y
        _mv(px,py); time.sleep(.07); vt+=1/FPS; cap()
def wait(s):
    global vt
    if REC: vt+=s; cap()
def down(n=1): btn(n,1); ev.append(dict(t=round(vt,3),btn=1,seg=seg))
def up(n=1): btn(n,0); ev.append(dict(t=round(vt,3),btn=0,seg=seg))
def c(x,y,settle=1.0,hold=.15,after=.25,n=1):
    global vt
    mv(x,y)
    if REC: vt+=.12
    down(n); time.sleep(hold)
    if REC: cap(); vt+=.13
    up(n); time.sleep(settle); wait(after)
def dc(x,y,settle=1.2,after=.3):
    global vt
    mv(x,y)
    if REC: vt+=.1
    for i in 1,2: down(); time.sleep(.06); vt+=.06; up(); time.sleep(.06); vt+=.06
    time.sleep(settle); wait(after)
def drag(x,y,x2,y2,settle=1.2,hold=.8):
    global vt
    mv(x,y); down(); time.sleep(hold); wait(.2); mv(x2,y2); time.sleep(.3); up(); time.sleep(settle); wait(.3)
def kc(k): return X.XKeysymToKeycode(d,X.XStringToKeysym(k.encode()))
def kev(k,dn): T.XTestFakeKeyEvent(d,kc(k),dn,C.c_ulong(0)); X.XFlush(d)
def key(s,settle=1.0,after=.3):
    p=s.split('+'); p=[{'ctrl':'Control_L','shift':'Shift_L'}.get(q,q) for q in p]
    ev.append(dict(t=round(vt,3),key=s,seg=seg))
    for q in p: kev(q,1); time.sleep(.05)
    for q in p[::-1]: kev(q,0); time.sleep(.03)
    time.sleep(settle); wait(after)
N={"'":('apostrophe',0),'"':('apostrophe',1),'-':('minus',0),'.':('period',0),' ':('space',0),'\\':('backslash',0),':':('semicolon',1),'/':('slash',0),'_':('minus',1)}
def typ(s):
    global vt
    for ch in s:
        k,sh=N.get(ch,(ch.lower(),ch.isupper()))
        if sh: kev('Shift_L',1)
        kev(k,1); time.sleep(.03); kev(k,0)
        if sh: kev('Shift_L',0)
        time.sleep(.12); wait(.16)
    time.sleep(.3)
def zoom(x=0,y=0,w=W,dur=.9): ev.append(dict(t=round(vt,3),zoom=[x,y,w],dur=dur,seg=seg))
LEN={}
if os.path.exists('voice/len.json'): LEN=json.load(open('voice/len.json'))
s0=0
def say(name,gap=.35):
    """begin a line: waits until the line before it is over"""
    global seg,vt,s0
    endseg(); seg=name; s0=vt; segs.append(dict(name=name,t=round(vt,3),gap=gap)); cap()
def at(fr):
    """wait until this share of the line has been spoken"""
    global vt
    t=s0+LEN.get(seg,3)*fr
    if REC and vt<t: vt=t; cap()
def endseg():
    global vt
    if seg:
        t=s0+LEN.get(seg,3)+segs[-1]['gap']
        if vt<t: vt=t
        cap()
def finish():
    endseg()
    if REC: json.dump(dict(ev=ev,segs=segs,curs=curs,end=vt),open(f'{REC}/log.json','w'))
