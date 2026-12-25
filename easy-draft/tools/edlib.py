"""edlib.py - works Easy Draft in DOSBox-X on the hidden display :471 with visible mouse movement, and reads the letters on its screen"""
import base64,ctypes,math,os,random,sys,time,zlib
import numpy as np
from PIL import Image
D=os.path.expanduser('~/tmp/easy-draft-learn')
class XImage(ctypes.Structure): _fields_=[(n,ctypes.c_int) for n in('width','height','xoffset','format')]+[('data',ctypes.POINTER(ctypes.c_char))]+[(n,ctypes.c_int) for n in('byte_order','bitmap_unit','bitmap_bit_order','bitmap_pad','depth','bytes_per_line','bits_per_pixel')]
X=ctypes.CDLL('libX11.so.6'); T=ctypes.CDLL('libXtst.so.6'); P=ctypes.c_void_p
X.XOpenDisplay.restype=P; X.XDefaultRootWindow.restype=ctypes.c_ulong; X.XDefaultRootWindow.argtypes=[P]
X.XGetImage.restype=ctypes.POINTER(XImage); X.XGetImage.argtypes=[P,ctypes.c_ulong,ctypes.c_int,ctypes.c_int,ctypes.c_uint,ctypes.c_uint,ctypes.c_ulong,ctypes.c_int]
X.XDestroyImage.argtypes=[ctypes.POINTER(XImage)]; X.XFlush.argtypes=[P]; X.XStringToKeysym.restype=ctypes.c_ulong; X.XKeysymToKeycode.argtypes=[P,ctypes.c_ulong]; X.XKeysymToKeycode.restype=ctypes.c_ubyte
T.XTestFakeMotionEvent.argtypes=[P,ctypes.c_int,ctypes.c_int,ctypes.c_int,ctypes.c_ulong]; T.XTestFakeButtonEvent.argtypes=[P,ctypes.c_uint,ctypes.c_int,ctypes.c_ulong]; T.XTestFakeKeyEvent.argtypes=[P,ctypes.c_uint,ctypes.c_int,ctypes.c_ulong]
_d=None
def dpy():
    global _d
    if _d is None:
        _d=X.XOpenDisplay(b':471')
        if not _d: raise SystemExit('display :471 is not there; start the PC first (up)')
    return _d
VS=[2]      # screen rows for each row of the program: 2, or 4 in CGA
def grab(w=640,h=480):
    """the picture, one image pixel for each pixel of the program"""
    d=dpy(); i=X.XGetImage(d,X.XDefaultRootWindow(d),0,0,2*w,2*h,0xffffffff,2); c=i.contents
    im=Image.frombuffer('RGB',(c.width,c.height),ctypes.string_at(c.data,c.bytes_per_line*c.height),'raw','BGRX',c.bytes_per_line,1); X.XDestroyImage(i)
    return im.crop((0,0,2*w,2*h)).resize((w,2*h//VS[0]),0)
SHIFTED=dict(zip('~!@#$%^&*()_+{}|:"<>?',"`1234567890-=[]\\;',./"))
NAMES={' ':'space','`':'grave','-':'minus','=':'equal','[':'bracketleft',']':'bracketright','\\':'backslash',';':'semicolon',"'":'apostrophe',',':'comma','.':'period','/':'slash','\n':'Return','\b':'BackSpace'}
def code(name): return X.XKeysymToKeycode(dpy(),X.XStringToKeysym(NAMES.get(name,name).encode()))
class Problem(Exception): pass
FONT=open(D+'/font.b85').read()      # the letter shapes of the PC's 8x16 screen font, for reading the screen. Made by showing all 256 characters in the emulator and photographing them
_F=None
def chars(im=None,box=(0,0,640,470)):
    """every letter of the program's own lettering in the box, in any colour: [(y,x,letter,colour)]"""
    global _F
    if _F is None: q=zlib.decompress(base64.b85decode(FONT)); _F={(int.from_bytes(q[i*16:i*16+8],'big'),int.from_bytes(q[i*16+8:i*16+16],'big')):chr(33+i) for i in range(94)}
    a=np.asarray((im or grab()).crop(box)).astype(np.uint32); p=a[...,0]<<16|a[...,1]<<8|a[...,2]; out=[]; K=np.array(sorted({k[0] for k in _F}),np.uint64)
    for col in np.unique(p):
        m=(p==col).astype(np.uint64); h,w=m.shape; row=np.zeros((h,w-7),np.uint64)
        for i in range(8): row|=m[:,i:w-7+i]<<np.uint64(7-i)
        k=np.zeros((h-7,w-7),np.uint64)
        for r in range(8): k|=row[r:h-7+r]<<np.uint64(8*(7-r))
        for y,x in np.argwhere(np.isin(k[:-8],K)):
            c=_F.get((int(k[y,x]),int(k[y+8,x])))
            if c: out.append((box[1]+int(y),box[0]+int(x),c,'%06x'%int(col)))
    return sorted(out)
def words(im=None,box=(0,0,640,470)):
    """the same as pieces of text: [(text,x,y)], x,y the top left of the first letter; two spaces or more divide pieces"""
    L={}; out=[]
    for y,x,c,_ in chars(im,box): L.setdefault(y,[]).append((x,c))
    for y,cs in L.items():
        while cs:
            run=[cs[0]]
            for c in cs[1:]:
                if c[0]-run[-1][0] in(8,16): run.append(c)
            t='';lx=run[0][0]-8
            for q,c in run: t+=' '*((q-lx)//8-1)+c; lx=q
            cs=[c for c in cs if c not in run]
            if any(c.isalnum() for c in t): out.append((t.strip('_ '),run[0][0],y))
    return sorted(out,key=lambda t:(t[2],t[1]))
def text(im=None,box=(0,0,640,470)):
    """the same as whole lines"""
    L={}
    for t,x,y in words(im,box): L.setdefault(y,[]).append(t)
    return ['  '.join(L[y]) for y in sorted(L)]
class Hand:
    """the mouse and keyboard, moving at a person's speed. Positions are pixels of the program's own 640x480 screen"""
    def __init__(s,speed=1.0,seed=5):
        s.speed=speed; s.r=random.Random(seed); s.x,s.y=320,240
        try: s.x,s.y=map(float,open(D+'/pos.txt').read().split())
        except (OSError,ValueError): pass
    def close(s): open(D+'/pos.txt','w').write(f'{s.x} {s.y}')
    def put(s,x,y): T.XTestFakeMotionEvent(dpy(),-1,round(x*2)+1,round(y*VS[0])+1,0); X.XFlush(dpy()); s.x,s.y=x,y
    def sync(s):
        """looks where the pointer really is: the program sometimes moves it by itself"""
        im=grab(); p=arrow(im) or cross(im)
        if p and math.hypot(p[0]-s.x,p[1]-s.y)>3: s.x,s.y=p
        return p
    def move(s,x,y,pace=1.0,curve=1.0):
        x0,y0=s.x,s.y; d=math.hypot(x-x0,y-y0)
        if d<.3: return s.put(x,y)
        t=(.16+.16*math.log2(1+d/14))/s.speed/pace; n=max(3,int(t/.0165)); bend=s.r.uniform(-.07,.07)*d*curve; nx,ny=-(y-y0)/d,(x-x0)/d; t0=time.time(); pk=s.r.uniform(.9,1.15)
        for i in range(1,n+1):
            u=(i/n)**pk; e=u*u*u*(10-15*u+6*u*u); b=math.sin(math.pi*e)*bend; s.put(x0+(x-x0)*e+nx*b,y0+(y-y0)*e+ny*b)
            w=t0+t*i/n-time.time()
            if w>0: time.sleep(w)
        s.put(x,y)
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
        s.raw(k,1); time.sleep(.06); s.raw(k,0); time.sleep(.05)
        for i in m: s.raw(i,0); time.sleep(.04)
    def type(s,t):
        for c in t:
            if c in SHIFTED: s.key('Shift_L+'+NAMES.get(SHIFTED[c],SHIFTED[c]))
            elif c.isupper(): s.key('Shift_L+'+c.lower())
            else: s.key(NAMES.get(c,c))
            time.sleep(s.r.uniform(.02,.09)/s.speed)
def awake(on):
    """wakes the PC, or freezes it so that it uses no processor"""
    p=open(D+'/pids').read().split()
    if len(p)>1: os.kill(int(p[1]),18 if on else 19); time.sleep(.1)
import json
GF=D+'/glyphs.json'      # the shapes of the letters on the program's own screen, learned from its messages
try: G=json.load(open(GF))
except OSError: G={}
def cell(im,col,row,w=8):
    """one letter place, 8 (graphics) or 9 (text screens) by 16, as a text of bits"""
    a=np.asarray(im.crop((col*w,row*16,col*w+8,row*16+16))).reshape(128,3); u,n=np.unique(a,axis=0,return_counts=True); bg=u[n.argmax()]; m=(a!=bg).any(1); return ''.join('%02x'%int(''.join('1' if v else '0' for v in m[k:k+8]),2) for k in range(0,128,8))
def shot_all(): return grab(720)
def line(row,im=None,c0=0,c1=80,w=8):
    im=im or grab(720); t=''
    for c in range(c0,c1):
        g=cell(im,c,row,w); t+=' ' if g=='0'*32 else G.get(g,'~')
    return t.rstrip()
def learn(row,col,text,im=None,w=8):
    im=im or grab(720)
    for i,t in enumerate(text):
        if t!=' ': G[cell(im,col+i,row,w)]=t
    json.dump(G,open(GF,'w'))
def say(rows=30,im=None):
    """all the lines on the screen, drawing or text screen, whichever reads better"""
    im=im or grab(720); w=9 if im.getpixel((700,390))==(170,85,0) else 8      # the menus and the help are text screens, wider than the drawing
    return [(r,t) for r in range(rows if w==8 else 25) for t in [line(r,im,w=w)] if t.strip()]
class Easy(Hand):
    def tap(s,b=1,hold=.25): s.button(b,1); time.sleep(hold); s.button(b,0); time.sleep(.3)
    def opt(s,im=None): return line(0,im,59).strip()
    def start(s):
        s.type('edraft'); s.key('Return'); t0=time.time()
        while time.time()-t0<40:
            time.sleep(.5)
            if line(0).startswith('X POS'): return
        raise Problem('did not start')
    OPT=['CHANGE COLOR','CIRCLE FUNTIONS','CONNECTED (TOGGLE)','DISK FUNCTIONS','DISTANCE (TOGGLE)','ERASE','HELP','NEW DRAWING','NO PAINT (TOGGLE)','OBJECT FUNCTIONS','PAINT','PAN','PRINT','QUIT','ROTATE','SETTINGS','STRAIGHT (TOGGLE)','TEXT','UNDO LAST STEP','WALLS / BOARDS','ZOOM IN','ZOOM OUT']
    def scroll(s,i,step=12,wait=.2): s.move(s.x,i*step+6); time.sleep(wait)
    def option(s,name):
        """right button for the options list, then the mouse up or down to the name, then the left button"""
        s.ready(); s.tap(3); i=[k for k,o in enumerate(s.OPT) if o.startswith(name)][0]
        for go in range(4):
            s.move(s.x,i*12+[2,8,4,9][go]); time.sleep(.25); o=s.opt()
            if o==s.OPT[i]: break
        else: raise Problem(f'wanted {name}, got {o!r}')
        s.tap(); time.sleep(.3)
    def lit(s,im=None):
        """in a menu: the row with the blue bar, and its words"""
        im=im or grab(720); a=np.asarray(im)
        for r in range(25):
            b=(a[r*16+1]==(0,0,170)).all(1)
            if b.sum()>30: x=int(b.argmax()); return r,line(r,im,x//9,(x+int(b.sum()))//9,9).strip()
        return None,''
    def items(s,im=None):
        """in a menu: every row of the box"""
        im=im or grab(720); r,_=s.lit(im); a=np.asarray(im); 
        if r is None: return []
        b=(a[r*16+1]==(0,0,170)).all(1); x=int(b.argmax()); w=int(b.sum()); out=[]
        for q in range(25):
            if tuple(a[q*16+1,x+2]) in((0,0,170),(170,170,170)): out.append((q,line(q,im,x//9,(x+w)//9,9).strip()))
        return out
    def choose(s,name,wait=.3,press=True):
        """moves the mouse up or down until the blue bar is on the item, then the left button"""
        L=s.items(); w=[r for r,t in L if t==name] or [r for r,t in L if t.startswith(name)] or [r for r,t in L if name in t]
        if not w: raise Problem(f'no {name!r} in {L}')
        lo=L[0][0]; y=s.y
        for go in range(60):
            r,_=s.lit()
            if r==w[0]: break
            d=(w[0]-r); y=s.y+d*(8 if go<8 else 3)
            if y<0 or y>479: y=min(max(y,1),478); 
            s.move(s.x,y); time.sleep(.15)
        else: raise Problem(f'bar does not reach {name}: {s.lit()}')
        s.last=(s.y,r,L)
        if press: s.tap(); time.sleep(wait)
    def ready(s,limit=25):
        """waits for the drawing screen"""
        t0=time.time()
        while time.time()-t0<limit:
            if line(0,None,0,5) in('X POS','FROM'): time.sleep(.3); return
            time.sleep(.2)
        raise Problem(f'no drawing screen: {say()}')
    def asks(s,limit=10):
        """waits for a menu or a question"""
        t0=time.time()
        while time.time()-t0<limit:
            if s.items(): time.sleep(.2); return s.items()
            time.sleep(.2)
        raise Problem(f'no menu: {say()}')
    def pos(s,im=None):
        """what the program shows as X and Y, in inches"""
        import re
        n=re.findall(r"(-?) ?(\d+)' ?(-?\d+) IN\. ?(-?\d+)/8",line(0,im,0,56)); return tuple((int(f)*12+int(i)+int(e)/8) for g,f,i,e in n) or line(0,im)
    def at(s,*P,b=1):
        for x,y in P: s.move(x,y); time.sleep(.25/s.speed+.12); s.tap(b)
    def save(s,name=None):
        """name: a new name; without it the old name is kept"""
        s.option('DISK'); s.asks(); s.choose('SAVE DRAWING'); t0=time.time(); time.sleep(.5)
        while time.time()-t0<8:
            L=' '.join(t for _,t in say())
            if 'DRAWING NAME' in L: s.type(name); s.key('Return'); time.sleep(.6)
            elif 'Y/N' in L: s.key('y' if name else 'n'); time.sleep(.5)
            elif 'X POS' in L or 'FROM' in L: break
            time.sleep(.2)
        s.ready()
    def new(s):
        s.ready()
        if s.pen()=='PEN ON': s.tap(); time.sleep(.3)
        s.option('NEW'); time.sleep(1); s.ready()
    def segs(s,im=None):
        """the straight level and upright lines on the drawing, below the three lines of text: [(colour,x1,y1,x2,y2)]"""
        a=np.asarray(im or grab()).astype(int)[48:]; p=a[...,0]<<16|a[...,1]<<8|a[...,2]; out=[]
        for c in np.unique(p):
            if not c: continue
            m=p==c
            for M,f in((m,0),(m.T,1)):
                for r in np.flatnonzero(M.sum(1)>8):
                    x=np.flatnonzero(np.diff(np.r_[0,M[r],0])); 
                    for u,v in zip(x[::2],x[1::2]):
                        if v-u>8: out.append(('%06x'%c,)+((int(u),int(r)+48,int(v)-1,int(r)+48) if not f else (int(r),int(u)+48,int(r),int(v)+47)))
        return out
    def box(s,im=None):
        """for each colour below the text lines: the box around it and how many dots"""
        a=np.asarray(im or grab()).astype(int)[48:]; p=a[...,0]<<16|a[...,1]<<8|a[...,2]; out={}
        for c in np.unique(p):
            if c:
                y,x=np.nonzero(p==c); out['%06x'%c]=(int(x.min()),int(y.min())+48,int(x.max()),int(y.max())+48,len(x))
        return out
    def find(s,name):
        """an entry in a list that may have several pages, each with MORE... at its end"""
        for page in range(9):
            L=[t for _,t in s.asks()]
            if name in L: s.choose(name); return
            if not any(t.startswith('MORE') for t in L): break
            s.choose('MORE'); time.sleep(.8)
        raise Problem(f'no {name} in {L}')
    def load(s,name): s.option('DISK'); s.asks(); s.choose('LOAD DRAWING'); time.sleep(1); s.find(name); time.sleep(1); s.ready()
    def ask(s,text,limit=8):
        """waits until some line of the screen has this text"""
        t0=time.time()
        while time.time()-t0<limit:
            if any(text in t for _,t in say()): return
            time.sleep(.2)
        raise Problem(f'never asked {text!r}: {say()}')
    def color(s,n):
        """1 to 15 solid, 16 to 30 dotted; the mouse up and down goes through them"""
        s.option('CHANGE'); s.dial('COLOR = %d'%n if n<16 else 'COLOR = %d  DOTTED'%(n-15),lambda:line(0,None,0,24).strip(),n*8+4)
    def dial(s,want,read,y,step=2):
        """moves the mouse up or down until the program shows this value, then the left button"""
        import itertools
        for d in itertools.chain([0],*[(k,-k) for k in range(step,480,step)]):
            if 0<=y+d<480:
                s.move(s.x,y+d); time.sleep(.12)
                if read()==want: s.tap(); time.sleep(.2); return
        raise Problem(f'cannot set {want}')
    def circ(s,n): s.option('CIRCLE'); s.ask('MARK CIRCLE'); s.key(str(n)); time.sleep(.3)
    def text(s,t,height=12,angle=0,mark=None):
        """writes from the last marked point, or marks one first"""
        if mark: s.at(mark,mark)
        s.option('TEXT'); s.ask('HEIGHT'); s.type(str(height)); s.key('Return'); s.ask('DEGREES'); s.type(str(angle)); s.key('Return'); time.sleep(.5)
        for c in t: s.type(c); time.sleep(.35)
        s.key('Return'); time.sleep(.8); s.ready()
    def paint(s,n,at):
        s.option('PAINT'); s.dial('COLOR = %d'%n,lambda:line(0,None,0,24).strip(),n*8+4); s.ask('PAINTED'); s.move(*at); time.sleep(.3); s.tap(hold=.12); time.sleep(.8)
    def pen(s): return line(2,None,0,9).strip()
    def objf(s,what): s.option('OBJECT'); s.asks(); s.choose(what); time.sleep(.8)
    def view(s):
        s.ready(); s.move(20,470); time.sleep(.3); return s.segs()[:-1]
    def zoomspeed(s,n,way):
        s.option('SETT'); s.asks(); s.choose('CHANGE ZOOM'); s.ask('SPEED'); s.key(str(n)); s.ask('ZOOM OUT'); s.key(str(way)); time.sleep(1)
    def setting(s,w): s.option('SETT'); s.asks(); s.choose(w); time.sleep(1); s.ready()
    def ref(s,name):
        """a clean picture of the drawing area without the pointer"""
        s.ready(); s.move(636,476); time.sleep(.4); im=grab(); im.save(f'{D}/shots/ref-{name}.png'); return im
    def done(s,name): s.save(name); s.ref(name)
