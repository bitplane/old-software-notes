"""Pointer, keyboard and screen grabs on the hidden display, straight through libX11 (ctypes)."""
import ctypes as C, os, subprocess, time
import numpy as np
X=C.CDLL('libX11.so.6'); T=C.CDLL('libXtst.so.6'); F=C.CDLL('libXfixes.so.3')
X.XOpenDisplay.restype=C.c_void_p; X.XOpenDisplay.argtypes=[C.c_char_p]
D=C.c_void_p(X.XOpenDisplay(os.environ.get('DISPLAY',':329').encode()))
X.XDefaultRootWindow.restype=C.c_ulong; ROOT=C.c_ulong(X.XDefaultRootWindow(D))
W,H=1280,720
class XImage(C.Structure):
    _fields_=[('width',C.c_int),('height',C.c_int),('xoffset',C.c_int),('format',C.c_int),('data',C.c_void_p),
     ('bo',C.c_int),('bu',C.c_int),('bbo',C.c_int),('pad',C.c_int),('depth',C.c_int),('bpl',C.c_int),('bpp',C.c_int)]
class Cur(C.Structure):
    _fields_=[('x',C.c_short),('y',C.c_short),('w',C.c_ushort),('h',C.c_ushort),('xh',C.c_ushort),('yh',C.c_ushort),
     ('serial',C.c_ulong),('pixels',C.POINTER(C.c_ulong)),('atom',C.c_ulong),('name',C.c_char_p)]
X.XGetImage.restype=C.POINTER(XImage)
X.XGetImage.argtypes=[C.c_void_p,C.c_ulong,C.c_int,C.c_int,C.c_uint,C.c_uint,C.c_ulong,C.c_int]
X.XDestroyImage=None
F.XFixesGetCursorImage.restype=C.POINTER(Cur); F.XFixesGetCursorImage.argtypes=[C.c_void_p]
a,b=C.c_int(),C.c_int(); F.XFixesQueryExtension(D,C.byref(a),C.byref(b))
def move(x,y): T.XTestFakeMotionEvent(D,0,int(round(x)),int(round(y)),0); X.XSync(D,0)
def button(down,n=1): T.XTestFakeButtonEvent(D,n,int(down),0); X.XSync(D,0)
def grab(cursor=False):
    p=X.XGetImage(D,ROOT.value,0,0,W,H,0xffffffff,2); im=p.contents
    n=im.bpl*H; arr=np.frombuffer(C.string_at(im.data,n),np.uint8).reshape(H,im.bpl//4,4)[:,:W,:3].copy()
    X.XFree(C.c_void_p(im.data)); X.XFree(p)
    return arr   # BGR
_c={}
def cursor():
    p=F.XFixesGetCursorImage(D); c=p.contents
    if c.serial not in _c:
        q=np.array([c.pixels[i]&0xffffffff for i in range(c.w*c.h)],np.uint32).reshape(c.h,c.w)
        _c[c.serial]=np.stack([(q>>s)&255 for s in (0,8,16,24)],-1).astype(np.uint8)
    r=(int(c.serial),c.xh,c.yh); X.XFree(p); return r
def xdo(*a): subprocess.run(['xdotool',*map(str,a)],check=True)
def key(*k): xdo('key',*k)
def typ(s,delay=12): xdo('type','--delay',delay,'--',s)
def settle(quiet=.35,limit=6):
    """wait until the picture has been still for a while"""
    t0=time.time(); last=grab(); t=time.time()
    while time.time()-t0<limit:
        time.sleep(.06); g=grab()
        if (g!=last).any(): last=g; t=time.time()
        elif time.time()-t>quiet: break
    return last
CMD=(950,704)
def click(x,y,s=.15):
    move(x,y); time.sleep(.15); button(1); time.sleep(.05); button(0); time.sleep(s)
def save(name):
    from PIL import Image
    Image.fromarray(grab()[:,:,::-1]).save(name)
def cmds(*items,shot=None):
    """rehearsal: type lines; '@x,y' clicks a pixel; '!Key' presses"""
    click(*CMD)
    for i in items:
        if i[0]=='@': click(*map(float,i[1:].split(','))); settle()
        elif i[0]=='!': key(i[1:]); settle()
        else: click(*CMD,s=.05); typ(i); key('Return'); settle()
    if shot: save(shot)
import mmap,struct
_p=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','fb','Xvfb_screen0')
if os.path.exists(_p):
    _f=open(_p,'rb'); _m=mmap.mmap(_f.fileno(),0,prot=mmap.PROT_READ); _h=struct.unpack('>25I',_m[:100])
    _off=_h[0]+_h[19]*12; _bpl=_h[12]
    _a=np.frombuffer(_m,np.uint8,offset=_off,count=_bpl*H).reshape(H,_bpl//4,4)
    def grab(): return _a[:,:W,:3].copy()
