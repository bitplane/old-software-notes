#!/usr/bin/env python3
"""a.py - mouse and keyboard of the Acorn (RPCEmu at 0,0 of the hidden display, the RISC OS screen starts 22 lines down).
m:X,Y move  c:X,Y select  a:X,Y adjust  n:X,Y menu  d:X,Y double  g/G:X1,Y1,X2,Y2 drag (select/adjust)  k:KEY[+KEY]
t:TEXT  u:TEXT (Ctrl-U first)  w:SECS  s:NAME[,X,Y,W,H] picture into shots/  hd:/hu: hold/release a key"""
import ctypes,math,os,subprocess,sys,time
D=os.path.expanduser(os.environ.get('WORK','~/tmp/oc-learn-vector-riscos')); DISP=':'+os.environ.get('DN','188')
X=ctypes.CDLL('libX11.so.6'); T=ctypes.CDLL('libXtst.so.6'); P=ctypes.c_void_p
X.XOpenDisplay.restype=P; X.XFlush.argtypes=[P]; X.XStringToKeysym.restype=ctypes.c_ulong; X.XKeysymToKeycode.argtypes=[P,ctypes.c_ulong]; X.XKeysymToKeycode.restype=ctypes.c_ubyte
T.XTestFakeMotionEvent.argtypes=[P,ctypes.c_int,ctypes.c_int,ctypes.c_int,ctypes.c_ulong]; T.XTestFakeButtonEvent.argtypes=[P,ctypes.c_uint,ctypes.c_int,ctypes.c_ulong]; T.XTestFakeKeyEvent.argtypes=[P,ctypes.c_uint,ctypes.c_int,ctypes.c_ulong]
d=X.XOpenDisplay(DISP.encode())
if not d: sys.exit('no display '+DISP)
SHIFTED=dict(zip('~!@#$%^&*()_+{}|:"<>?',"`1234567890-=[]\\;',./"))
NAMES={' ':'space','`':'grave','-':'minus','=':'equal','[':'bracketleft',']':'bracketright','\\':'backslash',';':'semicolon',"'":'apostrophe',',':'comma','.':'period','/':'slash'}
def code(n): return X.XKeysymToKeycode(d,X.XStringToKeysym(NAMES.get(n,n).encode()))
def raw(n,on): T.XTestFakeKeyEvent(d,code(n),on,0); X.XFlush(d)
def key(s):
    *m,k=s.split('+')
    for i in m: raw(i,1); time.sleep(.08)
    raw(k,1); time.sleep(.07); raw(k,0); time.sleep(.07)
    for i in reversed(m): raw(i,0); time.sleep(.05)
def typ(t):
    for c in t:
        if c in SHIFTED: key('Shift_L+'+NAMES.get(SHIFTED[c],SHIFTED[c]))
        elif c.isupper(): key('Shift_L+'+c.lower())
        else: key(c)
        time.sleep(.02)
def put(x,y): T.XTestFakeMotionEvent(d,-1,round(x),round(y),0); X.XFlush(d)
def pos():
    try: return tuple(map(float,open(D+'/pos.txt').read().split()))
    except Exception: return (400,300)
def move(x,y):
    x0,y0=pos(); L=math.hypot(x-x0,y-y0); t=(.12+.14*math.log2(1+L/14))/3; n=max(2,int(t/.017)); t0=time.time()
    for i in range(1,n+1):
        u=i/n; e=u*u*(3-2*u); put(x0+(x-x0)*e,y0+(y-y0)*e); w=t0+t*i/n-time.time()
        if w>0: time.sleep(w)
    open(D+'/pos.txt','w').write(f'{x} {y}'); time.sleep(.12)
def btn(b,on): T.XTestFakeButtonEvent(d,b,on,0); X.XFlush(d)
def press(b=1,t=.09): btn(b,1); time.sleep(t); btn(b,0); time.sleep(.15)
def drag(v,b): move(*v[:2]); btn(b,1); time.sleep(.35); move(*v[2:]); time.sleep(.3); btn(b,0); time.sleep(.2)
def shot(a):
    n,*r=a.split(','); r=r or ['0','0','1024','790']
    subprocess.run(['import','-display',DISP,'-window','root','-crop',f'{r[2]}x{r[3]}+{r[0]}+{r[1]}','+repage',f'{D}/shots/{n}.png'])
def do(c):
    k,_,a=c.partition(':'); v=[float(q) for q in a.split(',')] if k in ('m','c','a','n','d','g','G','w') else []
    if k=='m': move(*v)
    elif k in 'can': move(*v); press({'c':1,'a':3,'n':2}[k])
    elif k=='d': move(*v); press(1,.05); press(1,.05)
    elif k in 'gG': drag(v,1 if k=='g' else 3)
    elif k=='k': key(a)
    elif k=='hd': raw(a,1); time.sleep(.1)
    elif k=='hu': raw(a,0); time.sleep(.1)
    elif k=='t': typ(a)
    elif k=='u': key('Control_L+u'); typ(a)
    elif k=='w': time.sleep(v[0])
    elif k=='s': shot(a)
    else: sys.exit('what is '+c)
    time.sleep(.05)
for c in sys.argv[1:]: do(c)
