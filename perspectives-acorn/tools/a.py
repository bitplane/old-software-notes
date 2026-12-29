#!/usr/bin/env python3
"""a.py - works the mouse and keyboard of the Acorn on hidden display :189. Places are pixels of the RPCEmu window, which
stands at 0,0 of that display; the Acorn's screen starts 22 lines down. RPCEmu must have "Follow host mouse" on.
usage: a.py CMD [CMD...]; each CMD is one of
  m:X,Y           move                     c:X,Y  a:X,Y  n:X,Y   click Select (left), Adjust (right), Menu (middle)
  d:X,Y           double click             g:X1,Y1,X2,Y2         drag with Select;  G: the same with Adjust
  k:NAME[+NAME]   key, e.g. k:Return k:Control_L+n
  t:TEXT          types text               u:TEXT  empties the field first (Ctrl-U), then types
  w:SECONDS       waits                    s:NAME[,X,Y,W,H]      picture into shots/NAME.png
SPEED = how fast the hand is, 1 = a normal hand (default 4)"""
import ctypes,math,os,subprocess,sys,time
D=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); DISP=':189'
X=ctypes.CDLL('libX11.so.6'); T=ctypes.CDLL('libXtst.so.6'); P=ctypes.c_void_p
X.XOpenDisplay.restype=P; X.XFlush.argtypes=[P]; X.XStringToKeysym.restype=ctypes.c_ulong; X.XKeysymToKeycode.argtypes=[P,ctypes.c_ulong]; X.XKeysymToKeycode.restype=ctypes.c_ubyte
T.XTestFakeMotionEvent.argtypes=[P,ctypes.c_int,ctypes.c_int,ctypes.c_int,ctypes.c_ulong]; T.XTestFakeButtonEvent.argtypes=[P,ctypes.c_uint,ctypes.c_int,ctypes.c_ulong]; T.XTestFakeKeyEvent.argtypes=[P,ctypes.c_uint,ctypes.c_int,ctypes.c_ulong]
d=X.XOpenDisplay(DISP.encode())
if not d: sys.exit('no display '+DISP)
SHIFTED=dict(zip('~!@#$%^&*()_+{}|:"<>?',"`1234567890-=[]\\;',./"))
NAMES={' ':'space','`':'grave','-':'minus','=':'equal','[':'bracketleft',']':'bracketright','\\':'backslash',';':'semicolon',"'":'apostrophe',',':'comma','.':'period','/':'slash'}
SPEED=float(os.environ.get('SPEED','4'))
def code(n): return X.XKeysymToKeycode(d,X.XStringToKeysym(NAMES.get(n,n).encode()))
def raw(n,on): T.XTestFakeKeyEvent(d,code(n),on,0); X.XFlush(d)
def key(s):
    *m,k=s.split('+')
    for i in m: raw(i,1); time.sleep(.05)
    raw(k,1); time.sleep(.12); raw(k,0); time.sleep(.12)
    for i in reversed(m): raw(i,0); time.sleep(.04)
def typ(t):
    for c in t:
        if c in SHIFTED: key('Shift_L+'+NAMES.get(SHIFTED[c],SHIFTED[c]))
        elif c.isupper(): key('Shift_L+'+c.lower())
        else: key(c)
        time.sleep(.02 if SPEED>1 else .12)
def put(x,y): T.XTestFakeMotionEvent(d,-1,round(x),round(y),0); X.XFlush(d)
def pos():
    try: return tuple(map(float,open(D+'/pos.txt').read().split()))
    except Exception: return (400,300)
def move(x,y):
    x0,y0=pos(); L=math.hypot(x-x0,y-y0); t=(.12+.14*math.log2(1+L/14))/SPEED; n=max(2,int(t/.017)); t0=time.time()
    for i in range(1,n+1):
        u=i/n; e=u*u*(3-2*u); put(x0+(x-x0)*e,y0+(y-y0)*e); w=t0+t*i/n-time.time()
        if w>0: time.sleep(w)
    open(D+'/pos.txt','w').write(f'{x} {y}'); time.sleep(.08)
def btn(b,on): T.XTestFakeButtonEvent(d,b,on,0); X.XFlush(d)
def press(b=1,t=.08): btn(b,1); time.sleep(t); btn(b,0); time.sleep(.1)
def drag(v,b): move(*v[:2]); btn(b,1); time.sleep(.35); move(*v[2:]); time.sleep(.2); btn(b,0); time.sleep(.15)
def shot(a):
    n,*r=a.split(','); r=r or ['0','0','1024','788']
    subprocess.run(['import','-display',DISP,'-window','root','-crop',f'{r[2]}x{r[3]}+{r[0]}+{r[1]}','+repage',f'{D}/shots/{n}.png'])
def do(c):
    k,_,a=c.partition(':'); v=[float(q) for q in a.split(',')] if k in ('m','c','a','n','d','g','G','w','h') else []
    if k=='m': move(*v)
    elif k in 'can': move(*v); press({'c':1,'a':3,'n':2}[k])
    elif k=='d': move(*v); press(1,.05); press(1,.05)
    elif k in 'gG': drag(v,1 if k=='g' else 3)
    elif k=='h': move(*v[:2]); btn(int(v[3]),1); time.sleep(v[2]); btn(int(v[3]),0); time.sleep(.3)   # h:X,Y,SECONDS,BUTTON holds a button
    elif k=='kd': raw(a,1)
    elif k=='ku': raw(a,0)
    elif k=='k': key(a)
    elif k=='t': typ(a)
    elif k=='u': key('Control_L+u'); typ(a)
    elif k=='w': time.sleep(v[0])
    elif k=='s': shot(a)
    else: sys.exit('what is '+c)
    time.sleep(.05)
if __name__=='__main__':
    for c in sys.argv[1:]: do(c)
