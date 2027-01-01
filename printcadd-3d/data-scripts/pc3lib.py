"""pc3lib.py - works PrintCADD 3-D in DOSBox-X on the hidden display :431 with visible mouse movement, and reads the letters on its screen"""
import base64,ctypes,math,os,random,sys,time,zlib
import numpy as np
from PIL import Image
D=os.path.expanduser('~/work/printcadd-3d')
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
        _d=X.XOpenDisplay(b':548')
        if not _d: raise SystemExit('display :548 is not there; start the PC first (up)')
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
def chars(im=None,box=(0,0,640,480)):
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
def words(im=None,box=(0,0,640,480)):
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
def text(im=None,box=(0,0,640,480)):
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

def show(im=None):
    for l in text(im): print('|',l)
    print('---')
T.XTestFakeRelativeMotionEvent.argtypes=[P,ctypes.c_int,ctypes.c_int,ctypes.c_ulong]
class PC(Hand):
    def k(s,keys,wait=.35):
        for k in keys.split(): s.key(k); time.sleep(wait)
import json
try: F8={int(k):v for k,v in json.load(open(D+'/font8.json')).items()}
except OSError: F8={}
F8={k:v for k,v in F8.items() if k not in (0,2**64-1)}
def grid(im=None):
    """all 60 lines of 80 cells, by the 8x8 letters, in any colour; unknown shapes show as ~"""
    a=np.asarray(im or grab()).astype(np.uint32); p=a[...,0]<<16|a[...,1]<<8|a[...,2]; L=[]
    for r in range(p.shape[0]//8):
        t=''
        for c in range(80):
            q=p[r*8:r*8+8,c*8:c*8+8]; cs=np.unique(q); ch=' ' if len(cs)==1 else '~'
            for col in cs:
                g=F8.get(int.from_bytes(np.packbits(q==col,axis=1)[:,0].tobytes(),'big'))
                if g: ch=g; break
            t+=' ' if len(cs)==1 else ch
        L.append(t.rstrip())
    return L
def strip(r):
    d=dpy(); i=X.XGetImage(d,X.XDefaultRootWindow(d),0,r*16,1280,16,0xffffffff,2); c=i.contents
    im=Image.frombuffer('RGB',(c.width,c.height),ctypes.string_at(c.data,c.bytes_per_line*c.height),'raw','BGRX',c.bytes_per_line,1); X.XDestroyImage(i); return im.resize((640,8),0)
def top(im=None,r=0): return grid(im.crop((0,r*8,640,r*8+8)) if im else strip(r))[0]
def learn(im,text,r,c,save=True):
    a=np.asarray(im).astype(np.uint32); p=a[...,0]<<16|a[...,1]<<8|a[...,2]; bg=int(p[r*8,c*8-4]) if c else int(p[r*8,(c+len(text))*8+4]); N={}
    for i,t in enumerate(text):
        if t!=' ':
            q=p[r*8:r*8+8,(c+i)*8:(c+i)*8+8]; k=int.from_bytes(np.packbits(q!=bg,axis=1)[:,0].tobytes(),'big')
            if F8.get(k,t)!=t: print('CONFLICT',repr(t),F8[k],'nothing learned'); return
            if k and k!=2**64-1: N[k]=t; N[k^(2**64-1)]=t
    F8.update(N)
    if save: json.dump(F8,open(D+'/font8.json','w'))
def show(im=None,a=0,b=60):
    for r,l in enumerate(grid(im)):
        l=''.join(l)
        if a<=r<b and l.strip(' ~'): print(f'{r:2}|{l}')
    print('---')
def high(im=None,a=0,b=60):
    """the highlighted item: its text, row and first column"""
    im=im or grab(); A=np.asarray(im); y=(A[...,0]>200)&(A[...,1]>200)&(A[...,2]<120); L=grid(im)
    for r in range(a,b):
        c=[i for i in range(80) if y[r*8:r*8+8,i*8:i*8+8].mean()>.3]
        if len(c)>1: return L[r].ljust(80)[c[0]:c[-1]+1].strip(' ~'),r,c[0]
    return None,None,None
def list_to(s,want,n=60,down='Down',a=1):
    for i in range(n):
        t,r,c=high(None,a)
        if t is not None and t==want: return
        s.key(down); time.sleep(.12)
    raise Problem(f'{want!r} is not in the list, last {t!r}')
def pick(s,want,wait=.6,**k): list_to(s,want,**k); s.key('Return'); time.sleep(wait)
PC.list_to=list_to; PC.pick=pick
def cur(im=None):
    a=np.asarray(im or grab()).sum(2)>100; a=a.copy(); a[:9]=0; c=a.sum(0); r=a.sum(1); return int(c.argmax()),int(r.argmax()),int(c.max()),int(r.max())

def start(s):
    """through the two title pages to the File menu"""
    for i in range(120):
        g=grid(); 
        if any('Press any key' in l or 'Press Any Key' in l for l in g): s.key('Return'); time.sleep(.8)
        elif 'File    Edit' in g[0]: return
        else: time.sleep(.5)
    raise Problem('the program did not start')
def quit(s,save=True):
    """from the main menu"""
    s.k('Alt_L+f q',.7); s.k('Right Return',1)
    if 'Save Current' in grid()[0]: s.k('Return' if save else 'Right Return',1)
    time.sleep(1.5)
def rel(s,dx,dy):
    n=max(1,math.ceil(max(abs(dx),abs(dy))/60)); a=b=0
    for i in range(1,n+1):
        p,q=round(dx*i/n),round(dy*i/n); T.XTestFakeRelativeMotionEvent(dpy(),p-a,q-b,0); X.XFlush(dpy()); a,b=p,q; time.sleep(.03)
PC.start=start; PC.quit=quit; PC.rel=rel

_key=PC.key
def wait(s,*texts,t=6,r=0):
    """waits until the top line has one of these texts, and gives the line back"""
    e=time.time()+t
    while True:
        l=top(None,r)
        if any(x in l for x in texts): return l
        if time.time()>e: raise Problem(f'waited for {texts}, the line says {l!r}')
        time.sleep(.05)
def num(v): return ('%.6f'%v).rstrip('0').rstrip('.') if isinstance(v,float) else str(v)
def at(s,*P,how='a'):
    """enters points by typing: x,y,z in the user axes (a), relative to the last point (r) or in the axes of the drawing (d); two numbers with p are an angle and a distance"""
    for q in P:
        s.wait('@'); s.key('Escape'); s.still(); s.key('o'); s.wait('Absucs'); s.key(how); 
        if how in 'ard': q=(tuple(q)+(0,))[:3]; L=('X =','Y =','Z =')
        else: L=('ngle','istance')
        for l,v in zip(L,q): s.wait(l); time.sleep(.05); s.type(num(v)); s.key('Return')
        time.sleep(.15)
def still(s,t=6,pause=.12):
    e=time.time()+t; a=None
    while time.time()<e:
        b=grab().tobytes()
        if a==b: return
        a=b; time.sleep(pause)
def out(s):
    """leaves a drawing command through Exit in the Draw menu, as often as it takes, until the CAD/CAM menu is there"""
    for i in range(8):
        s.still(); l=top()
        if 'La=' in l: return
        s.key('Escape'); s.still()
        if '@' in l: s.key('e'); s.still()
    raise Problem('no way back to the CAD/CAM menu: '+top())
def cad(s,a,b=None):
    """a command of the CAD/CAM menu by its letters: 'l','r' is Line, Rectangle"""
    s.wait('La='); s.still(); s.key('Escape'); s.still(); s.key(a); s.still()
    if b: s.key(b); s.still()
def edit(s): s.k('Alt_L+e',.4); s.key('c'); s.wait('La=')
def load(s,name): s.k('Alt_L+f',.4); s.key('l'); s.still(); s.key('Return'); s.wait('elect drawing'); s.still(); s.pick(name.upper()+'.GVF',n=140); s.still(15,.4)
def new(s,name,unit='" .001',area=20,grid_=1,corners=None):
    """File, Create, Drawing"""
    s.k('Alt_L+f',.4); s.key('c'); s.still(); s.key('d'); s.wait('Drawing name'); s.type(name+'\n'); s.wait('measurement'); s.still(); s.pick(unit)
    s.wait('longest'); s.type(f'{area}\n'); s.window(*(corners or (None,None)))
    for a in 'XYZ': s.wait(a+' axis'); s.type(f'{grid_}\n')
    s.still()
def window(s,a=None,b=None):
    """the two corners of a drawing window, in pixels; the whole screen without them. The cross goes 8 pixels a step"""
    for q,k in ((a or (0,16),'Upper'),(b or (639,471),'Lower')):
        s.wait(k+' ')
        for go in range(80):
            time.sleep(.09); x,y=s.cross(); dx,dy=q[0]-x,q[1]-y
            if k=='Upper' and not a and go>22: break
            K=[]
            if abs(dx)>=4: K+=[('Shift_L+' if abs(dx)>=80 else '')+('Right' if dx>0 else 'Left')]
            if abs(dy)>=4: K+=[('Shift_L+' if abs(dy)>=80 else '')+('Down' if dy>0 else 'Up')]
            if not K: break
            for z in K: s.key(z)
            if (x,y)==getattr(s,'_c',None): s._n=getattr(s,'_n',0)+1
            else: s._n=0
            s._c=(x,y)
            if s._n>2: break
        s.key('Return'); time.sleep(.3)
def cross(s):
    a=np.asarray(grab()).astype(int); m=(a.max(2)-a.min(2)<20)&(a.sum(2)>200); m[:9]=0; c=m.sum(0); r=m.sum(1); return int(c.argmax()),int(r.argmax())
for f in (wait,at,still,out,cad,edit,load,new,window,cross): setattr(PC,f.__name__,f)
def line(s,*P): s.cad('l','l'); s.at(*P); s.out()
def shape(s,k,*P): s.cad('l',k); s.at(*P); s.out()
def last(s,kind,centre=None):
    """Mdfy, surf Last: ends the current surface as closed (c) or open (o)"""
    s.cad('m','l'); s.wait('losed'); s.key(kind); s.still()
    if 'enter' in top():
        if centre: s.at(centre)
        else: s.key('Escape')
    s.still(); s.out()
def done(s,save=True):
    s.cad('e'); s.quit(save)
def begin(s,name,**k): s.type('PRCAD\n'); time.sleep(1.5); s.start(); s.new(name,**k); s.edit()
def again(s,name): s.type('PRCAD\n'); time.sleep(1.5); s.start(); s.load(name); s.edit()
for f in (line,shape,last,done,begin,again): setattr(PC,f.__name__,f)
def window(s,a=None,b=None):
    for q,k in ((a or (0,16),'Upper'),(b or (639,463),'Lower')):
        s.wait(k+' ')
        for go in range(3):
            s.still(); x,y=s.cross(); K=[]
            for d,p,n in ((q[0]-x,'Right','Left'),(q[1]-y,'Down','Up')):
                g=p if d>0 else n; d=abs(d); K+=['Shift_L+'+g]*int((d+4)//80)+[g]*int(((d+4)%80)//8)
            if not K: break
            for z in K: s.key(z); time.sleep(.06)
        s.still(); print(k,s.cross()); s.key('Return'); time.sleep(.3)
PC.window=window
def ok(s):
    """closes a message such as Point off screen"""
    if 'Continue' in top(): s.key('Return'); s.still()
PC.ok=ok
def dos(s,t=15):
    e=time.time()+t
    while time.time()<e:
        a=np.asarray(grab()).sum(2)>100
        if 20<a.sum()<6000 and not a[:,120:].any(): time.sleep(.3); return
        time.sleep(.2)
    raise Problem('no DOS prompt')
def begin(s,name,**k): s.dos(); s.type('PRCAD\n'); time.sleep(1.5); s.start(); s.new(name,**k); s.edit()
def again(s,name): s.dos(); s.type('PRCAD\n'); time.sleep(1.5); s.start(); s.load(name); s.edit()
for f in (dos,begin,again): setattr(PC,f.__name__,f)
def window(s,a=None,b=None):
    pos=None
    for q,k in ((a or (0,16),'Upper'),(b or (639,463),'Lower')):
        s.wait(k+' '); s.still()
        if not pos: pos=cur()[:2]
        for go in range(2 if k=='Upper' else 1):
            x,y=pos; K=[]
            for d,p,n in ((q[0]-x,'Right','Left'),(q[1]-y,'Down','Up')):
                g=p if d>0 else n; d=abs(d); K+=['Shift_L+'+g]*int((d+4)//80)+[g]*int(((d+4)%80)//8)
            for z in K: s.key(z); time.sleep(.07)
            s.still(); pos=cur()[:2] if k=='Upper' else q
        s.key('Return'); time.sleep(.3)
PC.window=window
def quit(s,save=True):
    s.k('Alt_L+f',.4); s.key('q'); s.wait('you wish'); s.key('y'); time.sleep(.4)
    for i in range(20):
        if 'ave Current' in top(): s.key('y' if save else 'n'); break
        time.sleep(.1)
    s.dos()
PC.quit=quit
def look(s,name):
    """photographs the drawing without the menu (vIew, lOok)"""
    s.cad('i','o'); time.sleep(.2); s.still(); grab().save(f'{D}/shots/{name}.png'); print(name,file=open(D+'/shots/new.txt','a')); s.key('Escape'); s.still()
def redraw(s): s.cad('r','r'); s.still(20,.4)
def hide(s,cmd='q',sort='t'):
    """hidden lines: q Quickhide with the fillings, h Hiddenline without. c, d, t = by centres, by depth, True"""
    s.cad('r',cmd); s.wait('Newsort'); s.key('n'); s.still(); print(top()); s.key(sort); s.still(60,.8); print(top())
for f in (look,redraw,hide): setattr(PC,f.__name__,f)
def curve(self,k,*P,**o):
    """Curv: r centre+edge, c 2 ends of the width, i 3 points, a arc by 3 points, e ellipse, p spline through points, s anchor spline. Settings by their letter: s sides, t start, e end, h chords, p points"""
    s=self; s.cad('c',k); s.wait('ontinue')
    for a,v in o.items(): s.key(a); s.wait('=','>'); s.still(); s.type(f'{v}\n'); s.wait('ontinue'); s.still()
    print(k,top()); s.key('c'); s.at(*P); s.still(); s.out()
PC.curve=curve
def snap(s,*P):
    """picks a surface by a place on one of its edges, and takes the first that is offered"""
    s.at(*P); s.still(); l=s.wait('urface ?','Surface','This'); s.key('s'); s.still()
def thick(s,P,t): s.cad('s','t'); s.snap(P); s.wait('hickness'); s.type(f'{num(t)}\n'); s.still()
def view(s,k,ucs='n'):
    """vIew: t top, b bottom, f front, k back, i right, l left, x to the user axes"""
    s.cad('i',k); l=top(); print(k,l)
    if 'uto' in l: s.key('a'); s.still(20,.5)
    l=top()
    if 'es ' in l and 'La=' not in l: print('  ',l); s.key(ucs); s.still(20,.4)
    s.wait('La=')
for f in (snap,thick,view): setattr(PC,f.__name__,f)
def iso(az=30,el=30):
    """the three turns for Rotatexyz that show the drawing from the front, az degrees to the right and el above, with z upright"""
    a,e=math.radians(az),math.radians(el); r=np.array([math.cos(a),math.sin(a),0]); v=np.array([math.sin(a)*math.cos(e),-math.cos(a)*math.cos(e),math.sin(e)]); u=np.cross(v,r); M=np.array([r,u,v])
    return tuple(round(math.degrees(t)%360,3) for t in (math.atan2(M[2,1],M[2,2]),-math.asin(M[2,0]),-math.atan2(M[1,0],M[0,0])))
def rotate(s,x,y,z):
    s.cad('i','r'); s.wait('egenerate'); s.key('a'); print(top())
    for a,v in zip('XYZ',(x,y,z)): s.wait(a+' rot'); s.type(f'{v}\n')
    s.still(20,.5); l=top()
    if 'es ' in l and 'La=' not in l: s.key('n'); s.still()
    s.wait('La=')
PC.rotate=rotate
def pen(s,k,letter):
    """cOlr: c line colour, s line style, f and b the two colours of the filling, y system pattern, u user pattern. The letter A..O of the list"""
    s.cad('o',k); s.key(letter.lower()); s.still()
    s.wait('La=')
PC.pen=pen

def still(s,t=6,pause=.11):
    """until the screen doesn't change any more"""
    e=time.time()+t; a=None
    while time.time()<e:
        d=dpy(); i=X.XGetImage(d,X.XDefaultRootWindow(d),0,0,1280,960,0xffffffff,2); c=i.contents; b=zlib.adler32(ctypes.string_at(c.data,c.bytes_per_line*c.height)); X.XDestroyImage(i)
        if a==b: return
        a=b; time.sleep(pause)
PC.still=still
def pens(s): 
    for k,l in ('co','sa','fe','ba','ya'): s.pen(k,l)
PC.pens=pens
def words_(s,k,t,*P):
    """Text: b box (left bottom, right bottom, height), s stacked box, l left, r right, c centred, e between two points"""
    s.cad('t',k); s.wait('Text'); s.type(t+'\n'); s.at(*P); s.still(); s.out()
def font(s,name): s.cad('t','f'); s.wait('font style'); s.still(); s.list_to(name+'.FNT'); s.key('Return'); s.still(); s.wait('La=')
def scale(s,a,b,x,y):
    """a letter and b menu: t,t for the letters, d,s for the arrows"""
    s.cad(a,b); s.wait('X scale'); s.key('x'); s.wait('factor'); s.type(f'{x}\n'); s.wait('X scale ',); s.still(); s.key('y'); s.wait('factor'); s.type(f'{y}\n'); s.still(); s.key('Escape'); s.still(); s.wait('La=')
PC.text=words_; PC.font=font; PC.scale=scale
def list_to(s,want,n=60,down='Down',a=1):
    for k in ('Down','Up'):
        same=0; old=None
        for i in range(n):
            t,r,c=high(None,a)
            if t is not None and t.split('  ')[0]==want: return
            same=same+1 if t==old or not t else 0
            if same>6: break
            old=t; s.key(k); time.sleep(.14)
    raise Problem(f'{want!r} is not in the list, last {t!r}')
PC.list_to=list_to
def group(s,k,add=(),box=(),prev=False,finish=True):
    """a Grup command by its letter; add = points on surfaces, box = pairs of corners"""
    s.cad('g',k); s.wait('New group'); s.still(); s.key('p' if prev else 'n'); s.wait('et size'); s.still()
    for P in add: s.key('a'); s.wait('@'); s.snap(P); s.still(); s.wait('et size')
    for P in box: s.key('b'); s.wait('@'); s.at(*P); s.still(); s.wait('et size')
    if finish: s.key('f'); s.still()
PC.group=group
def pixel(x,y,w=(-13.955,10.0),k=22.25): return round(1+(x-w[0])*k),round(25+(w[1]-y)*k)
def go(s,frm,to):
    for d,p,n in ((to[0]-frm[0],'Right','Left'),(to[1]-frm[1],'Down','Up')):
        g=p if d>0 else n; d=abs(d)
        for z in ['Shift_L+'+g]*(d//10)+[g]*(d%10): s.key(z); time.sleep(.045)
def where(s):
    """finds the cursor by the difference a small step makes"""
    s.still(); a=np.asarray(grab()).astype(int)[25:470,1:622].sum(2); s.key('Shift_L+Right'); s.still(); time.sleep(.2); b=np.asarray(grab()).astype(int)[25:470,1:622].sum(2)
    d=np.abs(a-b)>60; c=d.sum(0); r=d.sum(1); y=int(r.argmax()); xs=np.argsort(c)[-2:]; x=int(max(xs)); s.key('Shift_L+Left'); s.still(); time.sleep(.1)
    return x-10+1,y+25
def box(s,P,Q):
    s.wait('orner'); p=pixel(*P); q=pixel(*Q); w=s.where(); print('cursor',w,'to',p,q); s.go(w,p); s.still(); s.key('Return'); s.wait('pposite'); s.still(); s.go(p,q); s.still(); s.key('Return')
def group(s,k,add=(),box=(),prev=False,finish=True):
    s.cad('g',k); s.wait('New group'); s.still(); s.key('p' if prev else 'n'); s.wait('et size'); s.still()
    for P in add: s.key('a'); s.wait('@'); s.snap(P); s.still(); s.wait('et size')
    for P in box: s.key('b'); s.box(*P); s.still(); s.wait('et size')
    print('group',top())
    if finish: s.key('f'); s.still()
for f in (go,where,box,group): setattr(PC,f.__name__,f)
import re as _re
def xy(s):
    """the coordinates at the foot of the screen, for drawings in decimal inches"""
    s.still(); l=grid()[59]; m=_re.search(r'X=(\S*?)"? +Y=(\S*?)"? +Z=(\S*?)"? ',l); return tuple(float(v or 0) for v in m.groups())
def step(s,x,y,g=1):
    """moves the cursor to a place on the grid with the arrow keys"""
    for i in range(3):
        a,b,_=s.xy(); d=round((x-a)/g); e=round((y-b)/g)
        if not d and not e: return
        for k in ['Right' if d>0 else 'Left']*abs(d)+['Up' if e>0 else 'Down']*abs(e): s.key(k); time.sleep(.12)
    raise Problem(f'cursor at {s.xy()}, not at {x},{y}')
PC.xy=xy; PC.step=step
def wcur(s):
    """the window cursor, by the difference a step of 8 dots makes"""
    s.still(); f=lambda: np.asarray(grab()).astype(int)[9:474].sum(2)
    a=f(); s.key('Right'); s.still(); b=f(); s.key('Down'); s.still(); c=f(); s.key('Left'); s.still(); s.key('Up'); s.still()
    x=np.argsort((np.abs(a-b)>60).sum(0))[-2:]; y=np.argsort((np.abs(b-c)>60).sum(1))[-2:]
    return int(min(x)),int(min(y))+9
def window2(s,a,b):
    """Wndw, Create or Resize: goes to both corners"""
    pos=None
    for q,k in ((a,'Upper'),(b,'Lower')):
        s.wait(k+' ',t=10); s.still()
        pos=s.wcur(); print(k,'window cursor',pos)
        x,y=pos; K=[]
        for d,p,n in ((q[0]-x,'Right','Left'),(q[1]-y,'Down','Up')):
            g=p if d>0 else n; d=abs(d); K+=['Shift_L+'+g]*int((d+4)//80)+[g]*int(((d+4)%80)//8)
        for z in K: s.key(z); time.sleep(.09)
        s.still(); s.key('Return'); time.sleep(.4)
PC.wcur=wcur; PC.window2=window2
