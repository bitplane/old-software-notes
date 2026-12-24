"""pv.py - works a DOS program in DOSBox-X on hidden display :411: keys, mouse, pictures, and reading the 8x16 letters on the screen.
python3 pv.py TOKEN... : k:Down*3 key | t:text type | w:TEXT wait until TEXT shows | s:secs | p:NAME picture | r read the screen | st wait until the screen is still"""
import base64,ctypes,os,sys,time,zlib
import numpy as np
from PIL import Image
D=os.path.expanduser('~/tmp/pv-elite-learn')
class XImage(ctypes.Structure): _fields_=[(n,ctypes.c_int) for n in('width','height','xoffset','format')]+[('data',ctypes.POINTER(ctypes.c_char))]+[(n,ctypes.c_int) for n in('byte_order','bitmap_unit','bitmap_bit_order','bitmap_pad','depth','bytes_per_line','bits_per_pixel')]
X=ctypes.CDLL('libX11.so.6'); T=ctypes.CDLL('libXtst.so.6'); P=ctypes.c_void_p
X.XOpenDisplay.restype=P; X.XDefaultRootWindow.restype=ctypes.c_ulong; X.XDefaultRootWindow.argtypes=[P]
X.XGetImage.restype=ctypes.POINTER(XImage); X.XGetImage.argtypes=[P,ctypes.c_ulong,ctypes.c_int,ctypes.c_int,ctypes.c_uint,ctypes.c_uint,ctypes.c_ulong,ctypes.c_int]
X.XDestroyImage.argtypes=[ctypes.POINTER(XImage)]; X.XFlush.argtypes=[P]; X.XStringToKeysym.restype=ctypes.c_ulong; X.XKeysymToKeycode.argtypes=[P,ctypes.c_ulong]; X.XKeysymToKeycode.restype=ctypes.c_ubyte
T.XTestFakeMotionEvent.argtypes=[P,ctypes.c_int,ctypes.c_int,ctypes.c_int,ctypes.c_ulong]; T.XTestFakeButtonEvent.argtypes=[P,ctypes.c_uint,ctypes.c_int,ctypes.c_ulong]; T.XTestFakeKeyEvent.argtypes=[P,ctypes.c_uint,ctypes.c_int,ctypes.c_ulong]
_d=None
def dpy():
    global _d
    if _d is None:
        _d=X.XOpenDisplay(b':411')
        if not _d: raise SystemExit('display :411 is not there')
    return _d
def grab(w=720,h=480):
    d=dpy(); i=X.XGetImage(d,X.XDefaultRootWindow(d),0,0,2*w,2*h,0xffffffff,2); c=i.contents
    im=Image.frombuffer('RGB',(c.width,c.height),ctypes.string_at(c.data,c.bytes_per_line*c.height),'raw','BGRX',c.bytes_per_line,1); X.XDestroyImage(i)
    return im.resize((w,h),0)
SHIFTED=dict(zip('~!@#$%^&*()_+{}|:"<>?',"`1234567890-=[]\\;',./"))
NAMES={' ':'space','`':'grave','-':'minus','=':'equal','[':'bracketleft',']':'bracketright','\\':'backslash',';':'semicolon',"'":'apostrophe',',':'comma','.':'period','/':'slash','\n':'Return','\b':'BackSpace'}
def code(n): return X.XKeysymToKeycode(dpy(),X.XStringToKeysym(NAMES.get(n,n).encode()))
def raw(n,on): T.XTestFakeKeyEvent(dpy(),code(n),on,0); X.XFlush(dpy())
def key(k):
    *m,k=k.split('+') if k!='+' else ['+']
    for i in m: raw(i,1); time.sleep(.04)
    raw(k,1); time.sleep(.06); raw(k,0); time.sleep(.05)
    for i in m: raw(i,0); time.sleep(.04)
T.XTestFakeRelativeMotionEvent.argtypes=[P,ctypes.c_int,ctypes.c_int,ctypes.c_ulong]
def rel(a,b):
    while a or b:
        p=max(-12,min(12,a)); q=max(-12,min(12,b)); T.XTestFakeRelativeMotionEvent(dpy(),p,q,0); X.XFlush(dpy()); a-=p; b-=q; time.sleep(.009)
def home(): rel(-1400,-1000); open(D+'/pos','w').write('0 0'); time.sleep(.1)
def move(x,y):
    a,b=map(int,open(D+'/pos').read().split()); rel(int(x)-a,int(y)-b); open(D+'/pos','w').write(f'{int(x)} {int(y)}'); time.sleep(.15)
def click(b=1,hold=.1):
    T.XTestFakeButtonEvent(dpy(),b,1,0); X.XFlush(dpy()); time.sleep(hold); T.XTestFakeButtonEvent(dpy(),b,0,0); X.XFlush(dpy()); time.sleep(.15)
def typ(t):
    for c in t:
        if c in SHIFTED: key('Shift_L+'+NAMES.get(SHIFTED[c],SHIFTED[c]))
        elif c.isupper(): key('Shift_L+'+c.lower())
        else: key(NAMES.get(c,c))
        time.sleep(.02)
q=zlib.decompress(base64.b85decode(open(D+'/font9.b85').read())); F={}
for i in range(223,-1,-1): F[q[i*16:i*16+16]]=bytes([32+i]).decode('cp437')
def rows(im=None):
    """the screen as lines of text. Works for 8 and 9 pixel wide letters, any colours; graphics give nonsense, unknown shapes give ~"""
    a=np.asarray(im or grab()).astype(np.uint32); p=a[...,0]<<16|a[...,1]<<8|a[...,2]; best=None
    for cw in (9,8):
        out=[]; hit=0
        for y in range(0,p.shape[0]-15,16):
            l=''
            for x in range(0,80*cw,cw):
                c=p[y:y+16,x:x+8]; u=np.unique(c)
                if len(u)==1: l+=' '; continue
                if len(u)>2: l+='~'; continue
                g=None
                for f in u:
                    b=np.packbits(c==f,axis=1)[:,0].tobytes(); g=F.get(b)
                    if g: break
                hit+=bool(g); l+=g or '~'
            out.append(l.rstrip())
        if best is None or hit>best[0]: best=(hit,out)
    return best[1]
def text(): return '\n'.join(rows())
class Problem(Exception): pass
def wait(s,t=20,gone=False):
    e=time.time()+t
    while time.time()<e:
        if (s in text())!=gone: return
        time.sleep(.15)
    raise Problem(f'waited for {s!r}')
def still(n=.35,t=2.5):
    e=time.time()+t; a=grab().tobytes(); s=time.time()
    while time.time()<e:
        time.sleep(.12); b=grab().tobytes()
        if b!=a: a=b; s=time.time()
        elif time.time()-s>n: return
def pic(n): grab().save(f'{D}/shots/{n}.png')
def awake(on):
    p=open(D+'/pids').read().split()
    if len(p)>1: os.kill(int(p[1]),18 if on else 19); time.sleep(.1)
def show(): print('\n'.join(l for l in rows() if l.strip()))
def do(toks):
    for w in toks:
        c,_,v=w.partition(':')
        if c=='k':
            for one in v.split(','):
                k,_,n=one.partition('*')
                for _ in range(int(n or 1)): key(k); time.sleep(.04)
        elif c=='t': typ(v)
        elif c in 'mcdR' and ',' in v:
            a,b=v.split(','); move(float(a),float(b))
            if c!='m': click(3 if c=='R' else 1)
            if c=='d': click()
        elif c=='T': typ(v+'\n')
        elif c=='w': wait(v)
        elif c=='g': wait(v,gone=True)
        elif c=='s': time.sleep(float(v))
        elif c=='p': still(); pic(v)
        elif c=='home': home()
        elif c=='st': still(float(v or .5))
        elif c=='r': still(); show()
        else: raise SystemExit('?'+w)
if __name__=='__main__':
    awake(1)
    try: do(sys.argv[1:])
    except Problem as e: print('PROBLEM',e); show(); pic('problem')
    finally: awake(0)
