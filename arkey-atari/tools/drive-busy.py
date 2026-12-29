#!/usr/bin/env python3
"""drive.py - drives Atari mouse and keyboard on the job's hidden display. Positions are pixels of the Atari's own screen.
Hidden display $ARKDISP (165), work files $RUN (~/work/arkey-atari/run2).
usage: drive.py CMD [CMD...]; each CMD is one of
  M:Menu/Item      picks a menu entry, e.g. M:Draw/Rectangle (names in MENUS below; 'Shift/Pan' works too)
  home             pushes the pointer into the top left corner, so that its place is known again
  m:X,Y  c:X,Y[,B]  d:X,Y  move, click (B 1 or 3), double click
  g:X1,Y1,X2,Y2    drag
  k:NAME[+NAME]    key, e.g. k:Return k:Control_L+n
  t:TEXT           types text
  w:SECONDS        waits
  s:NAME[,X,Y,W,H] picture into shots/NAME.png
  down up          left button down, up"""
import ctypes,math,os,random,subprocess,sys,time
D = os.environ.get('RUN') or os.path.expanduser('~/work/arkey-atari/run2')
number = os.environ.get('ARKDISP', '165')
DISP = ':' + number
POSITION_FILE = D + '/position-' + number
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

def hpid():
    for p in os.listdir('/proc'):
        if p.isdigit():
            try: a=open(f'/proc/{p}/cmdline','rb').read().split(b'\0')
            except Exception: continue
            if a[0].endswith(b'hatari') and any(b'oc-try-arkey-atari/c2' in q for q in a): return p
HP=hpid(); K=float(os.environ.get('K','0.12'))
def cpu():
    f=open(f'/proc/{HP}/stat').read().rsplit(')',1)[1].split(); return (int(f[11])+int(f[12]))/os.sysconf('SC_CLK_TCK')
def wait(sec):
    t0=time.time(); c0=cpu()
    while time.time()-t0<sec or (cpu()-c0<sec*K and time.time()-t0<sec*8): time.sleep(.1)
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
def press(b=1,t=.3): wait(1.5); btn(b,1); wait(t*2); btn(b,0); wait(.5)
def shot(a):
    n,*r=a.split(','); c=['import','-display',DISP,'-window','root']
    r=r or ['0','0','640','400']; c+=['-crop',f'{r[2]}x{r[3]}+{r[0]}+{r[1]}','+repage']
    subprocess.run(c + [f'{D}/shots/{n}.png'], check=True)
MENUS={ # title x, items from the top; '-' is a ruled line; item i sits at y=27+16*i
'File':(88,'Save Draw,-,New Draw,Load Draw,Add Draw,-,Proj. Lib,Main Lib,-,Plotter,Screendump,-,Save View,Save Hidd,Save Degas,-,Load Tab,-,Quit'),
'Draw':(135,'Component,Insert Cmp,-,Polygon,Rectangle,Circle,-,3D Line,Cont. Line,Arc,-,Dim Line,Text'),
'Comp':(184,'Component,Insert Cmp,-,Start Comp,Chnge Comp,Save Comp'),
'Edit':(231,'Point,Element,Group,-,Translate,Rotate,Mirror,Copy,Repeat,Chnge Prop,-,Delete,-,Component,Insert,Undo Ins.,Split Comp'),
'View':(279,'Redraw,Total View,Reduce,Window,Shift/Pan,New Centre,Scale,<<'),
'Prsp':(327,'Eye point,View point,Mid point,View angle,-,Semi Hidd,Reserve,-,Plan,Perspect,Parallel,-,Save View,Save Hidd'),
'Par1':(375,'Layers on,Layers off,Act.Layer,Survey Layers,-,Grid x,Grid y,Accur x,Accur y,SnapAcc,-,Textind,RefTHght,Height l,Height u,-,New Origin,Prot On,Prot Off'),
'Par2':(423,'Grid,Hatching,-,Elevation,Display XY,-,Texts,Dim Lines,Ref. Pnts,-,MainLib,-,Immed.Redr,Total Comp,-,Add Layers,Add Param.'),
'Util':(471,'Elem Info,Angle,-,Summ. Lib,Change CNr,Change CNa,Del Comp,-,Init Lib,-,Part List,-,Summ. Prod,-,Del Draw,Del Plot'),
'Opt':(519,'Numeric,Horizontal,Vertical,Intersect,Tangent Pt,Perpendic.,Parallel,Relatif Pt,Mid-point,-,Interrupt,-,Grid Lock,Clockwise,Relative,Polar'),
}
def menu(a):
    m,i=a.split('/',1) if not a.startswith('View/') else a.split('/',1)
    x,items=MENUS[m]; y=27+16*items.split(',').index(i)
    move(x,9); time.sleep(.3); move(x+8,y); time.sleep(.15); press(1); time.sleep(.5)
def do(c):
    k,_,a=c.partition(':')
    if k=='M': menu(a); return
    v=[float(q) for q in a.split(',')] if k in('m','c','d','g','w') else []
    if k=='home': home()
    elif k=='m': move(*v[:2])
    elif k=='c': move(*v[:2]); press(int(v[2]) if len(v)>2 else 1)
    elif k=='d': move(*v[:2]); press(1,.05); press(1,.05)
    elif k=='g': move(*v[:2]); btn(1,1); time.sleep(.3); move(*v[2:]); time.sleep(.1); btn(1,0)
    elif k=='down': btn(1,1)
    elif k=='up': btn(1,0)
    elif k=='k': key(a)
    elif k=='t': typ(a)
    elif k=='w': wait(v[0])
    elif k=='s': shot(a)
    else: sys.exit('what is '+c)
    time.sleep(.03)
if __name__=='__main__':
    for c in sys.argv[1:]: do(c)
