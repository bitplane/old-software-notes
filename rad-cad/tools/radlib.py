"""radlib.py - works Rad CAD in DOSBox-X on the hidden display :391 with visible mouse movement, and reads the letters on its screen"""
import base64,ctypes,math,os,random,sys,time,zlib
import numpy as np
from PIL import Image
D=os.path.expanduser('~/tmp/rad-cad-learn')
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
        _d=X.XOpenDisplay(b':391')
        if not _d: raise SystemExit('display :391 is not there; start the PC first (up)')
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
class Hand:
    """the mouse and keyboard, moving at a person's speed. Positions are pixels of the program's own 640x480 screen"""
    def __init__(s,speed=1.0,seed=5):
        s.speed=speed; s.r=random.Random(seed); s.x,s.y=320,240
        try: s.x,s.y=map(float,open(D+'/pos.txt').read().split())
        except (OSError,ValueError): pass
    def close(s): open(D+'/pos.txt','w').write(f'{s.x} {s.y}')
    def put(s,x,y): T.XTestFakeMotionEvent(dpy(),-1,round(x*2)+1,round(y*VS[0])+1,0); X.XFlush(dpy()); s.x,s.y=x,y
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
class Rad(Hand):
    H=480      # height of the screen: 480 in VGA, 350 in EGA, 200 in CGA
import json
FF=D+'/font8.json'      # the letter shapes of the 8x8 screen font, learned from words on the program's own menus (learn)
try: F8={int(k):v for k,v in json.load(open(FF)).items()}
except OSError: F8={}
def cells(im,box):
    """for each colour in the box: the 8x8 cell that starts at each pixel, as one number"""
    a=np.asarray(im.crop(box)).astype(np.uint32); p=a[...,0]<<16|a[...,1]<<8|a[...,2]
    for col in np.unique(p):
        m=(p==col).astype(np.uint64); h,w=m.shape; row=np.zeros((h,w-7),np.uint64); k=np.zeros((h-7,w-7),np.uint64)
        for i in range(8): row|=m[:,i:w-7+i]<<np.uint64(7-i)
        for r in range(8): k|=row[r:h-7+r]<<np.uint64(8*(7-r))
        yield '%06x'%int(col),k
def learn(im,text,x,y,col):
    for c,k in cells(im,(x,y,x+8*len(text)+8,y+9)):
        if c==col:
            for i,t in enumerate(text):
                if t!=' ': F8[int(k[0,8*i])]=t
    json.dump(F8,open(FF,'w'))
def words(im=None,box=(0,0,640,480)):
    """pieces of text on the screen: [(text,x,y)]"""
    im=im or grab(); F8.update({k|0x8080<<48:v for k,v in list(F8.items())})      # the letter Y is 9 pixels wide
    K=np.array(sorted(F8),np.uint64); L={}; out=[]
    for col,k in cells(im,box):
        for y,x in np.argwhere(np.isin(k,K)): L.setdefault((box[1]+int(y),col),[]).append((box[0]+int(x),F8[int(k[y,x])]))
    for (y,_),cs in L.items():
        cs.sort()
        while cs:
            run=[cs[0]]
            for c in cs[1:]:
                if c[0]-run[-1][0] in(8,16): run.append(c)
            t='';lx=run[0][0]-8
            for q,c in run: t+=' '*((q-lx)//8-1)+c; lx=q
            cs=[c for c in cs if c not in run]
            if len(t)>1 or t.isdigit(): out.append((t,run[0][0],y))
    return sorted(out,key=lambda t:(t[2],t[1]))
MENU=dict(Create=47,Erase=123,Objects=203,File=287,Misc=367,Exit=447)
class Rad(Hand):
    H=480      # height of the screen: 480 in VGA, 350 in EGA, 200 in CGA
    def pick(s,what,box=(0,16,640,480),b=1,limit=6):
        t0=time.time()
        while time.time()-t0<limit:
            w=[t for t in words(None,box) if t[0].startswith(what)]
            w=[t for t in w if t[0]==what] or w
            if w: t,x,y=w[-1]; s.click(x+min(len(t),8)*4,y+4,b); return x,y
            time.sleep(.1)
            if time.time()-t0>.6: s.move(s.x+110 if s.x<500 else s.x-110,s.y+90)      # the arrow hides what's under it
        raise Problem(f'cannot see {what!r}: {words(None,box)}')
    def menu(s,name,*items):
        s.shut()
        for go in range(3):
            s.click(MENU[name],8); t0=time.time()
            while time.time()-t0<2:
                time.sleep(.15)
                if s.isopen() or name=='Exit': break
            if s.isopen() or name=='Exit': break
        for i in items: s.pick(i); time.sleep(.25)
    def isopen(s): return any(w[0].split()[0] in('Help','Done') for w in words(None,(0,18,640,200)) if w[0].strip())
    def shut(s):
        """closes an open menu with a click on the empty drawing"""
        time.sleep(.2)
        for i in range(4):
            if not s.isopen(): return
            s.click(620,s.H-40); time.sleep(.3)
    def prompt(s): return ' '.join(w[0] for w in words(None,(0,s.H-20,530,s.H)))
    def pts(s,*P,wait=.25):
        """left clicks at these places"""
        for x,y in P: s.click(x,y); time.sleep(wait/s.speed)
    def xy(s):
        """the position the program shows at the bottom right, or None"""
        for t,x,y in words(None,(530,s.H-20,640,s.H)):
            n=[int(''.join(c for c in q if c.isdigit())) for q in t.replace('O','0').replace('X','').split('Y') if any(c.isdigit() for c in q)]
            if len(n)==2: return tuple(n)
    def to(s,x,y):
        """moves there and corrects until the program itself shows this position (in some commands the pointer slips a little)"""
        s.move(x,y); time.sleep(.12)
        ax,ay=x,y
        for go in range(12):
            p=s.xy()
            if p==(x,y): return
            if p is None: time.sleep(.1); continue
            ax+=x-p[0]; ay+=y-p[1]; s.put(ax,ay); time.sleep(.15)
        raise Problem(f'cannot reach {x},{y}: {s.xy()}')
    def at(s,*P):
        """left clicks at exactly these places"""
        for x,y in P: s.to(x,y); s.pause(); s.press(); time.sleep(.12+.2/s.speed)
    def film(s,secs=3,box=None,keep=0):
        """watches the drawing for some seconds: [(time, number of lit pixels)] whenever the picture changes; keep saves so many pictures"""
        t0=time.time(); last=None; out=[]; pics=[]; n=0
        while time.time()-t0<secs:
            im=grab().crop(box or (0,17,640,s.H-25)); b=im.tobytes(); n+=1
            if b!=last: out.append((round(time.time()-t0,3),int((np.asarray(im).sum(2)>0).sum()))); last=b; pics.append(im)
        s.looks=n
        for i,im in enumerate(pics[:keep]): im.save(f'{D}/shots/film{i}.png')
        return out
    def save(s,name):
        s.menu('File','Save'); time.sleep(.3); s.pick('enter new'); time.sleep(.3); s.type(name); s.key('Return'); time.sleep(.6)
        for i in range(40):
            if s.isopen(): break
            time.sleep(.2)
        s.shut()
    def clear(s):
        s.menu('Erase','Erase ALL &'); time.sleep(.4)
        if 'NO OB' in s.prompt(): return s.shut()
        s.pick('YES'); time.sleep(.5); s.shut()
    def load(s,name,how='Overwrite'):
        s.menu('File','Load'); time.sleep(.3); s.move(600,s.H-40); time.sleep(.4)
        w=words(None,(0,16,640,s.H-20))
        if any(t[0].upper().startswith('OVERWRITE') for t in w): s.pick(how if any(t[0].startswith(how) for t in w) else how.upper()); time.sleep(.4)
        s.pick('enter new'); time.sleep(.3); s.type(name.lower()); s.key('Return'); time.sleep(.8); s.shut()
    def see(s,what,limit=20):
        t0=time.time()
        while time.time()-t0<limit:
            if any(what in w[0] for w in words()): return True
            time.sleep(.2)
        raise Problem('never saw '+what)
    def start(s,mode='v'):
        """from the title page to the empty drawing, with mouse coordinates on"""
        s.key('Return'); time.sleep(1.5); s.key(mode); time.sleep(.6); s.key('Return'); time.sleep(3); s.click(322,262); time.sleep(.8)
        s.menu('Misc','Mouse'); time.sleep(.4); s.pick('Show Mouse'); time.sleep(.4); s.shut()
    def cycles(s,secs=5,box=None):
        """how many times a second the animation goes there and back, from the picture's own repetition"""
        f=s.film(secs,box); n=[v for _,v in f]; hi,lo=max(n),min(n); mid=(hi+lo)/2; ups=[t for (t,v),(_,u) in zip(f[1:],f) if v>mid>=u]; return round((len(ups)-1)/(ups[-1]-ups[0]),2) if len(ups)>1 else 0, len(f), s.looks
    # --- drawing at exact places ---
    def begin(s,menu,what,sub=None):
        s.menu(menu,what); time.sleep(.3)
        if sub: s.pick(sub); time.sleep(.3)
    def waitdone(s,words_=('omput','reat','otat','enerat'),limit=60):
        t0=time.time(); time.sleep(.3)
        while time.time()-t0<limit:
            if s.isopen(): return
            time.sleep(.2)
    def finish(s): s.rclick(); time.sleep(.4); s.shut()
    def lines(s,*P): s.begin('Create','Line'); s.at(*P); s.finish()
    def poly(s,kind,*P): s.begin('Create','Polygon',kind); s.at(*P); s.finish()
    def circle(s,row,c,r,final=None):
        s.begin('Create','Circle'); s.circrow(row); time.sleep(.4); s.at(c); s.still(.6); s.move(c[0]+r,c[1]+3); s.still(.6); print('ring',s.ring(c)); s.press(); time.sleep(.6); s.at(final or c); time.sleep(.4); s.finish()      # while the size is set, the program shows no position, and the ring only follows if the pointer is a little above or below the centre
    def circrow(s,row): s.click(100,98+8*row); 
    def box(s,what,c,corner,final=None): s.begin('Create',what); s.at(c,corner,final or c); time.sleep(.3); s.finish()
    def points(s,how,*P): s.begin('Create','Points',how); s.at(*P); s.finish()
    def move(s,x,y,*a,**k): Hand.move(s,x,y,*a,**k)
    def shift(s,frm,to): s.begin('Objects','Move'); s.at(frm); time.sleep(.3); s.at(to); time.sleep(.4); s.finish()
    def copy(s,frm,*to):
        s.begin('Objects','Copy')
        for t in to: s.at(frm); time.sleep(.3); s.at(t); time.sleep(.4)
        s.finish()
    def scale(s,how,frm,corner):
        s.begin('Objects','Scale',how); s.at(frm); time.sleep(.4)
        if how=='Uniform':       # the program sets the height itself
            for i in range(10):
                s.move(corner[0]+(i%2),corner[1]+i%3); time.sleep(.2); p=s.xy()
                if p and p[0]==corner[0]: break
            print('uniform corner',p); s.press()
        else: s.at(corner)
        time.sleep(.4); s.finish()
    def turn(s,axis,frm,centre,angle):
        s.begin('Objects','Rotate'); s.at(frm); time.sleep(.4); s.click(195,41+8*'XYZ'.index(axis)); time.sleep(.5); s.at(centre); time.sleep(.3); s.type(str(angle)); s.key('Return'); s.move(620,s.H-40); s.waitdone(); s.shut()
    def spin(s,frm,a,b,row):
        """row 0 to 7: 10 18 20 24 30 36 72 90 degrees"""
        s.begin('Objects','3-D'); s.at(frm); time.sleep(.4); s.at(a,b); time.sleep(.3); s.click(195,65+8*row); s.move(620,s.H-40); s.waitdone(); m=s.prompt(); s.shut(); return m
    def erase(s,at): s.begin('Erase','Erase Objects'); s.at(at); time.sleep(.3); s.press(); time.sleep(.4); s.finish()
    def undo(s,*P): s.begin('Objects','Undo'); s.at(*P); s.finish()
    def cleanup(s,what='UNDO'): s.menu('Objects','Cleanup'); time.sleep(.3); s.click(234,{'UNDO':50,'ERASE':58,'BOTH':66}[what]); time.sleep(.5); m=s.prompt(); s.shut(); return m
    def animate(s,secs=5):
        s.menu('Objects','Animate'); time.sleep(.4); s.move(620,s.H-40); r=s.cycles(secs)
        for i in range(30):
            s.press(); time.sleep(.3)
            if s.isopen(): break
        s.shut(); return r,i+1
    def still(s,rest=.3,limit=15):
        """waits until the picture stops changing"""
        t0=since=time.time(); last=None
        while time.time()-t0<limit:
            b=grab().tobytes()
            if b!=last: last=b; since=time.time()
            elif time.time()-since>=rest: return
            time.sleep(.05)
    def ring(s,c):
        """the radius of a ring around c, measured to the left on the screen"""
        a=np.asarray(grab()).sum(2)[c[1]-1:c[1]+2,1:c[0]-1].max(0); x=np.argwhere(a>0); return c[0]-1-int(x.max()) if len(x) else None
