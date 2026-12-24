import base64,ctypes,math,os,random,sys,time,zlib
import numpy as np
from PIL import Image
D=os.path.expanduser('~/tmp/northcad-3d-learn')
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
        _d=X.XOpenDisplay(b':191')
        if not _d: raise SystemExit('display :191 is not there; start the PC first (up)')
    return _d
def grab(w=720,h=480):
    """the picture, one image pixel for each pixel of the program"""
    d=dpy(); i=X.XGetImage(d,X.XDefaultRootWindow(d),0,0,2*w,2*h,0xffffffff,2); c=i.contents
    im=Image.frombuffer('RGB',(c.width,c.height),ctypes.string_at(c.data,c.bytes_per_line*c.height),'raw','BGRX',c.bytes_per_line,1); X.XDestroyImage(i)
    return im.resize((w,h),0)
SHIFTED=dict(zip('~!@#$%^&*()_+{}|:"<>?',"`1234567890-=[]\\;',./"))
NAMES={' ':'space','`':'grave','-':'minus','=':'equal','[':'bracketleft',']':'bracketright','\\':'backslash',';':'semicolon',"'":'apostrophe',',':'comma','.':'period','/':'slash','\n':'Return','\b':'BackSpace'}
def code(name): return X.XKeysymToKeycode(dpy(),X.XStringToKeysym(NAMES.get(name,name).encode()))
class Problem(Exception): pass
FONT='''c-nPTyK3Yx6cs5{nPEy5L#q7%SBqHmC0mKGh!iTO8e9mIYQD=%p~`IO%9vDBEn%u9#h~of)s-wK?7=oZzVC<3m{3XyAsAc{#+Ywx18alDI}#zBzYLD^vv*{{F1``1_UFW;wemEN<9I^awyoZ{16_n@5{DOrXp4$bAIelFLi9OS^{p~sfqlVh@xWt#!%NQ3`)TstO45^^K=g?_pVWOQoGZ?`ca;A@*)c%Ej}&?shI=KK8n_1#4`82a&i+7D$>Vzu_D#3RyegP@E*H~-uJNMK<CTH3s8jqm)qL^8vMlpJ@%OPIAtsdg9X7zhZSILHbAbwni&2TcTZ6FgRG)cz?w<9N2^+5Ut+HRdH$M`OkuV&^Q-VPLA8{LCf2bc<2-S5E^qTlhBT78~7Q$5d^Vh#&`Mq-Nb=7aIPp|ord|F(yEAm+5waB$>c(L#MpPPLBC;!B(+^>9^rtoGnw@ylDbAGXxs`3~7IS%iV_fNG1lCziL^(YTJ{y_4Epz<`?|L_ryqxky0Yg{?6>{aUyN9>B+d02p4-vJ`oan(n8Smo0G(zmL=fKyZ-U4tV9|Mq0o{=#0$x}Ti09Y+{kInYlFK>G62z5xCNXz;YwJ*N$=@~h@k<gTQc^UFtiKABDaE^a`!-?!~Oj^q2G$kDv&he<OnJS~7-xs|e>Q`(rGH~C17@qbG5-$ALzSnsa<_yj)4f0RWXain7AdbIxlPzz&P'''
_F=None
def chars(im=None,box=(0,0,720,480)):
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
def words(im=None,box=(0,0,720,480)):
    """the same as pieces of text: [(text,x,y)], x,y the top left of the first letter; two spaces or more divide pieces"""
    L={}; out=[]
    for y,x,c,_ in chars(im,box): L.setdefault(y,[]).append((x,c))
    for y,cs in L.items():
        while cs:
            run=[cs[0]]
            for c in cs[1:]:
                if c[0]-run[-1][0] in(8,9,16,18): run.append(c)
            t='';lx=run[0][0]-8
            for q,c in run: t+=' '*((q-lx)//8-1)+c; lx=q
            cs=[c for c in cs if c not in run]
            if any(c.isalnum() for c in t): out.append((t.strip('_ '),run[0][0],y))
    return sorted(out,key=lambda t:(t[2],t[1]))
def text(im=None,box=(0,0,720,480)):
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
    def put(s,x,y): T.XTestFakeMotionEvent(dpy(),-1,round(x*2)+1,round(y*2*480/467)+1,0); X.XFlush(dpy()); s.x,s.y=x,y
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
MODEL='XYZ VP,MOVE,SCALE,LINES,SNAP-PT,COLORS,PICK LN,ERASE LN,ERASE ALL,SAVE FILE,VIEW MENU,MAIN MENU'.split(',')
class Studio(Hand):
    """the program itself. All by keyboard"""
    def k(s,*keys,wait=.12):
        for x in keys:
            n=1
            if '*' in x: x,n=x.split('*'); n=int(n)
            for _ in range(n): s.key(x); time.sleep(wait)
    def screen(s): return text(grab(),(0,0,720,480))
    def at(s):
        """which line of the graphics menu the pointers are on, by its y"""
        a=np.asarray(grab(640,480)).astype(int).sum(2)[:, 554:561]
        for y in range(40,460):
            if (a[y:y+13]>300).sum(1).tolist()==[0,1,2,3,4,5,6,7,6,5,4,3,2][:13]: return y
        return None
    def item(s,name,go=True):
        """moves the menu pointer to a line of the menu and presses Return"""
        for _ in range(30):
            im=grab(); w={t[0].strip():t[2] for t in words(im,(556,40,640,385))}
            t=[y for n,y in w.items() if n==name] or [y for n,y in w.items() if n.startswith(name)]
            if not t: raise Problem(f'no {name!r} in {w}')
            p=s.pointer(im)
            if p is None: raise Problem('no pointer')
            if abs(p-t[0])<8: break
            s.key('Down' if p<t[0] else 'Up'); time.sleep(.08)
        if go: s.key('Return'); time.sleep(.3)
    def pointer(s,im=None):
        a=np.asarray((im or grab()).crop((553,40,559,385))).astype(int).sum(2)>0
        r=a[:,0:4].sum(1); ys=np.argwhere(r>0)[:,0]
        return int(ys.min()+40) if len(ys) else None
    def see(s,n): time.sleep(.4); print(n,s.screen())
    def save(s,copy=None):
        s.item('SAVE'); time.sleep(.5); l=s.screen()[0]; s.k('space')
        if copy: import shutil; n=l.split()[0]; shutil.copy(f'{D}/c/NC/DRAWINGS/{n}.N3D',f'{D}/c/NC/DRAWINGS/{copy}.N3D')
        return l
    def pos(s):
        """X, Y, Z, unit and plane as the program shows them"""
        w=dict(); 
        for t,x,y in words(None,(550,280,720,400)): w[y]=t
        f=lambda y:int(w[y][1:].replace(' ','').rstrip('R'))
        return f(288),f(304),f(320),int(w[352].split()[1]),w[368]
    def unit(s,n):
        if s.pos()[3]!=n: s.k('F9'); s.type(f'{n}\n'); time.sleep(.1)
    def steps(s,k,d):
        """moves |d| units with a key: big steps, then small ones"""
        d=abs(d)
        for u in(500,100,10,1):
            n,d=divmod(d,u)
            if n: s.unit(u); s.k(f'{k}*{n}',wait=.05)
    def goto(s,x,y,z):
        """takes the cursor to a place, from the front and from the right. Checks with the numbers on the screen"""
        a=s.pos()
        if a[1]!=y: s.k('F4'); s.steps('Right' if y>a[1] else 'Left',y-a[1])
        if (a[0],a[2])!=(x,z): s.k('F6'); s.steps('Right' if x>a[0] else 'Left',x-a[0]); s.steps('Up' if z>a[2] else 'Down',z-a[2])
        time.sleep(.1); b=s.pos()[:3]
        if b!=(x,y,z): raise Problem(f'wanted {(x,y,z)}, got {b}')
    def lines(s,*pts):
        """joined-up lines through the points"""
        s.item('LINES')
        for p in pts: s.goto(*p); s.k('Return')
        s.k('Escape')
    def color(s,n): s.item('COLORS'); s.item('NEW'); s.item(str(n))
    def back(s):
        """to the main menu"""
        s.item('MAIN MENU'); print(s.screen()[:6])
    def new(s,name):
        s.k('F1'); s.type(name+'\n'); time.sleep(1.2)
    def open(s,name):
        """opens a drawing from the list"""
        for _ in range(60):
            w=words(None,(180,35,560,390)); l=[y for t,x,y in w if t.split()[0]==name]
            im=np.asarray(grab().crop((180,35,185,390))).astype(int); bar=[y+35 for y in range(im.shape[0]) if tuple(im[y,0])==(0,170,170)]
            if not l: raise Problem('not in the list')
            if bar and abs(bar[0]-l[0])<8: break
            s.k('Down' if not bar or bar[0]<l[0] else 'Up')
        s.k('Return'); time.sleep(1.2)
    def leave(s): s.item('MAIN MENU'); s.item('MAIN MENU'); time.sleep(.7); s.k('Return',wait=.6)
