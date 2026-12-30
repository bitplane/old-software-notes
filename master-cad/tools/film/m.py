"""Drive Master CAD in Hatari at a human pace and log every step in emulated time (VBL count)."""
import os,re,struct,subprocess,time,json,math,sys
from pathlib import Path
W=Path.home()/'tmp/oc-film-master-cad'; D=':328'
env={**os.environ,'DISPLAY':D}
_x=subprocess.Popen(['xdotool','-'],stdin=subprocess.PIPE,env=env,text=True,bufsize=1)
def xd(s): _x.stdin.write(s+'\n'); _x.stdin.flush()
def ctl(c):
    fd=os.open(W/'hatari.fifo',os.O_WRONLY|os.O_NONBLOCK)
    with os.fdopen(fd,'w') as f: f.write(c+'\n')
def ask(cmd,pat,n=6000):
    with open(W/'hatari.log','rb') as log:
        log.seek(0,2); ctl('hatari-debug '+cmd); buf=b''
        for i in range(n):
            time.sleep(.003); buf+=log.read(); m=re.search(pat,buf)
            if m: return m
    raise RuntimeError('no answer to '+cmd+repr(buf[-300:]))
def pos():
    m=ask('m b $21EC-$21F0',rb'0*21EC: ((?:[0-9A-Fa-f]{2} ){4})')
    return struct.unpack('>HH',bytes.fromhex(m[1].decode()))
def vbl():
    m=ask('evaluate VBL',rb'= (?:%\S+[^\n]*?)?.*?#(\d+)'); return int(m[1])
def shot(n): ImageGrab.grab(xdisplay=D).save(W/f'shots/{n}.png')
def _rel(dx,dy): xd(f'mousemove 320 200 mousemove_relative -- {dx} {dy}')
def move(x,y,dur=None):
    """eased pointer move in emulated time, then corrected from the program's own pointer position"""
    x0,y0=pos(); d=math.hypot(x-x0,y-y0)
    if dur is None: dur=min(1.4,.3+d/420)
    v0=vbl(); lx,ly=0,0
    while 1:
        s=min(1,(vbl()-v0)/HZ/dur); e=s*s*(3-2*s); nx,ny=round((x-x0)*e),round((y-y0)*e)
        if (nx,ny)!=(lx,ly): _rel(nx-lx,ny-ly); lx,ly=nx,ny
        if s>=1: break
    for k in range(25):
        wait(.05); a,b=pos()
        if (a,b)==(x,y): return
        _rel(max(-40,min(40,x-a)),max(-40,min(40,y-b)))
    raise RuntimeError(f'pointer stuck at {a},{b} wanted {x},{y}')
HZ=71.2
def wait(s):
    """wait s seconds of the Atari's own time"""
    e=vbl()+s*HZ
    while 1:
        n=vbl()
        if n>=e: return
        time.sleep(min(.2,(e-n)/HZ*.7))
def btn(b=1,hold=.16): xd(f'mousedown {b}'); wait(hold); xd(f'mouseup {b}'); wait(.12)
def click(x,y,dur=None,pre=.25): move(x,y,dur); wait(pre); btn()
def key(k,after=.08): xd(f'key --delay 60 {k}'); wait(after+.06)
def typ(s,gap=.13):
    for c in s:
        key({'.':'period',':':'shift+semicolon','\\':'backslash','-':'minus',' ':'space'}.get(c,c),gap)
MT={'Desk':39,'File':87,'Control':147,'View':207,'Planes':263,'Tools':323,'Mode':375,'Select':431,'Process':499,'3-D':555}
from PIL import ImageGrab
import io
def scr(box=None):
    """the Atari's screen as a 640x400 black and white picture"""
    im=ImageGrab.grab(xdisplay=D).convert('L').point(lambda v:255*(v>127)).convert('1')
    return im.crop(box) if box else im
def black(box): im=scr(box); return sum(1 for v in im.getdata() if not v)/(im.width*im.height)
def until(f,s=60,what=''):
    e=vbl()+s*HZ
    while not f():
        if vbl()>e: shot('fail'); raise RuntimeError('waited too long: '+(what or str(f)))
        wait(.1)
bar=lambda: black((0,16,640,20))>.2 or black((2,18,20,19))>.9
def ready(s=240,title=0):
    """the readings in the status bar are back: the program listens again"""
    until(lambda: black((8,370,90,397))>.05 and black((536,370,600,397))>.03 and (title or black((60,2,580,14))<.02 or bar()),s,'status bar')
def menu(t,y,x=None,pre=.25):
    tx=MT[t] if isinstance(t,str) else t
    ready()
    move(tx,0)
    for i in range(8):
        try: until(bar,1.2,'menu bar'); break
        except RuntimeError:
            if i==7: raise
            move(tx,6+3*i,.15); move(tx,0,.2); _rel(0,-3)
    wait(.35); move(tx,9,.15)
    until(lambda: black((tx-3,2,tx+3,16))>.5,8,'menu title'); wait(pre)
    move(x or tx,y,.35+(y-9)/400); wait(.35); btn(); wait(.3)
def P(x,y): return round(320+40*x),round(200-40*y)      # plan, 1:50
def Fr(x,z): return round(320+40*x),round(340-40*z)     # front, 1:50
def planes(z1,z2,cut=0,hi=0,low=0,ok=1):
    """Planes > Normal; cut/hi/low: press that button"""
    menu('Planes',31); wait(1.2); ready(title=1); click(320,340-round(40*z1)); wait(.4); click(320,340-round(40*z2)); wait(1.5)
    for b,y in ((cut,163),(hi,210),(low,257)):
        if b: click(362,y); wait(.3)
    if ok: click(275,311); wait(1); ready()
msg=lambda: black((60,2,580,18))>.012
def done():
    """right button ends a selection"""
    for i in range(6):
        btn(3,.7); wait(.6)
        if not msg(): break
    ready()
def select(x,y): menu('Select',63); until(msg,20); wait(.3); click(x,y); wait(1.2); done()
def number(n):
    for i in range(3): key('BackSpace')
    typ(str(n)); wait(.4)
def crotn(deg,n):
    menu('Process',191); until(msg); click(*P(0,0)); wait(1.8); click(300,209); wait(.2); number(deg); click(255,289); wait(1.8)
    number(n); click(261,265); wait(1.5); ready()
_j=[0]
def ready(s=240,title=0):
    """the readings in the status bar are back: the program listens again. It wants a touch of the mouse to show them."""
    ok=lambda: black((8,370,90,397))>.05 and black((536,370,600,397))>.03 and (title or bar() or black((60,2,580,14))<.02)
    e=vbl()+s*HZ; n=0
    while not ok():
        if vbl()>e: shot('fail'); raise RuntimeError('status bar did not come back')
        wait(.12); n+=1
        if n%5==0: _rel(*((9,5) if _j[0]%2 else (-9,-5))); _j[0]+=1
def still(s=1.2,limit=400):
    """the picture has stopped changing for s seconds"""
    e=vbl()+limit*HZ; a=None; t=vbl()
    while vbl()<e:
        b=scr((0,20,640,366)).tobytes()
        if b!=a: a=b; t=vbl()
        elif vbl()-t>s*HZ: return
        wait(.08)
def menu3(tx,y,x=None):
    move(tx,0)
    for i in range(300):
        try: until(bar,1.2,'menu bar'); break
        except RuntimeError: move(tx,8+i%2,.15); move(tx,0,.2); _rel(0,-3)
    wait(.35); move(tx,9,.15); wait(.5); move(x or tx,y,.5); wait(.35); btn(); wait(.3)
