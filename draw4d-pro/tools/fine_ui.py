import os,sys,time,subprocess
os.environ['DISPLAY']=D=':494'
from PIL import Image, ImageGrab, ImageChops
W=os.path.dirname(os.path.abspath(__file__))
KEYS=dict(zip(' `-=[]\\;\',./','space grave minus equal bracketleft bracketright backslash semicolon apostrophe comma period slash'.split()))
SHIFT=dict(zip('~!@#$%^&*()_+{}|:"<>?','`1234567890-=[]\\;\',./'))
def x(*a): subprocess.run(['xdotool',*map(str,a)],check=True,timeout=30)
def nap(s): time.sleep(s)
def grab(): return ImageGrab.grab(xdisplay=D).convert('RGB')
def stable(limit=8,gap=.25):
    t=time.time(); l=grab(); n=0
    while time.time()-t<limit and n<2:
        nap(gap); c=grab(); n=n+1 if not ImageChops.difference(c,l).getbbox() else 0; l=c
    return l
def shot(n): stable(4).crop((50,24,973,744)).save(f'{W}/shots/{n}.png')
def mv(a,b): x('mousemove',a,b); nap(.1)
def click(a,b,n=1,wait=.35,hold=.14):
    mv(a,b); nap(.12); x('mousedown',n); nap(hold); x('mouseup',n); nap(wait)
def key(k,sh=False):
    if sh: x('keydown','Shift_L'); nap(.04)
    x("keydown",k); nap(.045); x("keyup",k)
    if sh: x('keyup','Shift_L')
    nap(.035)
def text(t):
    for c in str(t):
        s=c in SHIFT or c.isupper(); c=SHIFT.get(c,c).lower(); key(KEYS.get(c,c),s)
def field(a,b,t,n=8,ret=True):
    click(a,b)
    for _ in range(n): key('BackSpace')
    for _ in range(n): key('Delete')
    text(t)
    if ret: key('Return'); nap(.3)
def drag(a,b,c,d,n=1,steps=8,hold=.25):
    mv(a,b); x('mousedown',n); nap(hold)
    for i in range(1,steps+1): mv(a+(c-a)*i//steps,b+(d-b)*i//steps)
    nap(hold); x('mouseup',n); nap(.3)
def menu(tx,ix,iy): drag(tx,48,ix,iy,3)
# requester at top left (dark title bar with OK)
def isreq():
    c=grab().crop((190,70,230,84)).convert('L'); return sum(c.getdata())/(40*14)<95
def ok():
    n=0
    while isreq() and n<3: click(135,112); nap(1); n+=1
    return n
def project(y): menu(150,130,y)
def new():
    ok(); project(65); nap(1.2)
    if isreq(): click(135,112); nap(2)
    stable(6); key('space'); nap(1); stable(4)
def saveas(name):
    project(108); nap(1.5); stable(5)
    click(160,130); nap(.8); stable(4)
    field(330,268,name,20,ret=False); nap(.3); click(365,286); nap(1.5); stable(6)
    if isreq(): print('  requester after save'); shot('req'); click(135,112); nap(2)
def load(name):
    ok(); project(78); nap(1.2)
    if isreq(): click(135,112); nap(1.5)
    stable(5); click(160,130); nap(.8); stable(4)
    field(330,268,name,20,ret=False); nap(.3); click(150,286); nap(2); stable(10,.4)
    if isreq(): shot('loaderr'); print('  requester after load'); click(135,112); nap(1)
def res(name): return f'{W}/results/{name}'
def rect(lx=6000,ly=0,lz=4000,cx=8000,cy=0,cz=3000):
    ok(); menu(225,260,97); nap(1.5); stable(5)
    for y,v in zip((208,225,243,260,277,295),(lx,ly,lz,cx,cy,cz)): field(595,y,v)
    click(551,395); nap(1); stable(5)
def selall(): menu(225,260,108); nap(.8); stable(4)
def base(): new(); rect()
def run(expr):
    for s in sys.argv[1:]: exec(s)
def esc(): key('Escape'); nap(.8); stable(4)
def slot(i,name,path='Disk2:Textures'):
    menu(400,430,65); nap(1.5); stable(5); click(105,164+13*(i-1)); nap(.3); click(130,210); nap(2); stable(5)
    field(295,150,path,16); nap(.8); field(310,266,name,16,ret=False); nap(.3); click(143,287); nap(3); stable(10); click(368,210); nap(1.5); stable(5)
def settex(line=1,aa=False,free=False):
    menu(400,430,76); nap(1.5); stable(5)
    if aa: click(320,250); nap(.6)
    if free: click(150,310); nap(1)
    click(155,342+13*(line-1)); nap(.6); click(315,310); nap(1.5); stable(5)
BG=(0x66,0x88,0xaa)
def isreq():
    stable(3); im=grab(); return any(im.getpixel(p)!=BG for p in ((200,80),(300,95),(420,85)))
def ok():
    n=0
    while isreq() and n<3: click(135,112); nap(1.5); n+=1
    return n
def new():
    ok(); project(65); nap(1.5)
    if isreq(): click(135,112); nap(2)
    stable(6); key('space'); nap(1); stable(4)
def say(n): print(n,time.strftime("%T"),flush=True)
def textured(name="Checks.bru"):
    base(); slot(1,name); selall(); settex(); esc()
def attr(fn,i=1):
    menu(400,430,65); nap(1.5); stable(4); click(105,164+13*(i-1)); nap(.4); click(282,210); nap(1.5); stable(4)
    fn(); shot("attr"); click(458,213); nap(1.2); stable(4); click(368,210); nap(1.5); stable(4)

# ---- added for data2
def fill(a,b,t,ret=True):
    click(a,b,wait=.3)
    x('keydown','Super_R'); nap(.08); key('x'); x('keyup','Super_R'); nap(.08)
    text(t)
    if ret: key('Return'); nap(.25)

def buttons():
    s=grab(); px=s.load(); hits=[]
    white=lambda a,b: min(px[a,b])>200
    for y in range(60,700):
        a=60
        while a<880:
            if white(a,y):
                e=a
                while e<940 and white(e,y): e+=1
                if 40<=e-a<=130 and any(white(a+1,y+k) for k in range(14,30)) and white(a,y+8): hits.append((a,y,e-a))
                a=e
            a+=1
    return hits
def bpress(which):
    h=buttons()
    if not h: print('  no buttons'); return
    low=max(b for a,b,w in h); row=sorted(p for p in h if p[1]>low-6)
    a,b,w=row[0] if which=='cancel' else row[-1]
    click(a+w//2+6,b+12); nap(1); stable(5)
def cancel(): bpress('cancel')
def accept(): bpress('accept')
def icon(col,row,n=1):
    click(866 if col=='L' else 920, 161 if row==1 else int(205+(row-2)*29.3), n); nap(1); stable(5)
def tools(y): menu(225,260,y); nap(1.2); stable(5)

def manual(polys,then=None):
    click(866,161,3); nap(1.2); stable(4)
    for poly in polys:
        click(526,560); nap(1); cur=[0,0,0]
        for i,p in enumerate(poly):
            for k,y in enumerate((525,543,562)):
                if p[k]!=cur[k]: fill(226,y,p[k])
            cur=list(p)
            if i: nap(.3); click(526,528); nap(.7)
            elif any(p): nap(.5); click(731,528); nap(.8)
    if then: then()
    stable(4); shot('manual-panel')
    click(816,545); nap(.8); stable(4); click(330,300,3); nap(1); stable(4)
def rct(lx=6000,ly=0,lz=4000,cx=0,cy=0,cz=0,extra=None):
    menu(225,260,97); nap(1.2); stable(5)
    for y,v,d in zip((208,225,243,260,277,295),(lx,ly,lz,cx,cy,cz),(10000,0,10000,0,0,0)):
        fill(560,y,v)
    if extra: extra()
    click(551,395); nap(1); stable(5)
def make(n,fn,view=None):
    t=time.time(); new(); fn(); saveas(n+'.4d'); shot(n); print(n,int(time.time()-t),flush=True)

def view(a,b,c):
    icon('R',1,3)
    for y,v in ((299,a),(318,b),(336,c)): fill(555,y,v)
    click(565,361); nap(1); stable(5)
def refl(shotit=None,**kw):
    selall(); tools(76)
    ys={'red':251,'grn':266,'blu':282,'ref':297,'trn':313,'hrd':329}
    for k,v in kw.items(): fill(672,ys[k],v)
    if shotit: shot(shotit)
    click(672,406); nap(1); stable(5)
def movepoly(x_,y_,z_):
    click(866,161,3); nap(1.2); stable(4)
    for k,v in zip((525,543,562),(x_,y_,z_)): fill(226,k,v)
    click(731,560); nap(.5); stable(4); shot('manual-panel'); click(816,545); nap(.8); stable(4); click(330,300,3); nap(1); stable(4)

def xyz(p,btn):
    for k,v in zip((525,543,562),p): fill(226,k,v)
    bx={'movepnt':(731,528),'movepoly':(731,560),'newpnt':(526,528)}[btn]; click(*bx); nap(.6)
def remake(n):
    t=time.time(); saveas(n+'.4d'); shot(n); print(n,int(time.time()-t),flush=True)

BASE=[(-6000,0,-3000),(5000,0,4000)]
def rc(): click(330,300,3); nap(1.5); stable(5)
def rot(a,b,c):
    selall(); icon('L',6,3)
    for y,v in ((300,a),(318,b),(337,c)): fill(560,y,v)
    click(566,361); nap(1.5); stable(5); rc()
def extr(off=(0,5000,0),fin=(100,100,100),seg=1,lastoff=False):
    selall(); icon('L',10,3)
    for y,v in zip((205,223,240,258,274,291,310),(*off,*fin,seg)): fill(560,y,v)
    if lastoff: click(549,336); nap(.5)
    shot('extr-dlg'); click(559,402); nap(1.5); stable(5)
    icon('L',10); drag(300,300,300,270); nap(1); rc()
def boxsel(a,b,c,d):
    icon('R',5); drag(a,b,c,d); nap(.8); rc()
TWO=[[(-6000,0,-4000),(-2000,0,-4000),(-4000,0,-1000)],[(2000,0,1000),(6000,0,1000),(4000,0,4000)]]

def manual1(polys):
    for p in polys: manual([p])

def sweep(ang,seg):
    click(931,117); nap(.8); selall(); icon('L',11,3)
    fill(560,193,ang); fill(560,212,seg); shot('swp-dlg'); click(559,402); nap(1.5); stable(5)
    icon('L',11); drag(300,300,340,300); nap(1.5); rc()
def lathe(ang,seg):
    manual([[(3000,0,-3000),(3000,0,3000)]]); view(60,0,210); sweep(ang,seg)

def arc(ang,seg,c=(0,0,0),radii=None,look=False):
    click(893,117); nap(.8); tools(87)
    for y,v in ((272,ang),(289,seg),(306,c[0]),(325,c[1]),(342,c[2])): fill(564,y,v)
    if radii or look:
        click(566,360); nap(1.5); stable(4); shot('radii-dlg')
        if radii:
            for y,v in radii: fill(564,y,v)
        accept()
    shot('arc-dlg'); click(566,383); nap(1.5); stable(5)

def wtext(t,spacing=200,pos=0):
    key('t'); nap(2); stable(5); fill(406,162,spacing); fill(406,178,pos); fill(286,195,t,ret=False); shot('wt-dlg'); click(414,213); nap(3); stable(8)

def light(rgb=None,strength=None,rng=None):
    selall(); menu(400,430,97); nap(2); stable(5)
    if rgb:
        for y,v in zip((242,257,273),rgb): fill(684,y,v)
    if strength:
        for y,v in zip((297,313),strength): fill(444,y,v)
    if rng: fill(637,318,rng)
    shot('lt-dlg'); click(684,378); nap(1.5); stable(5)

def fillmode():
    menu(610,640,205); nap(2); stable(5); click(134,64); nap(.6); click(134,78); nap(.6); shot('fm-dlg'); click(314,293); nap(1.5); stable(5)

def rmenu(y):
    drag(100,48,157,y,3); nap(2.5); stable(5)
def toedit(): rmenu(331); nap(3); stable(8)

def in_editor(): return grab().getpixel((250,300))==BG

def load2(name):
    project(78); t=time.time(); nap(1)
    while not isreq() and time.time()-t<12: nap(.5)
    if not isreq(): print('  no load requester',flush=True); return False
    nap(.5); click(155,133); nap(.8); stable(4)
    click(330,268); x('keydown','Super_R'); nap(.08); key('x'); x('keyup','Super_R'); nap(.1); text(name); nap(.3)
    click(150,286); nap(2.5); stable(10,.4)
    if isreq(): shot('loadreq'); click(135,112); nap(2.5); stable(10,.4)
    return True
