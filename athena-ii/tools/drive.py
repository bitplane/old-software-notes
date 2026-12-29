#!/usr/bin/env python3
"""drive.py - drives Athena II's mouse and keyboard on a hidden display (ATHENA_DISPLAY, default 171). Positions are pixels of the Atari's 640x400 screen.
usage: drive.py CMD [CMD...]; each CMD is one of
  j:DX,DY  uncorrected relative move (for GEM alerts, whose arrow pointer is not looked for)
  p:X,Y  g:X,Y  r:  l:   EXACT, by the ST's keyboard mouse (Alternate+arrows): p = put the pointer at X,Y, g = put and
                     left click (Alternate+Insert), l: = left click where it is, r: = right click (Alternate+Home)
  m:X,Y  c:X,Y[,B]   move, click (B 1 left, 3 right) by real mouse motion: loses motion, avoid. Only inside Athena's own screens (its pointer is a cross);
                     GEM boxes (file selector, alerts) show an arrow: use the keyboard there
  k:NAME[+NAME]      key, e.g. k:Return k:Escape
  t:TEXT             types text
  w:SECONDS          waits
  s:NAME[,X,Y,W,H]   picture into shots/NAME.png"""
import ctypes,os,struct,subprocess,sys,time
D = os.environ.get('ATHENA_WORK', os.path.expanduser('~/tmp/oc-learn-athena-ii'))+'/run'
number = os.environ.get('ATHENA_DISPLAY', '171')
if number in ('0','1'):
    sys.exit('Use a hidden display.')
DISP = ':' + number
X=ctypes.CDLL('libX11.so.6'); T=ctypes.CDLL('libXtst.so.6'); P=ctypes.c_void_p
X.XOpenDisplay.restype=P; X.XFlush.argtypes=[P]; X.XStringToKeysym.restype=ctypes.c_ulong; X.XKeysymToKeycode.argtypes=[P,ctypes.c_ulong]; X.XKeysymToKeycode.restype=ctypes.c_ubyte
T.XTestFakeRelativeMotionEvent.argtypes=[P,ctypes.c_int,ctypes.c_int,ctypes.c_ulong]; T.XTestFakeButtonEvent.argtypes=[P,ctypes.c_uint,ctypes.c_int,ctypes.c_ulong]; T.XTestFakeKeyEvent.argtypes=[P,ctypes.c_uint,ctypes.c_int,ctypes.c_ulong]
d=X.XOpenDisplay(DISP.encode())
if not d: sys.exit('no display '+DISP)
SHIFTED=dict(zip('~!@#$%^&*()_+{}|:"<>?',"`1234567890-=[]\\;',./"))
NAMES={' ':'space','`':'grave','-':'minus','=':'equal','[':'bracketleft',']':'bracketright','\\':'backslash',';':'semicolon',"'":'apostrophe',',':'comma','.':'period','/':'slash'}
def code(n): return X.XKeysymToKeycode(d,X.XStringToKeysym(NAMES.get(n,n).encode()))
# Far better: Hatari's command fifo (start.sh passes --cmd-fifo) hands key strokes to the ST's keyboard chip directly,
# so none are lost however busy the host is. ST scancodes, US layout.
FIFO=D+'/cmd.fifo'
SCAN={'Escape':1,'minus':12,'equal':13,'BackSpace':14,'Tab':15,'Return':28,'semicolon':39,'apostrophe':40,'grave':41,'Shift_L':42,
      'backslash':43,'comma':51,'period':52,'slash':53,'Alt_L':56,'space':57,'Home':71,'Up':72,'Left':75,'Right':77,'Down':80,
      'Insert':82,'Delete':83,'bracketleft':26,'bracketright':27,'Undo':97,'Help':98}
for _r,_b in (('1234567890',2),('qwertyuiop',16),('asdfghjkl',30),('zxcvbnm',44)):
    SCAN.update({c:_b+i for i,c in enumerate(_r)})
def raw(n,on):
    if os.path.exists(FIFO):
        n=NAMES.get(n,n)
        f=os.open(FIFO,os.O_WRONLY|os.O_NONBLOCK)    # one open per event: Hatari complains while an idle writer holds it
        os.write(f,b'hatari-event %s 0x%02x\n'%(b'keydown' if on else b'keyup',SCAN[n])); os.close(f); return
    T.XTestFakeKeyEvent(d,code(n),on,0); X.XFlush(d)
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
def rel(dx,dy): T.XTestFakeRelativeMotionEvent(d,int(dx),int(dy),0); X.XFlush(d)
# Athena loses about half of all mouse motion, so the pointer is moved in small relative steps (Hatari runs with --grab)
# and found again in a screenshot after each one, until it is where it should be.
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import pos as finder
def look(): return finder.find(finder.grab())
def acquire():
    for n in range(12):
        at=look()
        if at: return at
        rel(-23 if n%8<4 else 23,-17 if n%4<2 else 17); time.sleep(.25)
def move(tx,ty,tol=1):
    at=acquire()
    for n in range(150):
        if at is None: break
        ex,ey=int(tx)-at[0],int(ty)-at[1]
        if abs(ex)<=tol and abs(ey)<=tol:
            time.sleep(1.5); again=acquire()   # motion can arrive late
            if again==at: return
            at=again; continue
        rel(max(-36,min(36,ex)),max(-36,min(36,ey))); time.sleep(.3)
        at=look() or acquire()
    print('pointer: wanted',(tx,ty),'got',at)
def btn(b,on): T.XTestFakeButtonEvent(d,b,on,0); X.XFlush(d)
def press(b=1,t=.4): time.sleep(.4); btn(b,1); time.sleep(t); btn(b,0); time.sleep(.8)
def shot(a):
    n,*r=a.split(','); c=['import','-display',DISP,'-window','root']
    r=r or ['0','0','640','400']; c+=['-crop',f'{r[2]}x{r[3]}+{r[0]}+{r[1]}','+repage']
    subprocess.run(c + [f'{D}/shots/{n}.png'], check=True)
# The ST's own keyboard mouse: Alternate+arrow moves 8 pixels, with Shift 1 pixel; Alternate+Insert / Clr-Home click.
# Nothing is lost that way, so home into the top left corner and count from there.
HOLD=float(os.environ.get('ATHENA_HOLD','0.012'))
def tap(k):
    raw(k,1); time.sleep(HOLD); raw(k,0); time.sleep(HOLD)
def arrows(k,n,fine=False):
    if n<=0: return
    raw('Alt_L',1)
    if fine: raw('Shift_L',1)
    time.sleep(.08)
    if os.path.exists(FIFO):   # down and up in one command (keypress), so a busy host can't stretch a tap into key repeat
        for i in range(0,n,10):
            f=os.open(FIFO,os.O_WRONLY|os.O_NONBLOCK)
            os.write(f,b'hatari-event keypress 0x%02x\n'%SCAN[k]*min(10,n-i)); os.close(f); time.sleep(.25)
        time.sleep(.3)
    else:
        for i in range(n): tap(k)
    if fine: raw('Shift_L',0)
    raw('Alt_L',0); time.sleep(.08)
# The coordinate readout at the foot of the screen (Info > SET SCREEN DISPLAY > ABSOLUTE CARTESIAN) is the sure way to know
# where the pointer is: it works with rubber bands. The pixel mapping is for magnification 1, units inches, no offset.
import json,io
from PIL import Image
import numpy as np
GLYPHS=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'glyphs.json')))
def readout():
    a=np.array(Image.open(io.BytesIO(subprocess.run(['import','-display',DISP,'-window','root','-crop','640x400+0+0','+repage','png:-'],capture_output=True,check=True).stdout)).convert('L'))<128
    out=[]
    for x0,x1,l0,l1 in ((135,315,102,128),(380,560,348,374)):
        if not a[382:393,l0:l1].any(): return None
        b=a[382:393,x0:x1]; cols=b.any(0); s=''; i=0
        while i<len(cols):
            if cols[i]:
                j=i
                while j<len(cols) and cols[j]: j+=1
                if j-i>1: s+=GLYPHS.get(''.join('1' if v else '0' for v in b[:,i:j].flatten())+f'/{j-i}','?')
                i=j
            else: i+=1
        s=s.replace('?','9')
        try: out.append(float(s))
        except ValueError: return None
        if abs(out[-1])>9: return None       # other lettering there (the splash screen), not the readout
    return (round(318+out[0]*36),round(210-out[1]*30))
def locate():
    return readout() or look()
def settled():
    last=locate()
    for i in range(12):
        time.sleep(float(os.environ.get('ATHENA_SETTLE','0.6'))); at=locate()
        if at==last: return at
        last=at
    return last
# Best of all: tell EmuTOS where the mouse is. Its position (two words) is at 0x21f0 in this ROM (etos512us.img, 1.4;
# found by dumping RAM), Hatari's debugger writes it through the fifo, and a 1 px nudge there and back makes it take effect.
MOUSE=int(os.environ.get('ATHENA_MOUSE','0x21f0'),16)
def command(s):
    f=os.open(FIFO,os.O_WRONLY|os.O_NONBLOCK); os.write(f,(s+'\n').encode()); os.close(f)
def peek():
    """the mouse position read back from the ST's memory; waits until the emulator has taken everything sent before"""
    f=D+'/mouse.bin'
    if os.path.exists(f): os.remove(f)
    command('hatari-debug savebin %s $%x 4'%(f,MOUSE))
    for i in range(100):
        time.sleep(.1)
        if os.path.exists(f) and os.path.getsize(f)==4: return struct.unpack('>HH',open(f,'rb').read())
def put(x,y):
    if not os.path.exists(FIFO): return put_looking(x,y)
    for n in range(4):
        ev=['hatari-event keydown 0x38','hatari-event keydown 0x2a','hatari-event keypress 0x4d','hatari-event keypress 0x4b',
            'hatari-event keyup 0x2a','hatari-event keyup 0x38']
        command('\n'.join(['hatari-debug w w $%x #%d #%d'%(MOUSE,x,y)]+ev))
        time.sleep(float(os.environ.get('ATHENA_SETTLE','0.3')))
        at=peek()
        if at and abs(at[0]-x)<=1 and at[1]==y: break
    r=readout()
    print('at',(x,y),'' if at and abs(at[0]-x)<=1 else 'MEMORY SAYS %s'%(at,),'' if r is None or (abs(r[0]-x)<=10 and abs(r[1]-y)<=10) else 'readout %s'%(r,))
def put_looking(x,y,tol=2):
    """closed loop: step, look, correct. Taps are lost when the host is busy, so never trust a count."""
    at=settled()
    for n in range(14):
        if at is None:                      # not found: go to the middle of the screen and look again
            arrows('Left',82); arrows('Up',52); arrows('Right',20+3*n); arrows('Down',15+n); at=settled(); continue
        ex,ey=x-at[0],y-at[1]
        if abs(ex)<=tol and abs(ey)<=tol: print('at',at); return True
        cx=int(ex/8) if abs(ex)>9 else 0; cy=int(ey/8) if abs(ey)>9 else 0
        if cx or cy:
            arrows('Right' if cx>0 else 'Left',abs(cx)); arrows('Down' if cy>0 else 'Up',abs(cy))
        else:
            arrows('Right' if ex>0 else 'Left',abs(ex),True); arrows('Down' if ey>0 else 'Up',abs(ey),True)
        at=settled()
    print('pointer: wanted',(x,y),'got',at); return False
def settle_screen(quiet=1.2,limit=25):
    """waits until the picture has stopped changing: on a loaded host the program lags far behind the clicks"""
    def g(): return subprocess.run(['import','-display',DISP,'-window','root','-crop','640x400+0+0','+repage','rgb:-'],capture_output=True).stdout
    last=g(); since=t0=time.time()
    while time.time()-since<quiet and time.time()-t0<limit:
        time.sleep(.3); now=g()
        if now!=last: last=now; since=time.time()
def click(k):
    raw('Alt_L',1); time.sleep(.1); raw(k,1); time.sleep(.4); raw(k,0); time.sleep(.1); raw('Alt_L',0); time.sleep(.3); settle_screen()
def do(c):
    k,_,a=c.partition(':'); v=[float(q) for q in a.split(',')] if k in('m','c','w','p','g') else []
    if k=='j':
        dx,dy=[int(q) for q in a.split(',')]
        for way,n in (('Right' if dx>0 else 'Left',abs(dx)),('Down' if dy>0 else 'Up',abs(dy))):
            arrows(way,n//8); arrows(way,n%8,True)
    elif k=='p': put(*[int(q) for q in v])
    elif k=='g': put(*[int(q) for q in v]); click('Insert')
    elif k=='l': click('Insert')
    elif k=='r': click('Home')
    elif k=='m': move(*v[:2])
    elif k=='c': move(*v[:2]); press(int(v[2]) if len(v)>2 else 1)
    elif k=='k': key(a)
    elif k=='t': typ(a)
    elif k=='w': time.sleep(v[0])
    elif k=='s': shot(a)
    else: sys.exit('what is '+c)
    time.sleep(.03)
if __name__=='__main__':
    for c in sys.argv[1:]: do(c)
