#!/usr/bin/env python3
"""drive.py - drives Atari mouse and keyboard on the job's hidden display. Positions are pixels of the Atari's own screen.
usage: drive.py CMD [CMD...]; each CMD is one of
  home             pushes the pointer into the top left corner, so that its place is known again
  m:X,Y  c:X,Y[,B]  d:X,Y  move, click (B 1 or 3), double click
  g:X1,Y1,X2,Y2    drag
  k:NAME[+NAME]    key, e.g. k:Return k:Control_L+n
  t:TEXT           types text
  w:SECONDS        waits
  s:NAME[,X,Y,W,H] picture into shots/NAME.png
  down up          left button down, up
  cmd:WORDS        types a command for the command line, with the final space (cmd:INSERT LINE)
  p:X,Y[,Z]        when a position is asked for: Return (opens the coordinate box), types X,Y[,Z], Return"""
import ctypes,math,os,random,subprocess,sys,time
D = os.environ.get('DYNA_WORK', os.path.expanduser('~/work/dynacadd-atari'))+'/run'
number = os.environ.get('DYNA_DISPLAY', '143')
if number != '143':
    sys.exit('only display 143')
DISP = ':' + number
POSITION_FILE = D + '/position-' + number
X=ctypes.CDLL('libX11.so.6'); T=ctypes.CDLL('libXtst.so.6'); P=ctypes.c_void_p
X.XOpenDisplay.restype=P; X.XFlush.argtypes=[P]; X.XStringToKeysym.restype=ctypes.c_ulong; X.XKeysymToKeycode.argtypes=[P,ctypes.c_ulong]; X.XKeysymToKeycode.restype=ctypes.c_ubyte
T.XTestFakeMotionEvent.argtypes=[P,ctypes.c_int,ctypes.c_int,ctypes.c_int,ctypes.c_ulong]; T.XTestFakeButtonEvent.argtypes=[P,ctypes.c_uint,ctypes.c_int,ctypes.c_ulong]; T.XTestFakeKeyEvent.argtypes=[P,ctypes.c_uint,ctypes.c_int,ctypes.c_ulong]
d=X.XOpenDisplay(DISP.encode())
if not d: sys.exit('no display '+DISP)
HOLD=float(os.environ.get("HOLD","0.15"))   # seconds a key is held and released; 0.045 lost keys on a busy computer
SHIFTED=dict(zip('~!@#$%^&*()_+{}|:"<>?',"`1234567890-=[]\\;',./"))
NAMES={' ':'space','`':'grave','-':'minus','=':'equal','[':'bracketleft',']':'bracketright','\\':'backslash',';':'semicolon',"'":'apostrophe',',':'comma','.':'period','/':'slash'}
def code(n): return X.XKeysymToKeycode(d,X.XStringToKeysym(NAMES.get(n,n).encode()))
def raw(n,on): T.XTestFakeKeyEvent(d,code(n),on,0); X.XFlush(d)
def key(s):
    *m,k=s.split('+')
    for i in m: raw(i,1); time.sleep(.06)
    raw(k,1); time.sleep(HOLD); raw(k,0); time.sleep(HOLD)
    for i in reversed(m): raw(i,0); time.sleep(.04)
def typ(t):
    for c in t:
        if c in SHIFTED: key('Shift_L+'+NAMES.get(SHIFTED[c],SHIFTED[c]))
        elif c.isupper(): key('Shift_L+'+c.lower())
        else: key(c)
        time.sleep(.01)
OX,OY=0,0   # the X pointer is at the Atari's pointer plus this, kept by never touching the window's edge after home
def put(x,y): T.XTestFakeMotionEvent(d,-1,round(x)+OX,round(y)+OY,0); X.XFlush(d)
def pos():
    try: return tuple(map(float,open(POSITION_FILE).read().split()))
    except Exception: return (0,0)
def save(x,y): open(POSITION_FILE,'w').write(f'{x} {y}')
SPEED=float(os.environ.get('SPEED','3'))
def move(x,y,t=None):
    x0,y0=pos(); L=math.hypot(x-x0,y-y0)
    t=t or (.12+.14*math.log2(1+L/14))/SPEED; n=max(2,int(t/.017)); t0=time.time()
    for i in range(1,n+1):
        u=i/n; e=u*u*(3-2*u); put(x0+(x-x0)*e,y0+(y-y0)*e); w=t0+t*i/n-time.time()
        if w>0: time.sleep(w)
    save(x,y); time.sleep(.06)
def home():
    # sweep to both corners of the Atari screen in small steps: its pointer stops at each edge, so it ends up where the X pointer is
    x,y=pos()
    for tx,ty in ((0,399),(0,0),(0,399),(639,399),(320,200)):   # up and down only at x=0: elsewhere the menu titles open on hover
        for i in range(30):
            put(x+(tx-x)*(i+1)/30, y+(ty-y)*(i+1)/30); time.sleep(.02)
        x,y=tx,ty; time.sleep(.15)
    save(x,y)
def btn(b,on): T.XTestFakeButtonEvent(d,b,on,0); X.XFlush(d)
def press(b=1,t=.08): btn(b,1); time.sleep(t); btn(b,0); time.sleep(.08)
def shot(a):
    n,*r=a.split(','); c=['import','-display',DISP,'-window','root']
    r=r or ['0','0','640','400']; c+=['-crop',f'{r[2]}x{r[3]}+{r[0]}+{r[1]}','+repage']
    subprocess.run(c + [f'{D}/shots/{n}.png'], check=True)
def do(c):
    k,_,a=c.partition(':'); v=[float(q) for q in a.split(',')] if k in('m','c','d','g','w') else []
    if k=='home': home()
    elif k=='m': move(*v[:2])
    elif k=='c': move(*v[:2]); press(int(v[2]) if len(v)>2 else 1)
    elif k=='d': move(*v[:2]); press(1,.05); press(1,.05)
    elif k=='g': move(*v[:2]); btn(1,1); time.sleep(.3); move(*v[2:]); time.sleep(.1); btn(1,0)
    elif k=='down': btn(1,1)
    elif k=='up': btn(1,0)
    elif k=='k': key(a)
    elif k=='t': typ(a)
    elif k=='cmd': typ(a.strip()+' '); time.sleep(3)
    elif k=='p': key('Return'); time.sleep(3.5); typ(a); time.sleep(1.5); key('Return'); time.sleep(2.5)
    elif k=='w': time.sleep(v[0])
    elif k=='s': shot(a)
    else: sys.exit('what is '+c)
    time.sleep(.03)
if __name__=='__main__':
    for c in sys.argv[1:]: do(c)
