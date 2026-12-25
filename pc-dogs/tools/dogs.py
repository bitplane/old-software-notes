"""dogs.py - works PC-DOGS in DOSBox-X on the hidden display :611.
    python3 dogs.py WORDS     t:TEXT  l:TEXT (and Return)  k:KEY  w:SECONDS  x,y (point with the mouse and press space)  m:x,y (point)  b:x,y (point, mouse button)  s:NAME (picture)
Positions are pixels of the program's 640x480 screen. The mouse only sends movements, so the cross on the screen is looked up after every move."""
import ctypes,os,sys,time
import numpy as np
from PIL import Image
W=os.path.expanduser('~/tmp/pc-dogs-learn'); SLOW=float(os.environ.get('SLOW',0))      # SLOW=1 is about the speed of a hand
class XImage(ctypes.Structure): _fields_=[(n,ctypes.c_int) for n in('width','height','xoffset','format')]+[('data',ctypes.POINTER(ctypes.c_char))]+[(n,ctypes.c_int) for n in('byte_order','bitmap_unit','bitmap_bit_order','bitmap_pad','depth','bytes_per_line','bits_per_pixel')]
X=ctypes.CDLL('libX11.so.6'); T=ctypes.CDLL('libXtst.so.6'); P=ctypes.c_void_p
X.XOpenDisplay.restype=P; X.XDefaultRootWindow.restype=ctypes.c_ulong; X.XDefaultRootWindow.argtypes=[P]
X.XGetImage.restype=ctypes.POINTER(XImage); X.XGetImage.argtypes=[P,ctypes.c_ulong,ctypes.c_int,ctypes.c_int,ctypes.c_uint,ctypes.c_uint,ctypes.c_ulong,ctypes.c_int]
X.XDestroyImage.argtypes=[ctypes.POINTER(XImage)]; X.XFlush.argtypes=[P]; X.XStringToKeysym.restype=ctypes.c_ulong; X.XKeysymToKeycode.argtypes=[P,ctypes.c_ulong]; X.XKeysymToKeycode.restype=ctypes.c_ubyte
T.XTestFakeRelativeMotionEvent.argtypes=[P,ctypes.c_int,ctypes.c_int,ctypes.c_ulong]; T.XTestFakeButtonEvent.argtypes=[P,ctypes.c_uint,ctypes.c_int,ctypes.c_ulong]; T.XTestFakeKeyEvent.argtypes=[P,ctypes.c_uint,ctypes.c_int,ctypes.c_ulong]
d=X.XOpenDisplay(b':611')
if not d: raise SystemExit('display :611 is not there; start the PC first')
def grab(w=640,h=480):
    i=X.XGetImage(d,X.XDefaultRootWindow(d),0,0,2*w,2*h,0xffffffff,2); c=i.contents
    im=Image.frombuffer('RGB',(c.width,c.height),ctypes.string_at(c.data,c.bytes_per_line*c.height),'raw','BGRX',c.bytes_per_line,1); X.XDestroyImage(i)
    return im.resize((w,h),0)
SH=dict(zip('~!@#$%^&*()_+{}|:"<>?',"`1234567890-=[]\\;',./"))
NM={' ':'space','`':'grave','-':'minus','=':'equal','[':'bracketleft',']':'bracketright','\\':'backslash',';':'semicolon',"'":'apostrophe',',':'comma','.':'period','/':'slash','\n':'Return'}
def raw(n,on): T.XTestFakeKeyEvent(d,X.XKeysymToKeycode(d,X.XStringToKeysym(NM.get(n,n).encode())),on,0); X.XFlush(d)
def key(k,hold=.04):
    ps=k.split('+') if len(k)>1 else [k]
    for p in ps: raw(p,1); time.sleep(.015)
    time.sleep(hold)
    for p in reversed(ps): raw(p,0)
    time.sleep(.03)
def type_(s):
    for c in s:
        if c in SH or c.isupper(): key('Shift_L+'+NM.get(SH.get(c,c.lower()),SH.get(c,c.lower())))
        else: key(c)
        time.sleep(SLOW*.12)
def cross(im=None,near=None,strict=False):
    """middle of the cross cursor: 158 or so lit pixels in a row and a column"""
    a=np.asarray(im or grab()).astype(int).sum(2)>150
    def run(m):       # length of the run of lit pixels along axis 1 that goes through each place
        n=np.zeros(m.shape,int); r=np.zeros(m.shape[0],int); f=n.copy()
        for x in range(m.shape[1]): r=(r+1)*m[:,x]; f[:,x]=r
        r[:]=0
        for x in range(m.shape[1]-1,-1,-1): r=(r+1)*m[:,x]; n[:,x]=r
        return n,f
    r,l=run(a); dn,up=run(a.T); dn=dn.T; up=up.T
    if strict:      # each arm is 79 or so long, or runs into the edge of the screen
        H,V=a.shape; ys,xs=np.mgrid[0:H,0:V]
        def ok(n,edge): return ((n>=77)&(n<=82))|(edge&(n<=82))
        m=a&ok(l,l>xs)&ok(r,r>=V-xs)&ok(up,up>ys)&ok(dn,dn>=H-ys)&(r+l>75)&(up+dn>75)&(np.minimum(r,l)>1)&(np.minimum(up,dn)>1)
        return bool(m.any())
    best=None
    for L in(r,):
        c=(np.minimum(r,80)+np.minimum(l,80)+np.minimum(dn,80)+np.minimum(up,80))
        # the middle has 79 on each side, unless it is near an edge
        ys,xs=np.nonzero(c>=c.max()-1)
        if c.max()<200: return None
        k=np.argmin(abs(xs-near[0])+abs(ys-near[1])) if near else len(xs)//2
        best=int(xs[k]),int(ys[k])
    return best
pos=[None]
def rel(dx,dy):
    while abs(dx)>=1 or abs(dy)>=1:
        a=max(-8,min(8,int(dx))); b=max(-8,min(8,int(dy))); T.XTestFakeRelativeMotionEvent(d,a,b,0); X.XFlush(d); dx-=a; dy-=b; time.sleep(.012)
def to(x,y,tol=0,tries=14):
    p=None
    for i in range(tries):
        q=cross(near=p)
        if q is None: time.sleep(.2); continue
        if abs(q[0]-x)<=tol and abs(q[1]-y)<=tol: return True
        ex,ey=x-q[0],y-q[1]; g=1.1 if max(abs(ex),abs(ey))>20 else 1.0
        rel(ex*g if abs(ex)>1 else ex*1.0,ey*g if abs(ey)>1 else ey*1.0); time.sleep(.16); p=(x,y)
    print('cross at',q,'wanted',(x,y)); return False
def press(b=1): T.XTestFakeButtonEvent(d,b,1,0); X.XFlush(d); time.sleep(.1); T.XTestFakeButtonEvent(d,b,0,0); X.XFlush(d); time.sleep(.3)
def shot(n): grab().save(f'{W}/shots/{n}.png')
def do(*ws):
    for w in ws:
        c,s,v=w.partition(':'); time.sleep(SLOW*(.9 if c!='k' else .3))
        if c=='w': time.sleep(float(v))
        elif c=='t': type_(v)
        elif c=='l': type_(v); key('Return'); time.sleep(.35)
        elif c=='k': key(v); time.sleep(.1)
        elif c=='s': shot(v)
        else:
            a,b=map(float,(v if s else w).split(',')); to(a,b,1)
            if c=='b': press()
            elif c!='m': key('space')
            time.sleep(.35)
if __name__=='__main__': do(*sys.argv[1:])
