"""amiga.py - mouse, keys and pictures for an Amiga in fs-uae on a hidden display (runs on the emulator machine). Positions are pixels of a 640x512 Amiga screen."""
import ctypes,math,os,random,subprocess,sys,time
import numpy as np
from PIL import Image
D=os.path.dirname(os.path.abspath(__file__)); W=(208,28,1712,1172); OX,OY=74,36      # window on the X display; the Amiga screen's place in it
class Hand:
    """the mouse and keyboard, moving at a person's speed"""
    def __init__(s,speed=1.0,seed=5):
        s.env={k:v for k,v in os.environ.items() if not k.startswith('WAYLAND')}; s.env['DISPLAY']=':'+os.environ.get('MAXON_DISPLAY','692'); s.speed=speed; s.r=random.Random(seed)
        s.p=subprocess.Popen(['xte'],stdin=subprocess.PIPE,env=s.env,text=True,bufsize=1); s.x=s.y=None; s.ux=s.uy=0
        try: s.x,s.y=map(float,open(D+'/pos.txt').read().split()); s.ux,s.uy=round(s.x),round(s.y)
        except (OSError,ValueError): pass
    def send(s,*c):
        for l in c: s.p.stdin.write(l+'\n')
        s.p.stdin.flush()
    def close(s):
        if s.x is not None: open(D+'/pos.txt','w').write(f'{s.x} {s.y}')
        s.p.stdin.close(); s.p.wait()
    def home(s):
        for _ in range(24): s.send('mousermove -35 -35'); time.sleep(.03)
        time.sleep(.15); s.x=s.y=0; s.ux=s.uy=0
    def step(s,x,y):
        tx,ty=round(x),round(y); dx,dy=tx-s.ux,ty-s.uy
        while dx or dy:
            a=max(-40,min(40,dx)); b=max(-40,min(40,dy)); s.send(f'mousermove {a} {b}'); s.ux+=a; s.uy+=b; dx-=a; dy-=b
            if dx or dy: time.sleep(.016)
        s.x,s.y=x,y
    def move(s,x,y,pace=1.0,curve=1.0):
        if s.x is None: s.home()
        x0,y0=s.x,s.y; d=math.hypot(x-x0,y-y0)
        if d<.5: return
        T=(.16+.16*math.log2(1+d/14))/s.speed/pace; n=max(3,int(T/.0165))
        bend=s.r.uniform(-.07,.07)*d*curve; nx,ny=-(y-y0)/d,(x-x0)/d; t0=time.time(); pk=s.r.uniform(.9,1.15)
        for i in range(1,n+1):
            t=(i/n)**pk; e=t*t*t*(10-15*t+6*t*t); b=math.sin(math.pi*e)*bend
            s.step(x0+(x-x0)*e+nx*b,y0+(y-y0)*e+ny*b)
            w=t0+T*i/n-time.time()
            if w>0: time.sleep(w)
        s.step(x,y)
    def sync(s):
        """looks where the pointer really is; new panels sometimes move it"""
        p=pointer()
        if p: s.x,s.y=p; s.ux,s.uy=p
        return p
    def pause(s,a=.12,b=.25): time.sleep(s.r.uniform(a,b)/s.speed)
    def down(s,b=1): s.send(f'mousedown {b}')
    def up(s,b=1): s.send(f'mouseup {b}')
    def goto(s,x,y,pace=1.0):
        if not s.sync() and s.x is None: s.home()      # never seen yet, so push it into the corner to know where it is
        s.move(x,y,pace); time.sleep(.06)
        for _ in range(4):
            p=pointer()
            if not p or max(abs(p[0]-x),abs(p[1]-y))<=1.5: break
            s.x,s.y=p; s.ux,s.uy=p; s.step(x,y); time.sleep(.06)
    def click(s,x,y,b=1,pace=1.0): s.goto(x,y,pace); s.pause(); s.down(b); time.sleep(.11); s.up(b); s.pause(.12,.2)
    def rclick(s,x,y): s.click(x,y,3)
    def drag(s,x,y,x2,y2,pace=.8): s.goto(x,y); s.pause(); s.down(); time.sleep(.12); s.move(x2,y2,pace,curve=0); s.pause(.1,.18); s.up(); s.pause()
    def path(s,pts,pace=1.0,b=1):
        """draws through the points with the button held"""
        s.goto(*pts[0]); s.pause(); s.down(b); time.sleep(.12)
        for p,q in zip(pts,pts[1:]):
            d=math.hypot(q[0]-p[0],q[1]-p[1]); n=max(1,int(d/4))
            for i in range(1,n+1): s.step(p[0]+(q[0]-p[0])*i/n,p[1]+(q[1]-p[1])*i/n); time.sleep(.012/pace)
        s.pause(.08,.14); s.up(b); s.pause()
    def type(s,t):
        for c in t: s.send(f'str {c}' if c!=' ' else 'key space'); time.sleep(s.r.uniform(.06,.14))
    def key(s,k):
        *m,k=k.split('+')
        for i in m: s.send(f'keydown {i}'); time.sleep(.05)
        s.send(f'keydown {k}'); time.sleep(.07); s.send(f'keyup {k}'); time.sleep(.07)
        for i in m: s.send(f'keyup {i}'); time.sleep(.05)
class XImage(ctypes.Structure): _fields_=[(n,ctypes.c_int) for n in('width','height','xoffset','format')]+[('data',ctypes.POINTER(ctypes.c_char))]+[(n,ctypes.c_int) for n in('byte_order','bitmap_unit','bitmap_bit_order','bitmap_pad','depth','bytes_per_line','bits_per_pixel')]
_X=None
def grab():
    """the whole picture, one image pixel for each Amiga pixel (752x572 with borders)"""
    global _X
    if _X is None:
        L=ctypes.CDLL('libX11.so.6'); L.XOpenDisplay.restype=ctypes.c_void_p; L.XDefaultRootWindow.restype=ctypes.c_ulong; L.XDefaultRootWindow.argtypes=[ctypes.c_void_p]
        L.XGetImage.restype=ctypes.POINTER(XImage); L.XGetImage.argtypes=[ctypes.c_void_p,ctypes.c_ulong,ctypes.c_int,ctypes.c_int,ctypes.c_uint,ctypes.c_uint,ctypes.c_ulong,ctypes.c_int]
        L.XDestroyImage.argtypes=[ctypes.POINTER(XImage)]; d=L.XOpenDisplay(os.environ['DISPLAY'].encode()); _X=(L,d,L.XDefaultRootWindow(d))
    L,d,w=_X; i=L.XGetImage(d,w,W[0],W[1],W[2]-W[0],W[3]-W[1],0xffffffff,2); c=i.contents
    im=Image.frombuffer('RGB',(c.width,c.height),ctypes.string_at(c.data,c.bytes_per_line*c.height),'raw','BGRX',c.bytes_per_line,1); L.XDestroyImage(i)
    return im.resize((752,572),0)
def cross(im=None):
    """the middle of the program's red cross, or None if it can't be seen"""
    a=np.asarray(im or grab()).astype(np.int32); r=(a[...,0]>200)&(a[...,1]<40)&(a[...,2]<40); p=np.pad(r,20); at=lambda y,x: p[20+y:592+y,20+x:772+x]
    m=np.ones(r.shape,bool)
    for d in(-12,-8,-4,4,8,12): m&=at(0,d)&at(d,0)
    h=np.argwhere(m); return (round(h[:,1].mean())-OX,round(h[:,0].mean())-OY) if len(h) and np.ptp(h[:,0])<5 and np.ptp(h[:,1])<5 else None
ARROW=['rw','krww','.krrww','.krrrrww','..krrrrrww','..krrrrrrr','...krrrw','...krrkrw','....kr.krw']      # each letter is 2x2 pixels
def arrow(im=None):
    """where the tip of the arrow is on the Amiga screen, or None if it isn't an arrow (busy, or hidden)"""
    a=np.asarray(im or grab()).astype(np.uint32); p=np.pad(a[...,0]<<16|a[...,1]<<8|a[...,2],24,constant_values=1<<24); at=lambda y,x: p[24+y:596+y,24+x:776+x]
    for rows in(range(9),range(5),range(4,9),None):         # rows 0-4 and 4-8 are for when it lies across two screens with different colours; None is for when it's all one colour, as on pale pictures
        S={c:[(2*y,2*x) for y in rows or range(9) for x,d in enumerate(ARROW[y]) if d in c] for c in(('r','w','k') if rows else ('rwk',))}; base={c:at(*o[0]) for c,o in S.items()}
        if rows: m=(base['r']!=base['k'])&(base['w']!=base['k'])&(base['r']!=base['w'])
        else: m=np.logical_and.reduce([at(y,x)!=base['rwk'] for y,x in((0,-2),(0,4),(2,8),(4,0),(4,12),(8,2),(12,4),(12,16),(16,12),(-2,0),(16,6))])
        for c,o in S.items():
            for y,x in o:
                for e in(0,1): m&=at(y+e,x+e)==base[c]
        h=np.argwhere(m)
        if len(h)==1: return int(h[0][1])-OX,int(h[0][0])-OY
    return None
def pointer(im=None):
    """where the pointer is, whichever shape it has: the 2D part's red cross or the 3D part's arrow"""
    im=im or grab(); return cross(im) or arrow(im)
def _font():
    """the Amiga's own 8x8 letters, read out of its ROM, as 64-bit numbers"""
    rom=open(os.path.join(D,'KICK31.ROM'),'rb').read(); b,m=0x1d706,192; f={}
    for c in [*range(33,127),*range(192,256)]: f.setdefault(int.from_bytes(bytes(rom[b+r*m+(c-32 if c<128 else c-66)] for r in range(8)),'big'),chr(c))
    f.pop(0,None); return f
_F=None; K2=2
def read(im=None,box=(0,0,640,512),step=8):
    """every piece of text in the box, in any colour: [(text,x,y,colour)], x,y the top left of its first letter"""
    global _F,K2
    if _F is None: _F=_font()
    im=(im or grab()).crop((OX+box[0],OY+box[1],OX+box[2],OY+box[3])); a=np.asarray(im); k2=K2=2 if (a[:len(a)//2*2:2]==a[1:len(a)//2*2:2]).mean()>.999 else 1; a=a[::k2].astype(np.uint32); p=a[...,0]<<16|a[...,1]<<8|a[...,2]; keys=np.array([k for k in _F],np.uint64); out=[]
    for col in np.unique(p):
        m=(p==col).astype(np.uint64); h,w=m.shape; row=np.zeros((h,w-7),np.uint64)
        for i in range(8): row|=m[:,i:w-7+i]<<np.uint64(7-i)
        k=np.zeros((h-7,w-7),np.uint64)
        for r in range(8): k|=row[r:h-7+r]<<np.uint64(8*(7-r))
        lines={}
        for y,x in np.argwhere(np.isin(k,keys)): lines.setdefault(int(y),[]).append((int(x),_F[int(k[y,x])]))
        for y,cs in lines.items():
            while cs:
                run=[cs[0]]
                for c in cs[1:]:
                    d=c[0]-run[-1][0]
                    if d in(8,16): run.append(c)
                t='';lx=run[0][0]-8
                for X,C in run: t+=' '*((X-lx)//8-1)+C; lx=X
                cs=[c for c in cs if c not in run]
                if any(C.isalnum() or C in ':()' for _,C in run) and t.strip('p_`'): out.append((t,box[0]+run[0][0],box[1]+k2*y,'%06x'%int(col)))
    return sorted(out,key=lambda t:(t[2],t[1]))
def awake(on):
    """wakes the emulator, or pauses it so that it uses no processor"""
    p=open(D+'/pids').read().split()
    if len(p)>1: os.kill(int(p[1]),18 if on else 19); time.sleep(.15)
