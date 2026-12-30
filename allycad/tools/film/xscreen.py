"""Pointer, keys and pictures on the hidden display, through Xlib/XTest (no extra packages)."""
import ctypes as C, ctypes.util as U, mmap, struct, time, os
import numpy as np
D=os.environ.get("DISPLAY",":340"); W0=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def lib(n,so): return C.CDLL(U.find_library(n) or so)
X=lib("X11","libX11.so.6"); T=lib("Xtst","libXtst.so.6"); F=lib("Xfixes","libXfixes.so.3")
X.XOpenDisplay.restype=C.c_void_p; X.XStringToKeysym.restype=C.c_ulong; X.XStringToKeysym.argtypes=[C.c_char_p]
X.XKeysymToKeycode.argtypes=[C.c_void_p,C.c_ulong]; X.XKeysymToKeycode.restype=C.c_ubyte
X.XkbKeycodeToKeysym.argtypes=[C.c_void_p,C.c_ubyte,C.c_int,C.c_int]; X.XkbKeycodeToKeysym.restype=C.c_ulong
for f in (X.XSync,): f.argtypes=[C.c_void_p,C.c_int]
T.XTestFakeMotionEvent.argtypes=[C.c_void_p,C.c_int,C.c_int,C.c_int,C.c_ulong]
T.XTestFakeButtonEvent.argtypes=[C.c_void_p,C.c_uint,C.c_int,C.c_ulong]
T.XTestFakeKeyEvent.argtypes=[C.c_void_p,C.c_uint,C.c_int,C.c_ulong]
class CI(C.Structure): _fields_=[("x",C.c_short),("y",C.c_short),("w",C.c_ushort),("h",C.c_ushort),("xh",C.c_ushort),("yh",C.c_ushort),("serial",C.c_ulong),("px",C.POINTER(C.c_ulong)),("atom",C.c_ulong),("name",C.c_char_p)]
F.XFixesGetCursorImage.argtypes=[C.c_void_p]; F.XFixesGetCursorImage.restype=C.POINTER(CI)
X.XFree.argtypes=[C.c_void_p]
d=X.XOpenDisplay(D.encode()); assert d,"no display"
_f=open(W0+"/fb/Xvfb_screen0","rb"); _m=mmap.mmap(_f.fileno(),0,prot=mmap.PROT_READ)
_h=struct.unpack(">25I",_m[:100]); HS,WD,HT,BPL,NC=_h[0],_h[4],_h[5],_h[12],_h[19]; OFF=HS+NC*12
pos=[0,0]
def grab():
    a=np.frombuffer(_m,np.uint8,BPL*HT,OFF).reshape(HT,BPL//4,4)[:,:WD]
    return a.copy()   # BGRX
def move(x,y):
    pos[:]=[x,y]; T.XTestFakeMotionEvent(d,0,int(round(x)),int(round(y)),0); X.XSync(d,0)
def button(b,down): T.XTestFakeButtonEvent(d,b,int(down),0); X.XSync(d,0)
NAMES={" ":"space","[":"bracketleft","]":"bracketright",",":"comma",".":"period","-":"minus","#":"numbersign",'"':"quotedbl",":":"colon","\\":"backslash","/":"slash","(":"parenleft",")":"parenright","'":"apostrophe","_":"underscore","=":"equal","+":"plus","!":"exclam"}
def _k(s,down):
    kc=X.XKeysymToKeycode(d,X.XStringToKeysym(s.encode())); T.XTestFakeKeyEvent(d,kc,int(down),0); X.XSync(d,0); return kc
def press(name):
    """'a', 'A', 'Return', 'ctrl+o'"""
    parts=name.split("+") if len(name)>1 else [name]; mods=[{"ctrl":"Control_L","shift":"Shift_L","alt":"Alt_L"}[p] for p in parts[:-1]]
    s=NAMES.get(parts[-1],parts[-1]); ks=X.XStringToKeysym(s.encode()); kc=X.XKeysymToKeycode(d,ks)
    if not mods and X.XkbKeycodeToKeysym(d,kc,0,0)!=ks: mods=["Shift_L"]
    for m in mods: _k(m,1)
    _k(s,1); time.sleep(.03); _k(s,0)
    for m in mods: _k(m,0)
def cursor():
    p=F.XFixesGetCursorImage(d); c=p.contents; n=c.w*c.h
    a=np.array([c.px[i]&0xffffffff for i in range(n)],np.uint32).reshape(c.h,c.w); r=(int(c.serial),c.xh,c.yh,a); X.XFree(p); return r
def settle(quiet=.35,most=8):
    """wait until the picture has stood still for a moment"""
    t0=time.time(); last=grab(); t=time.time()
    while time.time()-t0<most:
        time.sleep(.05); g=grab()
        if not np.array_equal(g,last): last=g; t=time.time()
        elif time.time()-t>quiet: break
    return last
def save(path,g=None):
    from PIL import Image
    g=grab() if g is None else g; Image.fromarray(g[:,:,2::-1]).save(path)
