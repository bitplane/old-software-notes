import subprocess, hand
from hand import *
def size():
    """the size of the program's picture (the window is twice as big)"""
    u=open(D+'/pids').read().split()[1]; w=subprocess.run(['xdotool','search','--onlyvisible','--pid',u],capture_output=True,text=True).stdout.split()[0]
    g=dict(l.split('=') for l in subprocess.run(['xdotool','getwindowgeometry','--shell',w],capture_output=True,text=True).stdout.split()); return int(g['WIDTH'])//2,int(g['HEIGHT'])//2
_grab=hand.grab
def grab(w=None,h=None):
    if w is None: w,h=size()
    return _grab(w,h)
class Pc3d(Hand): pass
def words(im=None,box=(0,0,640,480)): return hand.words(im or grab(),box)
def text(im=None,box=(0,0,640,480)):
    L={}
    for t,x,y in words(im,box): L.setdefault(y,[]).append(t)
    return ['  '.join(L[y]) for y in sorted(L)]
def keys(s,k,wait=.35):
    """menus with the keyboard: one letter each, for example 'fi' is File, Import"""
    for c in k: s.key(c); time.sleep(wait)
def esc(s,n=3):
    for i in range(n): s.key('Escape'); time.sleep(.25)
Pc3d.keys=keys; Pc3d.esc=esc
def xy(s,*at,wait=.3):
    """types positions, for example '3,4,0' or 'r2,0,0'"""
    for a in at: s.type(a); time.sleep(.1); s.key('Return'); time.sleep(wait)
Pc3d.xy=xy
def cmd(s,k,*at,esc=1):
    """a menu command by its letters, then positions, then Escape"""
    s.keys(k); s.xy(*at)
    for i in range(esc): s.key('Escape'); time.sleep(.3)
Pc3d.cmd=cmd
def save(s,name):
    s.keys('fs'); time.sleep(.4); s.key('f'); time.sleep(.2); s.type(name+'\n'); time.sleep(.3); s.key('o'); time.sleep(1)
Pc3d.save=save
def new(s):
    """File, New with metres, and No to saving the old drawing if it asks"""
    s.esc(3); s.keys('fn',.5); s.key('Return'); time.sleep(.5)
Pc3d.new=new
def render(s,mode='a',wait=1.2,limit=60):
    """Render, Shade Drawing. mode e = EGA/VGA 16, v = VGA 256, s = SVGA 16, a = VESA 256. Leaves the picture up; any key goes on. Returns the seconds taken"""
    s.esc(2); s.keys('rs'); s.key(mode); time.sleep(.2); s.key('o'); t=time.time(); time.sleep(wait); a=None
    while time.time()-t<limit:
        b=grab().tobytes()
        if a==b: break
        a=b; time.sleep(.6)
    return round(time.time()-t-.6,1)
def layer(s,n):
    s.esc(2); s.click(22,27); time.sleep(.4); s.key('i'); time.sleep(.2); s.type(f'{n}\n'); time.sleep(.3); s.key('o'); time.sleep(.4)
Pc3d.render=render; Pc3d.layer=layer
def win(s,a,b):
    """chooses everything with a vertex between two typed corners, then Escape"""
    s.xy(a,b); time.sleep(.2); s.key('Escape'); time.sleep(.4)
def fresh(s):
    """File, New without saving, front view"""
    s.esc(3); s.keys('fn',.6); s.key('Return'); time.sleep(.6); s.key('n'); time.sleep(.6); s.esc(2)
Pc3d.win=win; Pc3d.fresh=fresh
VIEW=(8,460)      # front view at scale 1, ASPECT 1: X,Y is at screen x=8+X, y=460-Y
def pt(s,x,y,b=1): s.click(VIEW[0]+x,VIEW[1]-y,b)
Pc3d.pt=pt
def lit(x,im=None):
    """is the button of the top strip at x on? Its letters are yellow then"""
    a=np.asarray((im or grab()).crop((x-8,22,x+9,33))).astype(int); return bool(((a[...,0]>200)&(a[...,1]>200)&(a[...,2]<120)).sum()>8)
def choosing():
    """'pick' or 'window', from the prompt at the top right. The Pk and Wn buttons can be wrong after File, New"""
    a=np.asarray(grab()).astype(int).sum(2)[2:17,384:386]; return 'pick' if (a<100).sum()>10 else 'window'
def mode(s,how):
    """how objects are chosen. By the key F4, as a click on the button counts as the first corner"""
    for i in range(3):
        if choosing()==how: return
        s.key('F4'); time.sleep(.35)
    raise Problem('F4 did not change the way of choosing')
_win=win
def win(s,a,b): mode(s,'window'); _win(s,a,b)
def pick(s,*places):
    """chooses objects by clicking on their lines in the front view, then Escape"""
    mode(s,'pick')
    for p in places: s.click(VIEW[0]+p[0],VIEW[1]-p[1]-35); time.sleep(.3)      # while choosing, the program's cursor is 35 pixels below the pointer
    s.key('Escape'); time.sleep(.4)
Pc3d.win=win; Pc3d.pick=pick; Pc3d.mode=mode
def named(s,k,name):
    """a File command that ends in the file window: its letters, then the name"""
    s.keys(k,.45); time.sleep(.3); s.key('f'); time.sleep(.2); s.type(name+'\n'); time.sleep(.3); s.key('o'); time.sleep(1.2)
Pc3d.named=named
def layer(s,n,visible=None,protect=None,name=None):
    """makes layer n the current one: LAYER, type the number to scroll the list, click the top row, OK. The number alone isn't enough"""
    s.esc(2); s.click(24,30); time.sleep(.5); s.key('i'); time.sleep(.2); s.type(f'{n}\n'); time.sleep(.3); s.click(130,160); time.sleep(.3)
    if name: s.key('n'); time.sleep(.2); s.type(name+'\n'); time.sleep(.2)
    if visible: s.key('v'); time.sleep(.2)
    if protect: s.key('p'); time.sleep(.2)
    s.key('o'); time.sleep(.5); s.esc(1)
Pc3d.layer=layer
def opts(s,k,/,**v):
    """opens a command with a settings window, gives values (letter=value, True for a switch) and presses OK"""
    s.keys(k); time.sleep(.3)
    for a,b in v.items():
        s.key(a); time.sleep(.2)
        if b is not True: s.type(f'{b}\n'); time.sleep(.2)
    s.key('o'); time.sleep(.45)
def iso(s): s.key('Shift_L+F4'); time.sleep(.4); s.keys('ia'); time.sleep(.4); s.esc(1)
def front(s): s.key('Shift_L+F1'); time.sleep(.4); s.keys('iu'); s.esc(1)
def facets(s,k): s.esc(1); s.keys('rf'); s.key(k); time.sleep(.2); s.key('o'); time.sleep(.3); s.esc(1)
def edges(s,k): s.esc(1); s.keys('re'); s.key(k); time.sleep(.2); s.key('o'); time.sleep(.3); s.esc(1)
for f in (opts,iso,front,facets,edges): setattr(Pc3d,f.__name__,f)
_n=[0]
def xy(s,*at,wait=.3):
    """types positions, for example '3,4,0' or 'r2,0,0'. The program ignores the keyboard after a position outside the view until the mouse moves, so it nudges the mouse"""
    for a in at:
        s.type(a); time.sleep(.1); s.key('Return'); time.sleep(wait); _n[0]^=1; s.move(300+6*_n[0],200); time.sleep(.1)
Pc3d.xy=xy
FIELD=dict(Y=252,R=270,T=288,V=306,D=324)
def cam(s,**k):
    """types numbers into the fields of the view panel"""
    for a,v in k.items(): s.click(605,FIELD[a]); time.sleep(.25); s.type(f'{v}\n'); time.sleep(.35)
Pc3d.cam=cam
def settle(s,quiet=.5,limit=25):
    """waits until the picture has stopped changing"""
    t=time.time(); a=grab().tobytes(); q=time.time()
    while time.time()-t<limit and time.time()-q<quiet:
        time.sleep(.12); b=grab().tobytes()
        if b!=a: a=b; q=time.time()
    return time.time()-t
def cam(s,**k):
    """types numbers into the fields of the view panel"""
    for a,v in k.items(): s.click(605,FIELD[a]); time.sleep(.3); s.type(f'{v}\n'); s.settle()
def iso(s): s.key('Shift_L+F4'); s.settle(); s.keys('ia'); s.settle(); s.esc(1)
def persp(s): s.key('Alt_L+F4'); s.settle(); s.keys('ia'); s.settle(); s.esc(1)
def front(s): s.key('Shift_L+F1'); s.settle(); s.esc(1)
for f in (settle,cam,iso,persp,front): setattr(Pc3d,f.__name__,f)
def readout():
    """the numbers on the bottom line"""
    import re
    t=' '.join(w[0] for w in words(None,(0,462,532,480))); return [float(x) for x in re.findall(r'-?\d+\.\d+',t)],t
def zoom(s,x0,y0,x1,y1,at):
    """Image, Window in a flat view, by two clicks. at(x,y) gives the screen place now; afterwards, use fit()"""
    s.keys('iw'); a=at(x0,y0); s.click(a[0],a[1]-35); time.sleep(.3); b=at(x1,y1); s.click(b[0],b[1]-35); s.settle()
Pc3d.zoom=zoom
