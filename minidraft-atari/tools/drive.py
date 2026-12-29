#!/usr/bin/env python3
"""drive.py - drives Atari mouse and keyboard on the job's hidden display. Positions are pixels of the Atari's own screen.
(run inside the box) usage: drive.py CMD [CMD...]; each CMD is one of
  home             pushes the pointer into the top left corner, so that its place is known again
  m:X,Y  c:X,Y[,B]  d:X,Y  move, click (B 1 or 3), double click
  g:X1,Y1,X2,Y2    drag
  k:NAME[+NAME]    key, e.g. k:Return k:Control_L+n
  t:TEXT           types text
  w:SECONDS        waits
  s:NAME[,X,Y,W,H] picture into shots/NAME.png
  down up          left button down, up
  p:X,Y            move and click slowly (0.4 s): needed to place objects
  gm:Y tm:Y fm:Y   item at height Y of the Graphics, Tools, File menu;  em:X,Y the Edit menu
  f:A,B,..         fill the fields of a dialog: Escape (clears), type, Tab (the fields keep old values)
  ld:NAME[,SHOT]   File > Load NAME, Home key (1:1), picture
  sv:NAME          File > Save as.., type NAME, Return"""
import ctypes,math,os,random,subprocess,sys,time
D = os.environ.get('MD_WORK', os.path.expanduser('~/work/minidraft-atari'))
os.makedirs(D+'/shots', exist_ok=True)
DISP = ':' + os.environ.get('MD_DISPLAY', '126')
POSITION_FILE = D + '/position'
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
    for i in m: raw(i,1); time.sleep(.06)
    raw(k,1); time.sleep(.045); raw(k,0); time.sleep(.045)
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
    # one jump far to the lower right and small steps back: the Atari's pointer stops at 0,0 while the X pointer goes on to the corner
    put(1300,900); time.sleep(.1)
    for i in range(30): put(1300-1300*(i+1)/30-OX,900-900*(i+1)/30-OY); time.sleep(.02)
    time.sleep(.1); put(-OX,-OY); time.sleep(.1)
    save(0,0); 
def btn(b,on): T.XTestFakeButtonEvent(d,b,on,0); X.XFlush(d)
def press(b=1,t=.08): btn(b,1); time.sleep(t); btn(b,0); time.sleep(.08)
def shot(a):
    n,*r=a.split(','); c=['import','-display',DISP,'-window','root']
    r=r or ['0','0','640','400']; c+=['-crop',f'{r[2]}x{r[3]}+{r[0]}+{r[1]}','+repage']
    subprocess.run(c + [f'{D}/shots/{n}.png'], check=True)
def menu(x,ix,iy): move(x,9); time.sleep(.9); move(ix,iy); press(1,.25); time.sleep(.6)
def do(c):
    k,_,a=c.partition(':')
    if k=='p': move(*map(float,a.split(','))); time.sleep(.3); press(1,.4); time.sleep(.5); return
    if k=='gm': menu(199,200,float(a)); time.sleep(.6); return
    if k=='tm': menu(267,290,float(a)); time.sleep(.6); return
    if k=='fm': menu(87,87,float(a)); time.sleep(.6); return
    if k=='em': menu(135,*map(float,a.split(','))); time.sleep(.6); return
    if k=='f':
        for i,q in enumerate(a.split(',')):
            if i: key('Tab')
            key('Escape'); typ(q); time.sleep(.1)
        time.sleep(.3); return
    if k=='ld':
        n,_,shotname=a.partition(',')
        menu(87,87,43); time.sleep(1.5); key('Escape'); time.sleep(.3); typ(n); time.sleep(.3); key('Return'); time.sleep(2)
        key('Home'); time.sleep(1.5); move(560,370); time.sleep(.5); shot(shotname or n.split('.')[0]); return
    if k=='sv': menu(87,87,75); time.sleep(1.5); key('Escape'); time.sleep(.5); typ(a); time.sleep(.3); key('Return'); time.sleep(2); return
    k,_,a=c.partition(':'); v=[float(q) for q in a.split(',')] if k in('m','c','d','g','w') else []
    if k=='home': home()
    elif k=='m': move(*v[:2])
    elif k=='c': move(*v[:2]); press(int(v[2]) if len(v)>2 else 1)
    elif k=='d': move(*v[:2]); press(1,.05); press(1,.05)
    elif k=='g': move(*v[:2]); btn(1,1); time.sleep(.3); move(*v[2:]); time.sleep(.1); btn(1,0)
    elif k=='r': btn(3,1); time.sleep(.4); btn(3,0); time.sleep(.3)
    elif k=='down': btn(1,1)
    elif k=='up': btn(1,0)
    elif k=='k': key(a)
    elif k=='t': typ(a)
    elif k=='w': time.sleep(v[0])
    elif k=='s': shot(a)
    else: sys.exit('what is '+c)
    time.sleep(.03)
if __name__=='__main__':
    for c in sys.argv[1:]: do(c)
