import os,subprocess,time,json
from PIL import ImageGrab, ImageChops
W=os.path.expanduser('~/work/flash-cad'); os.environ['DISPLAY']=':392'
BOX=(192,184,832,534)          # the program's 640x350 picture on the hidden display
def xd(*a): subprocess.run(['xdotool',*a],check=True)
def grab(): return ImageGrab.grab(bbox=BOX,xdisplay=':392').convert('RGB')
def shot(n): grab().save(W+'/shots/%s.png'%n)
def settle(t=.12,n=40):
    """wait until the picture stops changing (the clock at top right is masked)"""
    a=None
    for i in range(n):
        time.sleep(t); b=grab(); b.paste((0,0,0),(560,0,640,12))
        if a is not None and ImageChops.difference(a,b).getbbox() is None: return
        a=b
NAMES={'.':'period','/':'slash','-':'minus','*':'asterisk',' ':'space',',':'comma'}
def key(k,w=.12):
    xd('key','--delay','90',k); time.sleep(w)
def typ(s):
    for c in s: key(NAMES.get(c,c),.1)
def keys(*ks):
    for k in ks: key(k,.25)
def start_program():
    typ_dos('cd \\flash!'); typ_dos('flash!'); time.sleep(6); key('Return',1.5); key('Escape',2)
def typ_dos(s):
    xd('type','--delay','90','--',s); key('Return',1.0)
def stop():
    import signal
    for f in ('dbx.pid','xvfb.pid'):
        p=W+'/'+f
        if os.path.exists(p):
            pid=int(open(p).read())
            try: os.kill(pid,signal.SIGTERM)
            except ProcessLookupError: pass
            os.remove(p); time.sleep(1)

cur=[317,180]
def home(): key('Home',.2); cur[0],cur[1]=317,180
def go(X,Y):
    """Home, then arrows, to picture position X,Y (8 across, 5.8 down a press)"""
    home()
    n=(X-317+(4 if X>317 else -4))//8 if X>317 else -((317-X+4)//8)
    m=round((Y-180)/5.8)
    for i in range(abs(n)): key('Right' if n>0 else 'Left',.06)
    for i in range(abs(m)): key('Down' if m>0 else 'Up',.06)
def enter(w=.5): key('Return',w); settle()
def menu(X,Y): key('1',.8); settle(); go(X,Y); enter()
def f10(x,y):
    key('F10' if False else '0x0',0) if False else None
    xd('key','--delay','90','76'); time.sleep(.4); typ(str(x)); key('Return',.3); typ(str(y)); key('Return',.8); settle()
def leave(): key('period',.4); key('period',.6); settle()

CX,CY=317,151
def colour(n): go([228,253,279,305,330,357][n-1],7); enter()
def block(z,h):
    menu(266,304)
    go(54,343); enter(); typ(str(z)); key('Return',.8); settle()
    go(112,343); enter(); typ(str(h)); key('Return',.8); settle()
    shot('blk_par')
    go(60,45); enter(); go(580,322); enter(); settle(.3)
