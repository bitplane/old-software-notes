#!/usr/bin/env python3
import sys; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from camp import *
K=.8582
class R(Hand):
    ox,oy=70,210
    zoom=None                         # (x0,y0,k) guitar mm at lower left of the view and pixels per mm
    def px(s,x,y):
        if s.zoom: a,b,k=s.zoom; return 128+(x-a)*k, 397-(y-b)*k
        return 128+(x+s.ox)*K, 397-(y+s.oy)*K
    def at(s,x,y,b=1,**k): s.click(*s.px(x,y),b,**k)
    def snap(s,x,y,b=1,**k):          # grid points are taken from the lower left of the pointer
        p=s.px(x,y); s.click(p[0]+3,p[1]-3,b,**k)
    def menu(s,tx,x,y,rest=.5):
        s.move(tx,9); s.wait(rest); s.move(x,y); s.wait(.25); s.press()
    def right(s): s.press(3); s.wait(.3)
ARC=[(0,0),(20,100),(30,120),(80,160),(130,160),(160,150),(240,110),(270,100),(310,110),(380,120),(440,30)]
import io
from PIL import Image as _I
def grab(box=(0,0,640,400)):
    x0,y0,w,h=box
    b=subprocess.run(['import','-display',DISP,'-window','root','-crop','%dx%d+%d+%d'%(w,h,x0,y0),'+repage','png:-'],capture_output=True,timeout=60).stdout
    return _I.open(io.BytesIO(b)).convert('L')
def busy():
    im=grab((560,2,30,3)); return sum(im.histogram()[:128])>45
def idle(s,limit=300,quiet=2):
    """until 'In Arbeit ....' has been gone for some looks"""
    t=time.time(); n=0
    while time.time()-t<limit:
        if busy(): n=0
        else:
            n+=1
            if n>=quiet: return time.time()-t
        s.wait(.15)
    s.shot('stuck'); sys.exit('busy too long')
R.idle=idle
def ready(s,limit=200):
    """until the box ABRIR UN PLANO is up"""
    from PIL import ImageChops
    box=(195,155,250,100); ref=_I.open(W+'/shots/tmpl.png').convert('L').crop((195,155,445,255)); t=time.time()
    while time.time()-t<limit:
        subprocess.run('w=$(xdotool search --onlyvisible --class hatari | head -1); [ -n "$w" ] && xdotool windowmove $w 0 0 windowfocus $w',shell=True,env=dict(os.environ,DISPLAY=DISP),capture_output=True)
        time.sleep(.3); im=grab(box)
        if im.size==ref.size and sum(ImageChops.difference(im,ref).histogram()[100:])<400: time.sleep(1); return
        time.sleep(.5)
    s.shot('stuck'); sys.exit('no start box')
R.ready=ready
def new(s,name):
    s.click(319,240); s.wait(2); s.type(name); s.click(410,197); s.wait(.3); s.click(435,270); s.wait(3); s.idle()
R.new=new
def typed(s,t,esc=False):
    if esc: s.key('Escape')
    s.type(t); s.key('Return'); s.wait(.3)
R.typed=typed
