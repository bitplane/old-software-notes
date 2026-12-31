#!/usr/bin/env python3
"""drive.py - drives the Atari mouse and keyboard on the job's hidden display (from cadja-atari's drive.py).
Positions are pixels of the Atari's own 640x400 screen. usage: drive.py CMD [CMD...]; each CMD is one of
  home             pushes the pointer into the top left corner, so that its place is known again
  m:X,Y  c:X,Y[,B]  d:X,Y  move, click (B 1 or 3), double click      g:X1,Y1,X2,Y2  drag
  M:X              opens the drop-down menu whose title is at x=X    i:X,Y  clicks an entry of the open menu
  k:NAME[+NAME]    key, e.g. k:Return        t:TEXT  types text      w:SECONDS  waits
  s:NAME           picture into run/shots/NAME.png                   down up  left button"""
import ctypes,math,os,random,subprocess,sys,time
D = os.environ.get('ARC_WORK', os.path.expanduser('~/work/architecte-atari'))+'/run'
number = os.environ.get('ARC_DISPLAY', '398')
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
    save(x,y); time.sleep(float(os.environ.get('SETTLE','.06')))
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
# e:Menu,Entry  picks a menu entry by the names on screen (rows are 16 px apart from y=26; a separator counts as a row)
MENUS={'Acc':(35,"L'Architecte"),'Plan':(85,'Sauver|Ouvrir|Nouv|Bibl|Metrer|-|Quitter'),'Elem':(135,'Surf|Ligne|Cotations|Texte|Cercle|-|Composants|-|Fin'),
 'Comp':(185,'Debuter|Dessiner|Finir'),'Acte':(231,'Points|Elements|Ensemble|-|Deplacer|Rotation|Miroir|Copier|Repeter|Supprimer|Haut|Brise'),
 'Vue':(275,'Redessine|Totale|Diminuer|Aggrandir|Echelle'),'Prsp':(327,'Obs|Vise|Centre|Angle|-|Plan|Perspect|Axono|-|Origine|-|Sauver'),
 'Parm':(375,'Voir|Cacher|Niv|Grille|Precision|Taille|HautTxt|HautElem|-|GrilleON|Hachures|PointAuto|Comp5|Texte|Cotes|PtRef|Librairie|PlanDirec|VoirComp'),
 'Impr':(423,'Imprimante|Plotter'),'Mode':(471,'Clav|-|Arret')}
def entry(v):
    m,e=v.split(',',1); x,names=MENUS[m]
    y=26+16*names.split('|').index(e)
    move(x,40); move(x,9); time.sleep(.5); move(x+5,y); time.sleep(.25); press(1,.15); time.sleep(.4)
for a in sys.argv[1:]:
    c,_,v=a.partition(':')
    if c=='home': home()
    elif c in ('m','c','d','i'):
        n=[float(x) for x in v.split(',')]
        if c=='i':   # go down inside the menu first, so that no other title is crossed
            move(pos()[0],n[1]); 
        move(n[0],n[1])
        if c in ('c','i'): time.sleep(.25); press(int(n[2]) if len(n)>2 else 1,.15)
        if c=='d': time.sleep(.2); press(); press()
    elif c=='e': entry(v)
    elif c=='M': move(float(v),40); move(float(v),9); time.sleep(.5)
    elif c=='g':
        x1,y1,x2,y2=map(float,v.split(',')); move(x1,y1); time.sleep(.2); btn(1,1); time.sleep(.3); move(x2,y2); time.sleep(.3); btn(1,0)
    elif c=='k': key(v); time.sleep(.2)
    elif c=='t': typ(v); time.sleep(.3)
    elif c=='w': time.sleep(float(v))
    elif c=='s': shot(v)
    elif c=='down': btn(1,1)
    elif c=='up': btn(1,0)
    else: sys.exit('unknown '+a)
