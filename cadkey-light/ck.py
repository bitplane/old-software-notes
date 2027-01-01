"""ck.py - works CADKEY Light 7 in DOSBox-X on the hidden display :291"""
import ctypes,math,os,random,sys,time
import numpy as np
from PIL import Image
D=os.path.expanduser('~/work/cadkey-light')
class XImage(ctypes.Structure): _fields_=[(n,ctypes.c_int) for n in('width','height','xoffset','format')]+[('data',ctypes.POINTER(ctypes.c_char))]+[(n,ctypes.c_int) for n in('byte_order','bitmap_unit','bitmap_bit_order','bitmap_pad','depth','bytes_per_line','bits_per_pixel')]
X=ctypes.CDLL('libX11.so.6'); T=ctypes.CDLL('libXtst.so.6'); P=ctypes.c_void_p
X.XOpenDisplay.restype=P; X.XDefaultRootWindow.restype=ctypes.c_ulong; X.XDefaultRootWindow.argtypes=[P]
X.XGetImage.restype=ctypes.POINTER(XImage); X.XGetImage.argtypes=[P,ctypes.c_ulong,ctypes.c_int,ctypes.c_int,ctypes.c_uint,ctypes.c_uint,ctypes.c_ulong,ctypes.c_int]
X.XDestroyImage.argtypes=[ctypes.POINTER(XImage)]; X.XFlush.argtypes=[P]; X.XStringToKeysym.restype=ctypes.c_ulong; X.XKeysymToKeycode.argtypes=[P,ctypes.c_ulong]; X.XKeysymToKeycode.restype=ctypes.c_ubyte
T.XTestFakeRelativeMotionEvent.argtypes=[P,ctypes.c_int,ctypes.c_int,ctypes.c_ulong]; T.XTestFakeMotionEvent.argtypes=[P,ctypes.c_int,ctypes.c_int,ctypes.c_int,ctypes.c_ulong]; T.XTestFakeButtonEvent.argtypes=[P,ctypes.c_uint,ctypes.c_int,ctypes.c_ulong]; T.XTestFakeKeyEvent.argtypes=[P,ctypes.c_uint,ctypes.c_int,ctypes.c_ulong]
_d=None
def dpy():
    global _d
    if _d is None:
        _d=X.XOpenDisplay(b':531')
        if not _d: raise SystemExit('display :291 is not there; start the PC first (up)')
    return _d
def grab(w=1024,h=768):
    """the picture, the whole hidden screen"""
    d=dpy(); i=X.XGetImage(d,X.XDefaultRootWindow(d),0,0,w,h,0xffffffff,2); c=i.contents
    im=Image.frombuffer('RGB',(c.width,c.height),ctypes.string_at(c.data,c.bytes_per_line*c.height),'raw','BGRX',c.bytes_per_line,1); X.XDestroyImage(i)
    return im
SHIFTED=dict(zip('~!@#$%^&*()_+{}|:"<>?',"`1234567890-=[]\\;',./"))
NAMES={' ':'space','`':'grave','-':'minus','=':'equal','[':'bracketleft',']':'bracketright','\\':'backslash',';':'semicolon',"'":'apostrophe',',':'comma','.':'period','/':'slash','\n':'Return','\b':'BackSpace'}
def code(name): return X.XKeysymToKeycode(dpy(),X.XStringToKeysym(NAMES.get(name,name).encode()))
class Problem(Exception): pass
class Hand:
    """the mouse and keyboard, moving at a person's speed. Positions are pixels of the hidden screen"""
    def __init__(s,speed=1.0,seed=5):
        s.speed=speed; s.r=random.Random(seed); s.x,s.y=320,240
        try: s.x,s.y=map(float,open(D+'/pos.txt').read().split())
        except (OSError,ValueError): pass
    def close(s): open(D+'/pos.txt','w').write(f'{s.x} {s.y}')
    K=.32; KY=.32      # pixels of CADKEY for one step of the mouse, with sensitivity=25 in ck.conf
    def put(s,x,y):
        """moves in steps small enough for the captured mouse, which loses more than 160 pixels at once"""
        n=max(1,math.ceil(max(abs(x-s.x),abs(y-s.y))/110)); x0,y0=s.x,s.y
        for i in range(1,n+1):
            s._put(x0+(x-x0)*i/n,y0+(y-y0)*i/n)
            if i<n: time.sleep(.03)
    def _put(s,x,y):
        """moves the captured mouse; the program only sees steps, so the rest that's lost in rounding is kept"""
        s.fx=getattr(s,'fx',0)+(x-s.x)/s.K; s.fy=getattr(s,'fy',0)+(y-s.y)/s.KY; dx,dy=round(s.fx),round(s.fy); s.fx-=dx; s.fy-=dy
        if dx or dy: T.XTestFakeRelativeMotionEvent(dpy(),dx,dy,0); X.XFlush(dpy())
        s.x,s.y=x,y
    def sync(s):
        """looks where the crosshair or the arrow really is"""
        p=arrow() or cross()
        if p: s.x,s.y=p; s.fx=s.fy=0
        return p
    def move(s,x,y,pace=1.0,curve=1.0):
        s.sync()
        x0,y0=s.x,s.y; d=math.hypot(x-x0,y-y0)
        if d<.3: return s.put(x,y)
        t=(.16+.16*math.log2(1+d/14))/s.speed/pace; n=max(3,int(t/.0165)); bend=s.r.uniform(-.07,.07)*d*curve; nx,ny=-(y-y0)/d,(x-x0)/d; t0=time.time(); pk=s.r.uniform(.9,1.15)
        for i in range(1,n+1):
            u=(i/n)**pk; e=u*u*u*(10-15*u+6*u*u); b=math.sin(math.pi*e)*bend; s.put(x0+(x-x0)*e+nx*b,y0+(y-y0)*e+ny*b)
            w=t0+t*i/n-time.time()
            if w>0: time.sleep(w)
        s.put(x,y); time.sleep(.06)
        for _ in range(3):
            p=s.sync()
            if not p or math.hypot(p[0]-x,p[1]-y)<1: break
            s.put(x,y); time.sleep(.08)
    def pause(s,a=.12,b=.25): time.sleep(s.r.uniform(a,b)/s.speed)
    def button(s,b,on): T.XTestFakeButtonEvent(dpy(),b,on,0); X.XFlush(dpy())
    def press(s,b=1): s.button(b,1); time.sleep(.09); s.button(b,0)
    def click(s,x,y,b=1,pace=1.0): s.move(x,y,pace); s.pause(); s.press(b); s.pause()
    def rclick(s): s.pause(); s.press(3); s.pause()
    def drag(s,x,y,x2,y2,pace=.8): s.move(x,y); s.pause(); s.button(1,1); time.sleep(.12); s.move(x2,y2,pace,curve=0); s.pause(); s.button(1,0); s.pause()
    def raw(s,name,on): T.XTestFakeKeyEvent(dpy(),code(name),on,0); X.XFlush(dpy())
    def key(s,k):
        """one key, for example 'F9', 'Return' or 'Shift_L+F1'"""
        *m,k=k.split('+') if k!='+' else ['+']
        for i in m: s.raw(i,1); time.sleep(.04)
        s.raw(k,1); time.sleep(.06 if s.speed<=2 else .02); s.raw(k,0); time.sleep(.05 if s.speed<=2 else .02)
        for i in m: s.raw(i,0); time.sleep(.04)
    def type(s,t):
        for c in t:
            if c in SHIFTED: s.key('Shift_L+'+NAMES.get(SHIFTED[c],SHIFTED[c]))
            elif c.isupper(): s.key('Shift_L+'+c.lower())
            else: s.key(NAMES.get(c,c))
            time.sleep(s.r.uniform(.02,.09)/s.speed if s.speed<=2 else 0)
def awake(on): pass      # the emulator is paused from outside with tools/pause
def cross(im=None):
    """middle of CADKEY's white crosshair, or None. It is drawn by inverting, so where it crosses the drawing it isn't white"""
    a=(np.asarray(im or grab()).astype(int).min(2)>200).astype(int); a[:29]=0; a[742:]=0; a[:,:122]=0; a[:,1022:]=0
    c=np.cumsum(np.pad(a,((0,0),(27,26))),1); H=c[:,51:]-c[:,:-51]; c=np.cumsum(np.pad(a,((27,26),(0,0))),0); V=c[51:]-c[:-51]
    h,w=a.shape; H=H[:h,:w]; V=V[:h,:w]; e=np.zeros((h,w)); t=np.where((H>16)&(V>16),H+V,0)
    for d in(2,-2,4,-4): t[(np.roll(H,d,0)>12)|(np.roll(V,d,1)>12)]=0      # white boxes and letters of dialogs aren't it
    y,x=np.unravel_index(t.argmax(),t.shape)
    return (int(x)-1,int(y)-1) if t[y,x]>=60 else None
import json
_F=None
def chars(im=None,box=(0,0,1024,768)):
    """every letter of the screen font in the box, on any plain background: [(y,x,letter)]"""
    global _F
    if _F is None:
        _F={}
        for c,h in json.load(open(D+'/font.json')).items(): _F[(int(h[:24],16)<<0,int(h[24:],16))]=c
    a=np.asarray((im or grab()).crop(box)).astype(np.uint32); p=a[...,0]<<16|a[...,1]<<8|a[...,2]; out=[]; h,w=p.shape
    K0=np.array(sorted({k[0]>>48 for k in _F}),np.uint64)
    for col in np.unique(p):
        m=(p==col).astype(np.uint64); row=np.zeros((h,w-9),np.uint64)
        for i in range(10): row|=m[:,i:w-9+i]<<np.uint64(9-i)
        # a cell matches when its 16 rows are those of a letter: compare in two halves of 8 rows, 12 bits each (96 bits, so in 4 parts of 4 rows)
        part=np.zeros((h-3,w-9),np.uint64)
        for r in range(4): part|=row[r:h-3+r]<<np.uint64(12*(3-r))
        global _P
        if '_P' not in globals(): _P={}; [_P.setdefault(tuple(int(H[j*12:j*12+12],16) for j in range(4)),c) for c,H in json.load(open(D+'/font.json')).items()]
        q=[part[4*j:h-15+4*j] for j in range(4)]
        ok=np.isin(q[1],np.array(sorted({k[1] for k in _P}),np.uint64))&np.isin(q[2],np.array(sorted({k[2] for k in _P}),np.uint64))&((q[0]|q[1]|q[2]|q[3])>0)
        for y,x in np.argwhere(ok):
            c=_P.get(tuple(int(v[y,x]) for v in q))
            if c: out.append((box[1]+int(y),box[0]+int(x),c))
    return sorted(out)
def words(im=None,box=(0,0,1024,768)):
    """the same as pieces of text: [(text,x,y)]; two spaces or more divide pieces"""
    L={}; out=[]
    for y,x,c in chars(im,box): L.setdefault(y,[]).append((x,c))
    for y,cs in L.items():
        cs=[c for c in cs if c[1] not in'_' or 1]
        while cs:
            run=[cs[0]]
            for c in cs[1:]:
                if 10<=c[0]-run[-1][0]<=21 and (c[0]-run[-1][0])%10<=1: run.append(c)
            t='';lx=run[0][0]-10
            for q,c in run: t+=' '*(round((q-lx)/10)-1)+c; lx=q
            cs=[c for c in cs if c not in run]
            if any(c.isalnum() for c in t) or 1<len(t)<20: out.append((t.strip(),run[0][0],y)) if t.strip(' _') else 0
    return sorted(out,key=lambda t:(t[2],t[1]))
def text(im=None,box=(0,0,1024,768)):
    L={}
    for t,x,y in words(im,box): L.setdefault(y,[]).append(t)
    return ['  '.join(L[y]) for y in sorted(L)]
ARROW='k kWk kWWk kWWWk kWWWWk kWWWWWk kWWWWWWk kWWWWWWWk kWWWWWWWWk kWWWWWkkk kWkkWWk'.split()
def arrow(im=None):
    """the tip of the arrow in a dialog, or None"""
    a=np.asarray(im or grab()).astype(int); w=np.pad(a.min(2)>200,12); k=np.pad(a.max(2)<60,12); m=np.ones((768,1024),bool)
    for y,r in enumerate(ARROW):
        for x,c in enumerate(r): m&=(w if c=='W' else k)[11+y:779+y,11+x:1035+x]
    h=np.argwhere(m); return (int(h[0][1]),int(h[0][0])) if len(h) else None
class Studio(Hand):
    """the program itself: function keys for the menus, typed values and clicked places"""
    def prompt(s): return ' '.join(text(None,(122,745,1024,768)))
    def title(s): return ' '.join(text(None,(0,0,1024,26)))
    def menu(s): return [t for t in text(None,(0,30,120,190))]
    def f(s,keys,wait=.08):
        """function keys: f('111') is F1 F1 F1; 0 is F10"""
        for c in keys: s.key('F10' if c=='0' else 'F'+c); time.sleep(wait)
    def t(s,*vals,wait=.06):
        """types values with Return after each"""
        for v in vals: s.type(str(v)); s.key('Return'); time.sleep(wait)
    def esc(s,n=1):
        for _ in range(n): s.key('Escape'); time.sleep(.1)
    def home(s):
        """back to the main menu, whatever is being asked"""
        for _ in range(12):
            p=s.prompt()
            if p.startswith('Choose MAIN'): return
            if 'press RETURN' in p and 'done' not in p: s.key('Return')
            elif s.menu()[:1]==['1 NO']: s.f('1')
            else: s.key('Escape')
            time.sleep(.12)
        raise Problem('cannot get home: '+p)
    def go(s,keys): s.home(); s.f(keys)
    def dlg(s,x,y):
        """clicks in a dialog: closed loop on the arrow, which only shows after the mouse has moved"""
        def rel(dx,dy):
            n=max(abs(dx),abs(dy))//20+1; ax=ay=0
            for i in range(1,n+1):
                bx,by=dx*i//n,dy*i//n; T.XTestFakeRelativeMotionEvent(dpy(),bx-ax,by-ay,0); X.XFlush(dpy()); ax,ay=bx,by; time.sleep(.02)
            time.sleep(.15)
        time.sleep(.3)
        for i in range(14):
            p=arrow()
            if p is None:
                rel(9,9); p=arrow()
                if p is None: rel(-3000,-3000); rel(int(x/.32),int(y/.32)); p=arrow()
                if p is None: continue
            if math.hypot(p[0]-x,p[1]-y)<2.5: break
            rel(round((x-p[0])/.32),round((y-p[1])/.32))
        else: raise Problem(f'arrow at {arrow()}, wanted {x},{y}')
        s.x,s.y=x,y; s.press(); time.sleep(.3)
    def word(s,w,dx=0,dy=0):
        """clicks a word in a dialog"""
        for t,x,y in words():
            if t.startswith(w): return s.dlg(x+15+dx,y+8+dy)
        raise Problem('no '+w)
    def sel(s,*p):
        """selects entities one by one by clicking them, and says that's all"""
        s.f('1')
        for q in p: s.at(*q)
        s.key('Return'); time.sleep(.3)
        if 'omplete' in s.prompt(): s.key('Return'); time.sleep(.3)
    def win(s,a,b):
        """selects everything that's all inside a window. The rubber band hides the crosshair, so the second corner isn't checked"""
        s.f('3'); time.sleep(.15); s.at(*a); s.move(121.3+4.117*b[0],744-4.153*b[1]); time.sleep(.15); s.press(); time.sleep(.4)
    def xyz(s,*p):
        """a place, typed: KEY-IN is F9 in the position menu"""
        for q in p: s.f('9'); s.t(*q)
    def show(s): print(s.title(),'|',s.menu(),'|',s.prompt())
    def new(s,name=''):
        """a new part, by opening the saved empty one. Save the old one first: this answers No to saving"""
        s.home(); s.f('512'); time.sleep(.2)
        if 'Save current' in s.prompt(): s.f('1'); time.sleep(.2)
        s.t("empty"); time.sleep(.8); s.esc(2)
        if 'Choose MAIN' not in s.prompt(): raise Problem('new: '+s.prompt())
    def save(s,name):
        s.home(); s.f('511'); time.sleep(.2); s.t(name); time.sleep(.6)
        if s.menu()[:1]==['1 NO']: s.esc(3); raise Problem(f'{name} is there already, so it was not saved')
        print('saved',name,s.prompt()); s.esc(3)
    def attr(s,k,v): s.key(k); time.sleep(.2); s.t(v); time.sleep(.1)
    def color(s,n): s.attr('Alt_L+x',n)
    def ltype(s,n): s.attr('Alt_L+t',n)
    def width(s,n): s.attr('Alt_L+y',n)
    def pen(s,n): s.attr('Alt_L+z',n)
    def level(s,n): s.attr('Control_L+l',n)
    def auto(s): s.key('Alt_L+a'); time.sleep(.6)
    def status(s): return [t for t in text(None,(0,260,120,745))]
    def line(s,a,b): s.go('111'); s.xyz(a,b)
    def circle(s,c,r): s.go('131'); s.t(r); s.xyz(c)
    def arc(s,c,r,a,b,*more): s.go('121'); s.t(r,a,b); s.xyz(c)
    def px(s,x,y): return 121.3+4.117*x,744-4.153*y      # drawing units to the screen, in the top view of a part that was just opened
    def at(s,x,y,px=0):
        """clicks a place of the drawing (or a pixel, with px=1), and checks that the crosshair is really there"""
        q=(x,y) if px else s.px(x,y)
        for _ in range(6):
            s.move(*q); p=cross()
            if p and math.hypot(p[0]-q[0],p[1]-q[1])<1.6: break
            time.sleep(.15)
        else: raise Problem(f'crosshair at {p}, wanted {q}: '+s.prompt())
        s.pause(); s.press(); time.sleep(.2)
        if 'press RETURN' in s.prompt() and 'done' not in s.prompt(): m=s.prompt(); s.key('Return'); raise Problem(m+f' at {x},{y}')
def pr(s,tag=''): print(tag,s.title()[6:],'|',' '.join(s.menu()).replace('1 CURSOR 2 POINT 3 ENDENT 4 CENTER 5 INTRSC 6 ALONGL 7 POLAR 8 DELTA 9 KEY-IN','POS'),'|',s.prompt())
PAGE=dict(dim=473,tol=489,text=505,lead=521)
FIELD=dict(aspect=(485,250),spacing=(485,269),height=(485,332),slant=(485,350),angle=(485,369),fill=(308,390),underline=(568,390),font=(578,313),dheight=(485,455),dslant=(485,474),dfont=(578,437),dfill=(308,513),
  UL=(568,331),UC=(618,331),UR=(668,331),CL=(568,348),CC=(618,348),CR=(668,348),LL=(568,364),LC=(618,364),LR=(668,364))
def detail(s,page,shots=None,**k):
    """the Set Detail Attributes dialog: detail(s,'text',height=5,font='BOLD',UC=1). Values are typed, names of a list are picked, 1 clicks a box"""
    s.go('39'); time.sleep(.5); s.dlg(742,PAGE[page])
    for n,v in k.items():
        x,y=FIELD[n]; s.dlg(x,y)
        if n in('font','dfont'): time.sleep(.3); s.dlg(485,y+16*(1+('BOX','BOLD').index(v)))
        elif n in('aspect','spacing','height','slant','angle','dheight','dslant'):
            s.key('End'); [s.key('BackSpace') for _ in range(12)]; s.type(str(v))
    if shots: time.sleep(.2); shots()
    s.dlg(812,257); time.sleep(.3); s.home()
def note(s,text,at):
    s.go('321')
    *a,z=text.split('\n'); s.t(*a); s.type(z); s.f('6'); time.sleep(.2); s.xyz(at); s.home()
LIST=dict(units=(666,304),round=(666,341),tol=(1697-1030,302),wit=(657,324),arrow=(657,397))
def choose(s,page,name,i,sh=None):
    """sets one list of the Set Detail Attributes dialog to its i-th entry (the names are in SETDIMS.DLG)"""
    s.go('39'); time.sleep(.5); s.dlg(742,PAGE[page]); x,y=LIST[name]; s.dlg(x,y); time.sleep(.3); s.dlg(x-90,y+16*(i+1)); time.sleep(.2)
    if sh: sh()
    s.dlg(812,257); time.sleep(.3); s.home()
