"""pvlib.py - works PV Elite: from pvlib import *. Positions are pixels of its own 640x480 screen."""
import sys; sys.path.insert(0,__import__('os').path.expanduser('~/tmp/pv-elite-learn'))
from pv import *
def act(f,*a,t=3):
    """does something, waits until the screen has changed and is still again"""
    b=grab().tobytes(); f(*a); e=time.time()+t
    while time.time()<e and grab().tobytes()==b: time.sleep(.05)
    still(.25,3)
def fast(n,c):
    for _ in range(c): raw(n,1); time.sleep(.03); raw(n,0); time.sleep(.025)
def at(x,y): move(x,y); click()
def rat(x,y): move(x,y); click(3)
def c(x,y): act(at,x,y)
def k(n): act(key,n,t=1)
def shot(n): still(.25,2); pic(n); open(D+'/shots/new.txt','a').write(n+'\n')
MENU=dict(File=22,Input=75,Analyze=140,Output=210,Utility=275,Help=333,Quit=385)
TEAL=(0,170,170)
def px(x,y): return grab().getpixel((x,y))
def until(x,y,col=TEAL,t=4,no=False):
    e=time.time()+t
    while time.time()<e:
        if (px(x,y)==col)!=no: return True
        time.sleep(.08)
    return False
def menu(m,i):
    for go in range(4):
        c(MENU[m],31)
        if until(MENU[m],25,t=1.5): break
        home()
    else: raise Problem('menu '+m)
    c(MENU[m]+15,50+18*i)          # i counts from 0
def fast(n,c):
    for _ in range(c): raw(n,1); time.sleep(.03); raw(n,0); time.sleep(.025)
def at(x,y): move(x,y); click()
def rat(x,y): move(x,y); click(3)
def c(x,y): act(at,x,y)
def k(n): act(key,n,t=1)
def shot(n): still(.25,2); pic(n); open(D+'/shots/new.txt','a').write(n+'\n')
MENU=dict(File=22,Input=75,Analyze=140,Output=210,Utility=275,Help=333,Quit=385)
def menu(m,i): c(MENU[m],31); c(MENU[m]+15,50+18*i)          # i counts from 0
def fill(x,y,v):
    box=(x-40,y-7,x+20,y+7); im=lambda: grab().crop(box).tobytes(); move(0,0) if 0 else None
    for go in range(3):
        b=im(); at(x,y); e=time.time()+.8
        while time.time()<e and im()==b: time.sleep(.05)
        if im()!=b: break
    if px(400,137)==(170,0,0) or px(400,158)==(170,0,0): raise Problem('an error window is open')
    time.sleep(.05); key('End')
    fast('BackSpace',12); typ(str(v))
def filename(n): 
    key('End')
    fast('BackSpace',30); typ(n)
def red(): return grab().getpixel((400,160))==(170,0,0)
try: NAME=open(D+'/name').read()
except OSError: NAME=''
def new(n,save=False):
    global NAME
    p=D+'/c/PVDEMO/'+n.upper()+'.PVI'
    if os.path.exists(p) and os.path.getmtime(p)>1.7e9: os.remove(p)         # New refuses a name that exists; only ever one of ours, never the maker's of 1995
    for go in range(3):
        menu('File',0)
        if until(150,96): break
        key('Escape')
    else: raise Problem('no New window')
    still(.3); filename(n); time.sleep(.2); k('Return')
    if until(300,140,t=2): time.sleep(.3); c(263 if save else 372,239)     # save the last one first?
    if not until(320,14,t=4): raise Problem('New did not finish')
    still(.4); NAME=n; open(D+'/name','w').write(n)
    if px(30,452)!=(170,170,170) : pass
BUILD=dict(cyl=30,elli=73,tori=115,hemi=157,cone=199,flat=241,flange=283,skirt=325,flip=363,setdf=405,delete=448,help=490,detail=532,define=575)
def b(*w):
    for i in w: c(BUILD[i],62)
def build(): c(486,52)
SETDF=dict(dia=138,length=159,thick=180,corr=201,wind=222,mat=243,le=264,ce=285,pi=306,ti=327,pe=348,te=369)
def defaults(**v):
    for n,x in v.items(): fill(380,SETDF[n],x)
    c(188,409)
DEF=dict(insert=30,delete=80,update=128,share=178,flip=227,mat=275,help=324,detail=381,zoom=436,build=486)
def d(*w):
    for i in w: c(DEF[i],52)
F=dict(fr=(178,92),to=(255,92),dia=(215,130),dist=(215,149),thick=(215,168),corr=(215,187),wind=(215,205),mat=(215,224),le=(178,243),ce=(255,243),pi=(215,262),ti=(215,281),pe=(215,300),te=(215,319),a1=(215,359),a2=(215,378),a3=(215,397),a4=(215,416),a5=(215,434))
def f(**v):
    for n,x in v.items(): fill(*F[n],x); k('Return')
def graph(): at(380,430); time.sleep(.2)
def el(n):
    graph(); k('Home')
    for _ in range(n-1): k('Prior')
DET=dict(ring=112,nozzle=133,lugs=154,weight=175,force=196,platform=217,saddle=238,tray=259,legs=280,packing=301,liquid=322,insulation=343,lining=364)
def save():
    p=D+'/c/PVDEMO/'+NAME.upper()+'.PVI'; t0=time.time()
    for go in range(3):
        menu('File',2); time.sleep(.6)
        for _ in range(20):
            if os.path.exists(p) and os.path.getmtime(p)>=t0-1: still(.3); print('saved',NAME,os.path.getsize(p)); return
            time.sleep(.1)
    raise Problem('not saved '+NAME)
def opened(n):
    global NAME
    NAME=n; open(D+'/name','w').write(n)
DF=dict(saddle=(177,'id dist width height angle plate wearw weart weara'),ring=(198,'id dist idia odia thick mat'),nozzle=(177,'id dist dia class grade angle blind sched weight'),lugs=(156,'id dist dia height width weight n'),
 weight=(219,'id dist weight'),force=(156,'id dist fx fy fz mx my mz'),platform=(197,'id dist start end area weight'),tray=(197,'id dist n spacing weight height density'),
 legs=(197,'id dist distod orient n section length'),packing=(197,'id dist height density'),liquid=(197,'id dist height density'),insulation=(197,'id dist height thick density'),lining=(197,'id dist height thick density'))
def detail(kind,name=None,close=True,first=True,ok=True,nxt=False,**v):
    """adds a detail to the current part. nxt=True: the dialog is already open, go on to the next one of the same kind"""
    if nxt: k('Alt_L+n')
    else:
        if first: d('detail')
        c(187,DET[kind])
    y,names=DF[kind]; names=names.split()
    if name: v=dict(id=name,**v)
    for n,x in v.items(): fill(345,y+21*names.index(n),x)
    if name and ok: shot(name.replace(' ','')[:8]+'-dlg')
    if ok: k('Alt_L+o')
    if ok and close: k('Alt_L+c')
def start(n,dia,length,*parts,thick=0.5,first=()):
    """a new vessel from the picture buttons, then on to the forms. first: things to press after the first part, such as 'flip' to lay it down"""
    key('Escape'); home(); menu('Input',3); new(n); build(); defaults(dia=dia,length=length,thick=thick); b(parts[0]); b(*first); b(*parts[1:]); b('define')
def many(kind,items,close=True,pics=True):
    """several details of one kind on the current part, in one go: the first form, then Next for each of the others"""
    d('detail'); c(187,DET[kind]); y,names=DF[kind]; names=names.split()
    for i,v in enumerate(items):
        if i: k('Alt_L+n')
        for n,x in v.items(): fill(345,y+21*names.index(n),x)
        if pics: shot('dlg-'+str(v['id']).replace(' ',''))
    k('Alt_L+o')
    if close: k('Alt_L+c')
