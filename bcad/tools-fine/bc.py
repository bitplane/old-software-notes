"""bc.py WORDS - works bCAD in DOSBox-X on the hidden display :554. Positions are pixels of its 640x480 screen.
    x,y click   r:x,y right click   M:x,y middle click   m:x,y point   d:x,y press   u:x,y let go   R right click here   t:TEXT  l:TEXT and Return   k:KEY   w:SECONDS   s:NAME picture   h go to the corner first"""
import ctypes,os,sys,time
from PIL import Image
W=os.path.expanduser('~/work/bcad')
class XImage(ctypes.Structure): _fields_=[(n,ctypes.c_int) for n in('width','height','xoffset','format')]+[('data',ctypes.POINTER(ctypes.c_char))]+[(n,ctypes.c_int) for n in('byte_order','bitmap_unit','bitmap_bit_order','bitmap_pad','depth','bytes_per_line','bits_per_pixel')]
X=ctypes.CDLL('libX11.so.6'); T=ctypes.CDLL('libXtst.so.6'); P=ctypes.c_void_p
X.XOpenDisplay.restype=P; X.XDefaultRootWindow.restype=ctypes.c_ulong; X.XDefaultRootWindow.argtypes=[P]
X.XGetImage.restype=ctypes.POINTER(XImage); X.XGetImage.argtypes=[P,ctypes.c_ulong,ctypes.c_int,ctypes.c_int,ctypes.c_uint,ctypes.c_uint,ctypes.c_ulong,ctypes.c_int]
X.XDestroyImage.argtypes=[ctypes.POINTER(XImage)]; X.XFlush.argtypes=[P]; X.XStringToKeysym.restype=ctypes.c_ulong; X.XKeysymToKeycode.argtypes=[P,ctypes.c_ulong]; X.XKeysymToKeycode.restype=ctypes.c_ubyte
T.XTestFakeRelativeMotionEvent.argtypes=[P,ctypes.c_int,ctypes.c_int,ctypes.c_ulong]; T.XTestFakeButtonEvent.argtypes=[P,ctypes.c_uint,ctypes.c_int,ctypes.c_ulong]; T.XTestFakeKeyEvent.argtypes=[P,ctypes.c_uint,ctypes.c_int,ctypes.c_ulong]
d=X.XOpenDisplay(b':554')
if not d: raise SystemExit('display :554 is not there; start the PC first')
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
F=W+'/pos.txt'
pos=[float(v) for v in open(F).read().split()] if os.path.exists(F) else [0.,0.]
STEP=float(os.environ.get('STEP',10)); GAIN=float(os.environ.get('GAIN',1))
def rel(dx,dy):
    while abs(dx)>=1 or abs(dy)>=1:
        a=max(-STEP,min(STEP,int(dx))); b=max(-STEP,min(STEP,int(dy))); T.XTestFakeRelativeMotionEvent(d,int(a),int(b),0); X.XFlush(d); dx-=a; dy-=b; time.sleep(.006)
def home():
    for _ in range(60): T.XTestFakeRelativeMotionEvent(d,-30,-30,0); X.XFlush(d); time.sleep(.006)
    time.sleep(.1); pos[:]=[0,0]
import numpy as np
import json; A=json.load(open(W+'/tools/arrow.json')); ON=[tuple(v) for v in A['on']]; OFF=[(2,0),(3,1),(0,1),(0,2),(1,3)]
def where(near=None):
    "where the arrow points, or None"
    a=np.asarray(grab().convert('L')); H,V=a.shape; b=np.full((H+30,V+30),0,int); b[10:10+H,10:10+V]=a; m=np.ones((H,V),bool)
    for i,(x,y) in enumerate(ON):
        q=b[10+y:10+y+H,10+x:10+x+V]>240
        if i>6: q=q|(np.arange(V)[None,:]+x>=V)|(np.arange(H)[:,None]+y>=H)
        m&=q
    k=sum((b[10+y:10+y+H,10+x:10+x+V]<=240).astype(int) for x,y in OFF); m&=k>=3
    ys,xs=np.nonzero(m)
    if not len(xs): return None
    k=0 if near is None else int(np.argmin(abs(xs-near[0])+abs(ys-near[1]))); return int(xs[k]),int(ys[k])
def cross():
    "where the full-screen cross stands, or None"
    a=np.asarray(grab().convert('L'))[27:453,40:614]>90
    c=a.sum(0); r=a.sum(1); x=int(c.argmax()); y=int(r.argmax())
    if c[x]<150 or r[y]<200: return None
    return x+40,y+27
def go(x,y):
    for _ in range(12):
        p=cross()
        if p is None: rel(3,2); time.sleep(.1); continue
        dx,dy=x-p[0],y-p[1]
        if not dx and not dy: break
        rel(dx,dy); time.sleep(.1)
    pos[:]=[x,y]
def to(x,y):
    p=where(pos)
    if p: pos[:]=p
    rel(round(x-pos[0]),round(y-pos[1])); pos[:]=[x,y]; time.sleep(.09)
    for _ in range(6):
        p=where((x,y))
        if p is None or p==(x,y): break
        rel(x-p[0],y-p[1]); time.sleep(.09)

def button(b,on): T.XTestFakeButtonEvent(d,b,on,0); X.XFlush(d); time.sleep(.07)
def press(b=1): button(b,1); button(b,0); time.sleep(.15)
def shot(n): grab().save(f'{W}/shots/{n}.png')
def do(*ws):
    for w in ws:
        c,s,v=w.partition(':')
        if w=='h': home()
        elif w=='R': press(3)
        elif w=='L': press(1)
        elif c=='T':      # T:MENU,NUMBER - menus p(encil) h(ammer) v(iew) d(isk) m(easure) o(utput); items count from 1
            m,n=v.split(','); y,cols=dict(p=(40,3),h=(75,3),v=(105,3),d=(139,2),m=(168,3),o=(200,4))[m]; n=int(n)-1
            to(14,y); press(); time.sleep(.5); to(14+17+35*(n%cols),y+18+35*(n//cols)); press(); time.sleep(.5)
        elif w=='E':      # out of whatever is going on, until the arrow is there
            for _ in range(5):
                key('Escape'); time.sleep(.3)
                if where(pos): break
        elif c in('S','D','X','G'):   # S:NAME drawing, D:NAME DXF, X:NAME PCX in color, G:NAME macro: save under a new name
            do('E','T:d,%d'%dict(S=1,D=5,X=8,G=3)[c],'w:.4','k:End','w:.2','k:Return','w:.3','l:'+v,'w:.6')
            if c=='X': do('k:c','w:2.5')
            do('E','E')
        elif c in('C','Y'):  # C:1-14 color, Y:1-5 line type, inside a tool
            key('F2' if c=='C' else 'F3'); time.sleep(.5); q=where() or pos; n=int(v)-1
            if c=='C': to(q[0]+30*(n%7-3),q[1]-13+30*(n//7))
            else: to(q[0]+32*(n-2),q[1])
            press(); time.sleep(.4)
        elif c=='I': do('E','E','T:d,6','w:.6','k:End','k:Return','w:.4','l:'+v,'w:1.2','E','E')   # I:NAME.DXF load a DXF
        elif w=='N': do('31,92','w:.6','L','w:.9','463,133','w:.7')   # new drawing from a bare desktop, full screen
        elif c=='O': do('E','E','T:d,2','w:.4','k:y','w:.8','66,57','w:.6','k:End','k:Return','w:.4','l:'+v,'w:.9','L','w:.9','463,133','w:.7')   # O:FILE open it after a restart, full screen
        elif w=='Q': do('E','E','T:d,2','w:.4','k:y','w:.8','N')   # throw away, new empty one
        elif c in('g','c'):  # g:X,Y cross to that place in mm (first view: 1 pixel = 1 mm), c:X,Y the same and click
            x,y=map(float,v.split(',')); go(round(x)+39,455-round(y))
            if c=='c': press()
        elif c in('P','p'):      # P:ACROSS,DOWN,NUMBER - choose from the row of icons that F10 shows; the arrow stands in its middle
            a,b,n=map(int,v.split(',')); c=='P' and key('F10'); time.sleep(.5); q=where() or pos; n-=1; g=36 if b>1 else 35
            to(round(q[0]+g*(n%a-(a-1)/2)),round(q[1]+g*(n//a-(b-1)/2))); press(); time.sleep(.4)
        elif c=='w': time.sleep(float(v))
        elif c=='t': type_(v)
        elif c=='l': type_(v); key('Return'); time.sleep(.25)
        elif c=='k': key(v); time.sleep(.1)
        elif c=='a':      # a:NNN - Alt and the number on the keypad
            raw('Alt_L',1); time.sleep(.1)
            for ch in v: raw('KP_'+ch,1); time.sleep(.06); raw('KP_'+ch,0); time.sleep(.06)
            raw('Alt_L',0); time.sleep(.2)
        elif c=='s': time.sleep(.2); shot(v)
        else:
            a,b=map(float,(v if s else w).split(',')); to(a,b)
            if c=='d': button(1,1)
            elif c=='u': button(1,0)
            elif c=='r': press(3)
            elif c=='M': press(2)
            elif c!='m': press()
            time.sleep(.12)
    open(F,'w').write('%g %g'%tuple(pos))
if __name__=='__main__': do(*sys.argv[1:])
