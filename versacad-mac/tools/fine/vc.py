from lib import *
import mac
def move(px,py,dur=None):
    if dur: return mac.move(px,py,dur)
    put(px,py); mac.pos[:]=[px,py]; time.sleep(.12)
def click(px,py,after=.3,dur=None): move(px,py,dur); x("mousedown",1); time.sleep(.12); x("mouseup",1); time.sleep(after)
def dbl(px,py,after=.4):
    move(px,py)
    for i in range(2): x("mousedown",1); time.sleep(.06); x("mouseup",1); time.sleep(.06)
    time.sleep(after)
import lib
lib.click=click
REFBOX=dict(eing=(212,49,262,61),attr=(108,47,146,61),basis=(255,48,355,64),save=(95,196,190,212),repl=(140,128,250,146),menu=(44,4,88,18),plot=(230,110,378,126),xfer=(95,197,158,210),open=(358,200,392,214),library=(135,284,190,297),ask=(155,47,300,62),text=(152,48,190,64),textopt=(340,55,390,70))
_ref={}
def see(n):
    b=REFBOX[n]
    if n not in _ref: _ref[n]=Image.open(f"{W}/ref/{n}.png").convert("L").crop(b).point(lambda v:255*(v>110))
    c=grab().convert("L").crop(b).point(lambda v:255*(v>110)); a=_ref[n]
    p,q=a.tobytes(),c.tobytes()
    return sum(u!=v for u,v in zip(p,q))<0.06*len(p)
class Lost(Exception): pass
def wait(n,yes=True,tmo=9,must=True):
    t0=time.time()
    while time.time()-t0<tmo:
        if see(n)==yes: return True
        time.sleep(.1)
    shot("lost")
    if must: raise Lost(n)
    return False
def gmode(): return sum(grab().getpixel((30,32)))<200
def nogroup():
    if gmode(): click(38,39,.6)
SAVED=f"{W}/saved.txt"
def t(s,per=.05): typ(s,per)
def openprog(n="versacadii"): t(n); cmd("o",1)
def pt(a,b,after=.45):
    typ(str(a),.04); key("Tab",.15); typ(str(b),.04); key("Return",after)
def opt(k,after=1.5): x("keydown","Super_L"); time.sleep(.2); x("key",k); time.sleep(.15); x("keyup","Super_L"); time.sleep(after)
def view(l=0,r=300,b=0):
    global _view
    _view=(l,r,b)
    basis(); wait("basis"); time.sleep(.2); t(l); key("Tab"); t(r); key("Tab"); t(b); time.sleep(.2); key("Return",2)
def t(s,per=.05): typ(str(s),per)
def closepal(): pass
import sys, traceback
FIELDS=dict(level=(165,54),pen=(165,70),colour=(165,86),density=(285,54),width=(285,70),type=(285,86),ztop=(415,54),zbot=(415,70),name=(415,86))
BOX=dict(arrow=(466,55),marker=(466,71),template=(466,87))
DEF=dict(level=1,pen=1,colour=255,density=1,width=1,type=1,ztop=0,zbot=0,name="neu")
TABS=["level","pen","colour","density","width","type","ztop","zbot","name"]
def attrs(**k):
    cmd("p",.2); wait("attr"); time.sleep(.3)
    f=[i for i,n in enumerate(TABS) if n in k]
    for i in range(max(f)+1 if f else 0):
        if i in f: t(k[TABS[i]])
        key("Tab",.15)
    for n in k:
        if n in BOX: click(*BOX[n],after=.3)
    shot("attr"); click(108,33,.2); wait("attr",False)
def unattr(**k): attrs(**{f:DEF.get(f,1) for f in k})
def ein(): cmd("i",.2); wait("eing"); time.sleep(.3)
def unein():
    for i in range(4):
        if not see("eing"): return
        click(198,33,.6)
    raise Lost("eingabe stays")
def arrow(): click(*ARROW,after=.5)
def pts(*l):
    ein()
    for a,b in l: pt(a,b)
    arrow(); unein()
def draw(k,*l): key(k,.6); pts(*l)
def line(*l): draw("l",*l)
A,B=(40,100),(140,160)
def base(): line(A,B)
def save(name):
    old=open(SAVED).read().split() if os.path.exists(SAVED) else []
    cmd("s",.2); wait("save"); time.sleep(.3); t(name); key("Return",1)
    if name in old: wait("repl"); time.sleep(.2); click(*REPL,after=1)
    else: open(SAVED,"a").write(name+"\n")
    wait("save",False); time.sleep(.8)
REPL=(288,210)
def new(v=(0,300,0)):
    arrow(); nogroup(); cmd("n",1.6)
    if see("ask"): click(192,153,1.8)
    if v!=_view: view(*v)
_view=(0,300,0)
def tool(k,*opts,typed=()):
    """option dialog of a tool: click these places, type these values, Return"""
    opt(k,1.2)
    for p in opts: click(*p,after=.35)
    for v in typed: t(v); key("Tab",.2)
    shot("opt_"+k.replace("+","")); key("Return",.9)
DOCS={}
def doc(f): DOCS[f.__name__.replace("_","-")]=f; return f
def run(names=None):
    for n in names or [a for a in sys.argv[1:] if a!="S"] or list(DOCS):
        try:
            t0=time.time(); new(); DOCS[n](); arrow(); shot("w_"+n); save(n); shot("v_"+n); print(n,round(time.time()-t0),flush=True)
        except Exception as e: print(n,'FAILED',repr(e),flush=True); shot('fail'); key('Return',1); arrow(); unein()
def withattr(**k):
    attrs(**k)
    try: base()
    finally: unattr(**k)
def launch(w=14): openprog(); time.sleep(w)
def submenu(tx,ix,iy,sx,sy,n=None,after=1.2):
    move(tx,13); down(); move(ix,31,.2); move(ix,iy,.25); time.sleep(.6)
    if n: shot(n)
    move(sx,iy,.25); move(sx,sy,.25); time.sleep(.4)
    if n: shot(n+"b")
    up(); time.sleep(after)
def scr(X,Y): return (129+(X-40)*1.9, 249-(Y-100)*1.9)
def popup(px,py,steps):
    """press a pop-up, go down (or up) so many items"""
    move(px,py); down(); time.sleep(.8); move(px,py+16*steps,.6); time.sleep(.6); shot("pop"); up(); time.sleep(.7)
def putext(s,p,w=5,h=5,font=1,opts=(),keys=None,more=()):
    opt("z",.3); wait("textopt"); time.sleep(.3); t(w); key("Tab",.2); t(h); key("Tab",.2); t(font)
    for q in opts: click(*q,after=.3)
    shot("opt_z"); key("Return",.4); wait("text"); time.sleep(.3)
    if keys: keys()
    else: t(s)
    for m in more: key("Return") if m is None else t(m)
    shot("txt"); key("Return",.8); ein(); pt(*p); time.sleep(.4); wait("text"); time.sleep(.3); key("Return",.8); arrow(); unein()
LIN,ANG,RAD,DAT=(374,398),(398,398),(422,398),(446,398)
def dimopen():
    """dimension palette in its place (once after each start of the program)"""
    key("d",1.5); mac.drag((60,447),(420,380)); time.sleep(.6)
def dimtext(icon,button,ok,size=5):
    dbl(*icon,1.6); click(*button,after=1.4); shot("dimtext"); t(size); key("Tab",.2); t(size); time.sleep(.2); shot("dimtext2"); key("Return",1); click(*ok,after=1)
def dimset(icon,*clicks,pops=()):
    dbl(*icon,1.6)
    for c in clicks: click(*c,after=.3)
    for p in pops: popup(*p)
    shot("dimset"); key("Return",1)
def dimdraw(icon,*l): click(*icon,after=.6); pts(*l)
