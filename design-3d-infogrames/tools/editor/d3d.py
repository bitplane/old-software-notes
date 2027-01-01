# d3d.py : helpers for Design 3D in FS-UAE, display :512, run inside the box (python3 -B -I runner.py)
import os,subprocess,time
W=os.path.dirname(os.path.abspath(__file__)); os.environ["DISPLAY"]=":512"
def x(*a): subprocess.run(["xdotool",*map(str,a)],check=True,timeout=30)
def nap(s=.1): time.sleep(s)
def shot(n,crop=None):
    a=["import","-window","root"]+(["-crop",crop] if crop else [])+[f"{W}/shots/{n}.png"]
    subprocess.run(a,check=True)
def move(px,py,s=.15): x("mousemove",px,py); nap(s)
def click(px,py,b=1,after=.3):
    move(px,py); x("mousedown",b); nap(.12); x("mouseup",b); nap(after)
def bar():
    return subprocess.run(["import","-window","root","-crop","600x24+110+43","rgb:-"],capture_output=True,check=True).stdout
def menu(*path,after=1.2):
    for t in range(6):
        move(200,120,.2); before=bar()
        move(200,56,.3); x("mousedown",3); nap(.5); move(190,56,.4)
        b=bar()
        diff=sum(1 for i in range(0,len(b),3) if b[i:i+3]!=before[i:i+3])
        if diff>1500: break
        x("mouseup",3); nap(.3); click(*DRS,after=1.2)
    else: raise SystemExit("menu did not open")
    for p in path: move(*p,s=.35)
    x("mouseup",3); nap(after)
NEW=[(160,56),(160,85)]
def save(kind): return [(160,56),(160,112),(240,112),(300,112),(300,{'object':112,'part':139,'vso':165,'screen':191,'wire':217,'solid':243}[kind])]
def load(kind): return [(160,56),(160,138),(240,138),(300,138),(300,{'object':138,'part':165,'vso':190}[kind])]
KEYS=dict(zip(' `-=[]\\;\',./','space grave minus equal bracketleft bracketright backslash semicolon apostrophe comma period slash'.split()))
SHIFT=dict(zip('~!@#$%^&*()_+{}|:"<>?','`1234567890-=[]\\;\',./'))
def key(k,shift=False):
    if shift: x("keydown","Shift_L"); nap(.05)
    x("keydown",k); nap(.07); x("keyup",k)
    if shift: x("keyup","Shift_L")
    nap(.05)
def text(s):
    for c in s:
        if c in SHIFT: key(KEYS.get(SHIFT[c],SHIFT[c]),True)
        else: key(KEYS.get(c,c.lower()),c.isupper())
def field(y,s,clear=20):
    move(690,y); x("mousedown",1); nap(.3)
    for i in range(clear): key("BackSpace")
    text(s); nap(.3); x("mouseup",1); nap(.6)
DRAWER,FILE,CONFIRM,CANCEL=327,364,(364,410),(660,410)
def zoom(px):
    move(638,712); x("mousedown",1); nap(.3); move(px,712,.4); x("mouseup",1); nap(1.5)
ROT,SOLID,DRS=(916,455),(916,490),(105,262)
def new():
    menu(*NEW,after=1.2); click(126,210,after=1)
def load_obj(name,kind='object',shotreq=None):
    menu(*load(kind),after=2); field(FILE,name,14)
    if shotreq: shot(shotreq,"430x320+297+122")
    click(*CONFIRM,after=2)
def view3d():
    # one rotate click below the perspective pane's centre turns the front view to (nearly) the top view
    click(*ROT,after=.6); click(700,600,after=1.5)
EMPTYBOX="300x200+150+90"
def grab(crop):
    return subprocess.run(["import","-window","root","-crop",crop,"rgb:-"],capture_output=True,check=True).stdout
def lit(crop):
    b=grab(crop); return sum(1 for i in range(0,len(b),3) if b[i:i+3]!=b"\0\0\0")
def panes():
    return sum(lit(c) for c in ("360x290+138+80","360x290+518+80","360x290+138+394","360x290+518+394"))
def picture(path):
    move(890,56,.4)
    subprocess.run(["import","-window","root","-crop","854x682+85+43","+repage","-filter","point","-resize","640x512!","-colors","32",path],check=True)
def save_obj(drawer,name,kind='object'):
    menu(*save(kind),after=1.8)
    if kind=='vso': click(273,185,after=1.5)
    field(DRAWER,drawer,18); field(FILE,name,14); click(*CONFIRM,after=2.5)
def drag(a,b,after=.8):
    move(*a,s=.3); x("mousedown",1); nap(.35)
    for i in range(1,7): move(a[0]+(b[0]-a[0])*i//6, a[1]+(b[1]-a[1])*i//6, .12)
    nap(.3); x("mouseup",1); nap(after)
def crop(n): shot(n,"854x682+85+43")
def TX(X): return int(round(317+3.32*X))
def TY(Y): return int(round(581+3.32*Y))
GRID=(105,192); RECT,ELL,POLY,ARC,CLONE,TEXT,SPIN,CONN=[(916,y) for y in (86,120,154,190,224,258,292,326)]
PSEL,FSEL,OSEL,FILL,CURVE=(916,360),(916,394),(916,424),(916,524),(916,558)
def rect(a,b,front=(383,230)):
    click(*RECT,after=.8); drag(a,b); click(*b,after=1.2); click(*front,after=1.5)
def grid_on():
    if lit("300x250+150+95")<500: click(*GRID,after=.8)
