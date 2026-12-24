"""studio.py - drives Imagemaster R/t in the emulator with the mouse, like a person would. Runs on the emulator machine, next to boot.sh.
All positions are screen pixels of the Amiga picture: (0,0) is the top left of the Amiga's own screen, 640 wide.
CLI for trying things: python3 studio.py action...   click:x,y rclick:x,y move:x,y drag:x,y,x2,y2 type:text key:Name wait:s shot:name home"""
import ctypes,math,os,random,subprocess,sys,time
import numpy as np
from PIL import Image
D=os.path.expanduser('~/tmp/imagemaster'); W=(208,28,1712,1172); OX,OY=74,36      # window on the X display; the Amiga screen's place in it
class Hand:
    """the mouse and keyboard, moving at a person's speed"""
    def __init__(s,speed=1.0,seed=5):
        s.env={k:v for k,v in os.environ.items() if not k.startswith('WAYLAND')}; s.env['DISPLAY']=':131'; s.speed=speed; s.r=random.Random(seed)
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
        p=pointer() or cross()
        if p: s.x,s.y=p; s.ux,s.uy=p
        return p
    def pause(s,a=.12,b=.25): time.sleep(s.r.uniform(a,b)/s.speed)
    def down(s,b=1): s.send(f'mousedown {b}')
    def up(s,b=1): s.send(f'mouseup {b}')
    def goto(s,x,y,pace=1.0):
        if not s.sync() and s.x is None: s.home()      # never seen yet, so push it into the corner to know where it is
        s.move(x,y,pace); time.sleep(.06)
        for _ in range(4):
            p=pointer() or cross()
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
        L.XDestroyImage.argtypes=[ctypes.POINTER(XImage)]; d=L.XOpenDisplay(b':131'); _X=(L,d,L.XDefaultRootWindow(d))
    L,d,w=_X; i=L.XGetImage(d,w,W[0],W[1],W[2]-W[0],W[3]-W[1],0xffffffff,2); c=i.contents
    im=Image.frombuffer('RGB',(c.width,c.height),ctypes.string_at(c.data,c.bytes_per_line*c.height),'raw','BGRX',c.bytes_per_line,1); L.XDestroyImage(i)
    return im.resize((752,572),0)
ARROW=['rw','krww','.krrww','.krrrrww','..krrrrrww','..krrrrrrr','...krrrw','...krrkrw','....kr.krw']      # each letter is 2x2 pixels
def pointer(im=None):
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
def cross(im=None):
    """the middle of the drawing cross, or None. While it's there the program is ready for the next shape"""
    a=np.asarray(im or grab()).astype(np.uint32)
    b=a[OY+440:OY+510,OX+10:OX+530]
    if (b==0x33).all(axis=2).mean()>.3 or (b==0x88).all(axis=2).mean()>.3: return None      # a panel or a requester is showing
    p=np.pad(a[...,0]<<16|a[...,1]<<8|a[...,2],20,constant_values=1<<24); at=lambda x,y: p[20+y:592+y,20+x:772+x]; c=at(-2,-8); m=np.ones(c.shape,bool)
    for q in((3,-8),(-2,-3),(3,-3),(-2,4),(3,4),(-2,9),(3,9),(-12,-2),(-12,3),(-7,-2),(-7,3),(8,-2),(8,3),(12,-2),(12,3)): m&=at(*q)==c
    for q in((0,0),(-3,0),(4,1),(-5,-5),(-9,-5),(-5,-8),(6,-5),(10,-5),(6,-8),(-5,6),(-9,6),(-5,9),(6,6),(10,6),(6,9),(0,-10),(0,11),(-14,0),(18,0),(-14,3),(18,-2)): m&=at(*q)!=c
    h=np.argwhere(m); return (int(h[0][1])-OX,int(h[0][0])-OY) if len(h)==1 else None
def _font():
    """the Amiga's own 8x8 letters, read out of its ROM, as 64-bit numbers"""
    rom=open(os.path.expanduser('~/tmp/drawstudio-re/KICK31.ROM'),'rb').read(); b,m=0x1d706,192; f={}
    for c in range(33,127):
        if c not in (39,96,46,44): f[int.from_bytes(bytes(rom[b+r*m+c-32] for r in range(8)),'big')]=chr(c)
    for c in '.,': f.setdefault(int.from_bytes(bytes(rom[b+r*m+ord(c)-32] for r in range(8)),'big'),c)
    return f
_F=None
INK=(0x333333,0xbfbfbf,0x000000,0x999999,0xcccccc,0x3333ff,0x00ff00,0xff0000,0xffffff)      # the only colours the panels write in
def read(im=None,box=(0,300,640,512)):
    """every piece of text on the panel: [(text,x,y,colour)], x,y the middle of it. Greyed-out buttons can't be read, on purpose"""
    global _F
    if _F is None: _F=_font()
    im=(im or grab()).crop((OX+box[0],OY+box[1],OX+box[2],OY+box[3])); a=np.asarray(im).astype(np.uint32); p=a[...,0]<<16|a[...,1]<<8|a[...,2]; keys=np.array(list(_F),np.uint64); out=[]
    for col in INK:
        if not (p==col).any(): continue
        m=(p==col).astype(np.uint64); h,w=m.shape; row=np.zeros((h,w-7),np.uint64)
        for i in range(8): row|=m[:,i:w-7+i]<<np.uint64(7-i)
        k=np.zeros((h-7,w-7),np.uint64)
        for r in range(8): k|=row[r:h-7+r]<<np.uint64(8*(7-r))
        hit=np.argwhere(np.isin(k,keys)); lines={}
        for y,x in hit: lines.setdefault(int(y),[]).append((int(x),_F[int(k[y,x])]))
        for y,cs in lines.items():
            run=[]
            for x,c in cs+[(9999,'')]:
                if run and (x-run[-1][0])%8==0 and x-run[-1][0]<=16 : run.append((x,c)); continue
                if run and x-run[-1][0]<8: continue
                if any(C.isalnum() for _,C in run) and (len(run)>1 or run[0][1].isdigit() or run[0][1].isupper()):
                    t='';lx=run[0][0]-8
                    for X,C in run: t+=' '*((X-lx)//8-1)+C; lx=X
                    out.append((t,box[0]+(run[0][0]+run[-1][0]+8)//2,box[1]+y+4,'%06x'%col))
                run=[(x,c)]
    return sorted(out,key=lambda t:(t[2],t[1]))
TOOL={'freehand':(250,405),'rectangle':(278,405),'oval':(306,405),'arc':(334,405),'shape':(362,405),'numbers':(390,405),'flood':(418,405),'adjust':(446,405),
 'dotted':(250,430),'rectangle from centre':(278,430),'polygon':(306,430),'spline':(334,430),'shape from centre':(362,430),'colour':(390,430),'entire':(418,430),'again':(446,430),
 'complement':(482,405),'intersection':(510,405),'union':(538,405),'exclude':(482,430),'primary aspect':(510,430),'secondary aspect':(538,430),
 'undo':(578,405),'zoom':(608,405),'film':(578,430),'unzoom':(608,430),'load shape':(192,430),'save shape':(220,430)}
FILL={'colour':(39,407),'horizontal':(94,407),'vertical':(147,407),'angled':(205,407),'horizontal warp':(275,407),'vertical warp':(357,407),'radial':(430,407),'brush tile':(489,407),'brick tile':(540,407),'brush warp':(597,407),
 'warp tile':(34,433),'outline':(93,433),'inner outline':(163,433),'cylinder horizontal':(237,433),'cylinder vertical':(318,433),'dual horizontal':(401,433),'dual vertical':(482,433),'dual horizontal warp':(576,433),
 'dual vertical warp':(59,458),'poly':(131,458),'emboss':(189,458),'brick emboss':(250,458)}      # one of these is on
FILLX={'smooth':(311,458),'transparency':(247,482)}      # these go on and off
DRAW={'brush':(39,407),'solid':(92,407),'absorbing':(161,407),'range':(230,407),'tint':(278,407),'saturation':(347,407),'brightness':(440,407),'antialias':(513,407),'rip':(558,407),'low pass':(601,407),
 'sharpen':(47,433),'ntsc':(117,433),'rub through':(175,433),'chroma rub':(237,433),'luma rub':(315,433)}      # one of these is on
DRAWX={'additive':(409,433),'absolute':(518,433),'fade out':(599,433),'fade in':(40,458),'fade through':(96,458),'autosize':(172,458),'smooth':(256,458),'wet':(564,458),'auto fade':(394,482)}      # these go on and off
class Problem(Exception): pass
class Studio(Hand):
    """the program's panels, by the words on them"""
    def text(s,box=(0,300,640,512)): return read(None,box)
    def find(s,label,nth=0,box=(0,300,640,512)):
        """(x,y) of the button or word on the panel; exact match first, then the start of it"""
        for t in range(2):
            T=s.text(box); m=[t for t in T if t[0]==label] or [t for t in T if t[0].startswith(label)] or [t for t in T if label in t[0]]
            if len(m)>nth: return m[nth][1:3]
            if s.x is not None and s.y>300: s.goto(s.x,max(s.y-60,320) if s.y>400 else s.y+60); time.sleep(.15)      # the pointer may cover it
        return None
    def has(s,label): return any(label in t[0] for t in s.text())
    def wait(s,label=None,gone=None,limit=60,still=.35):
        """waits until the panel shows label (or no longer shows gone), the progress bar has gone and the picture has stopped changing"""
        t0=time.time(); last=None; since=time.time(); moved=False
        while time.time()-t0<limit:
            im=grab(); b=im.tobytes()
            if b!=last: last=b; since=time.time()
            if time.time()-since>=still or (time.time()-t0>(2 if label else 4) and int((time.time()-t0)*10)%5==0):      # some panels have moving parts and are never still
                T=read(im); w=' | '.join(t[0] for t in T)
                if 'to cancel' not in w and (pointer(im) or time.time()-since>1.5) and (not label or label in w) and (not gone or gone not in w): return time.time()-t0-still
                p=pointer(im)
                if label and T and p and p[1]>380 and not moved and time.time()-since>.8: s.goto(p[0],340); moved=True      # the pointer may be hiding the word
            time.sleep(.05)
        raise Problem(f'waited {limit} s for {label or "quiet"}; the panel says: '+' | '.join(t[0] for t in s.text()))
    def press(s,label,then=None,nth=0,limit=60,b=1):
        """clicks the button with these words, and waits for the panel that has the word then"""
        p=s.find(label,nth)
        if not p: raise Problem(f'no button "{label}"; the panel says: '+' | '.join(t[0] for t in s.text()))
        for go in range(3):
            before=grab().crop((OX,OY+300,OX+640,OY+512)).tobytes(); s.click(*p,b=b); t0=time.time()
            while time.time()-t0<2:      # sometimes a click is lost while the program is still tidying up; then nothing at all changes
                time.sleep(.05)
                if grab().crop((OX,OY+300,OX+640,OY+512)).tobytes()!=before: return s.wait(then,limit=limit)
        raise Problem(f'"{label}" does nothing')
    def tap(s,label,nth=0,wait=.4):
        """a plain click on a button, for screens that are never still"""
        p=s.find(label,nth,(0,0,640,512))
        if not p: raise Problem(f'no button "{label}"')
        s.click(*p); time.sleep(wait)
    def slide(s,label,value,nth=0,span=None,near=0):
        """sets a slider to exactly value (span is needed if its ends are not marked with numbers): drags the knob close, then steps by clicking beside it. near is how far off is good enough"""
        for go in range(12):
            p=s.find(label,nth); T=s.text(); num=[t for t in T if abs(t[2]-p[1])<3 and t[1]>=p[0]-4 and t[0].split(':')[-1].strip().lstrip('-').isdigit()]
            if not num: s.move(320,480); time.sleep(.15); continue
            now=int(sorted(num,key=lambda t:t[1])[0][0].split(':')[-1]); 
            if abs(now-value)<=near: return now
            im=grab(); y=p[1]-12; px=lambda x: im.getpixel((x+OX,y+OY)); l=r=p[0]
            while px(l-1)!=(0x33,)*3 and l>1: l-=1
            while px(r+1)!=(0x33,)*3 and r<638: r+=1
            k=[x for x in range(l+3,r-2) if px(x)==(255,255,255)]; k0,k1=min(k),max(k)
            ends=[int(t[0]) for t in sorted((t for t in T if abs(t[2]-p[1])<4 and l-4<=t[1]<=r+4 and t[0].isdigit()),key=lambda t:t[1])]; lo,hi=span or (ends[0],ends[-1])
            X=l+3+(r-l-5-len(k))*(value-lo)/(hi-lo) if go==0 else (k0+(value-now)*(r-l-5-len(k))/(hi-lo))
            if go==0 or abs(value-now)>4: s.drag((k0+k1)//2,y,X+len(k)/2,y); time.sleep(.1)
            else:
                s.goto(k1+8 if value>now else k0-8,y)
                for _ in range(abs(value-now)): s.down(); time.sleep(.07); s.up(); time.sleep(.09)
            s.move(s.x,480) ; time.sleep(.15)
        raise Problem(f'could not set {label} to {value}')
    def ready(s,limit=60):
        """waits for the drawing cross, which shows when the last shape has really been drawn. The cross is black, so on dark parts it settles for a picture that stays still and shows no panel"""
        t0=since=time.time(); n=0; last=None
        while time.time()-t0<limit:
            im=grab(); b=im.tobytes(); n=n+1 if cross(im) else 0
            if b!=last: last=b; since=time.time()
            if n>=3: return time.time()-t0
            if time.time()-since>1.2 and not read(im,(0,490,640,512)): return since-t0
            time.sleep(.04)
        raise Problem('the drawing cross did not come back')
    def start(s,op='Line Draw',tool=None):
        """picks an area tool and starts an operation that draws on the picture"""
        if tool: s.click(*TOOL[tool]); time.sleep(.1)
        p=s.find(op)
        if not p: raise Problem(f'no button "{op}"')
        s.click(*p); s.ready(); s.sync()
    def finish(s,panel=None):
        """leaves drawing with the right button"""
        s.click(s.x,s.y,3); return s.wait(panel)
    def whole(s,op,panel=None):
        """does an operation to the whole picture. In the Paint panel the program then waits for more, so this also leaves drawing"""
        s.click(*TOOL['entire']); p=s.find(op); s.click(*p); time.sleep(.3); s.quiet()
        if not s.text((0,490,640,512)): s.click(s.x,s.y,3)
        return s.wait(panel)
    def quiet(s,still=.4,limit=60):
        """waits until the picture stops changing"""
        t0=since=time.time(); last=None
        while time.time()-t0<limit:
            b=grab().tobytes()
            if b!=last: last=b; since=time.time()
            if time.time()-since>=still: return time.time()-t0-still
            time.sleep(.05)
        raise Problem('the picture never stops changing')
    def stroke(s,pts,pace=1.0): s.path(pts,pace); return s.ready()
    def box(s,x,y,x2,y2): s.drag(x,y,x2,y2); return s.ready()
    def points(s,pts,last=3):
        """clicks each point with the left button and the last with the right: polygons, splines and arcs"""
        for q in pts[:-1]: s.click(*q)
        s.click(*pts[-1],b=last); return s.ready()
    def pal(s,cell,rgb,b=1,near=2):
        """in the Palette screen: selects one of the 256 cells (0-255) with button b (1 foreground, 3 background) and sets its colour"""
        box=(528,264,584,280) if b==1 else (584,264,640,280)
        for go in range(6):      # the first click after the screen opens is often lost
            s.click(10+20*(cell%32),7+21*(cell//32),b); time.sleep(.2)
            if ''.join(t[0] for t in s.text(box)).replace(' ','').endswith(f'C={cell}'): break
        else: raise Problem(f'palette cell {cell} was not selected: {s.text(box)}')
        for y,v in zip((189,207,225),rgb):
            for go in range(8):
                n=[t for t in s.text((302,y-7,358,y+8)) if t[0].isdigit()]; im=grab(); k=[x for x in range(57,299) if im.getpixel((x+OX,y+OY))[:3]<(40,40,40)]
                if not n or not k: s.goto(330,240); time.sleep(.1); continue
                now=int(n[0][0])
                if abs(now-v)<=near: break
                m=sum(k)/len(k); X=59+(v/255)*237 if go==0 else m+(v-now)*237/255
                if go==0 or abs(v-now)>4: s.drag(m,y,X,y); time.sleep(.1)
                else:
                    s.goto(m+12 if v>now else m-12,y)
                    for _ in range(abs(v-now)): s.down(); time.sleep(.07); s.up(); time.sleep(.09)
                    time.sleep(.1)
            else: raise Problem(f'palette colour {cell} stuck at {now}, wanted {v}')
    def fill(s,x,y,t,n=12):
        """types t into a text box at x,y after clearing it"""
        s.click(x,y)
        for _ in range(n): s.key('BackSpace')
        s.type(t); s.key('Return'); time.sleep(.2)
    def lit(s,x,y):
        """is the button here on? its words are green then"""
        im=grab(); return any(im.getpixel((OX+x+i,OY+y+j))==(0,255,0) for i in range(-16,17) for j in range(-9,10))
    def modes(s,panel,one,extra,name,on):
        """in the Paint panel: opens Draw Mode or Fill Mode, picks one mode, and leaves exactly the switches in on lit"""
        s.press(panel,'IM R/t Draw Modes'); s.click(*one[name]); s.goto(320,503); time.sleep(.15)
        if not s.lit(*one[name]): raise Problem(f'{panel} {name} did not come on (does it need a brush, range or secondary?)')
        for k,q in extra.items():
            if s.lit(*q)!=(k in on): s.click(*q); s.goto(320,503); time.sleep(.15)
            if s.lit(*q)!=(k in on): raise Problem(f'{panel} switch {k} did not change')
    def fillmode(s,name,on=(),hot=None,warp=None,angle=None):
        """hot=(x,y) from 0 to 32 is the bright spot of a radial fill, 16 the middle"""
        s.modes('Fill Mode',FILL,FILLX,name,on)
        if hot: s.slide('X Hot:',hot[0]); s.slide('Y Hot:',hot[1])
        if warp is not None: s.slide('Warp%',warp)
        if angle is not None: s.fill(475,477,str(angle),4)
        s.press('Done','IM R/t Paint')
    def drawmode(s,name,on=('auto fade',),smear=None,fade=None):
        s.modes('Draw Mode',DRAW,DRAWX,name,on)
        if smear is not None: s.slide('Smear amount:',smear)
        if fade is not None: s.slide('Fade length',fade)
        s.press('Done','IM R/t Paint')
    def paint(s):
        """opens the Paint panel; it's grey until there's a picture"""
        if not s.has('IM R/t Paint'): s.main(); s.press('Paint','IM R/t Paint')
    def _each(s,op,tool,shapes):
        s.start(op,tool); t=0
        for pts in shapes: s.area(tool,pts); t+=s.ready()
        s.finish('IM R/t Paint'); return round(t,2)
    def draw(s,tool,*shapes):
        """draws one or more lines or outlines with the brush: draw('freehand',[(x,y),...],...). Gives the seconds the program spent on them"""
        return s._each('Line Draw',tool,shapes)
    def fillarea(s,tool,*shapes):
        """fills one or more areas in the current fill mode; fillarea('entire') fills the whole picture, right to its edges"""
        if tool=='entire': s.click(*TOOL[tool]); s.press('Area Fill'); time.sleep(.3); t0=time.time(); s.quiet(); s.goto(320,340); return round(time.time()-t0,2)
        return s._each('Area Fill',tool,shapes)
    def blend(s,name='Peak'):
        """in the Paint panel: how soft edges are: No, Peak (softest), Long, Edge or Short. It works on brushes and fills that are set to be see-through"""
        s.press('Set Blend','IM R/t Blend'); s.press(name,'IM R/t Blend'); s.press('Done','IM R/t Paint')
    def airbrush(s,size,rgb):
        """a soft round brush"""
        s.brush(size,size,rgb); s.blend('Peak'); s.drawmode('brush',('auto fade','absolute'))
    def pen(s,size,rgb):
        """a hard round brush"""
        s.brush(size,size,rgb); s.drawmode('brush',('auto fade',))
    def undo(s):
        """takes back the last thing; doing it twice brings it back again"""
        s.click(*TOOL['undo']); time.sleep(.2); s.quiet()
    def write(s,words,x,y,font='CGTimes',size=48):
        """in the Paint panel: makes a brush out of words in the brush colour and stamps it with its middle at x,y. The brush stays that way afterwards"""
        s.press('Fonts') ; t0=time.time()
        while not s.has('Choose Font') and time.time()-t0<15: time.sleep(.1)
        for x0,y0,v in((400,408,font),(610,408,str(size))):
            s.click(x0,y0); [s.key('BackSpace') for _ in range(16 if v==font else 5)]; s.type(v); s.key('Return'); time.sleep(.6)
        s.click(68,493); t0=time.time()
        while not s.has('Text Entry') and time.time()-t0<15: time.sleep(.1)
        time.sleep(.3); s.type(words); s.key('Return'); time.sleep(.5); s.wait('IM R/t Paint'); s.drawmode('brush',('auto fade',)); s.draw('freehand',[(x,y)])
    def range(s,n,second=False):
        """in the Paint panel: chooses colour range 1-10 for fills and range brushes"""
        s.press('2nd Range' if second else 'Range'); s.click(320,18+40*(n-1)); time.sleep(.3); s.wait('IM R/t Paint')
    def gradient(s,stops,store=True):
        """in the Paint panel: makes a colour range out of [(cell 0-255,(r,g,b)),...] and stores it as the current range"""
        s.tap('Palette',wait=.5); t0=time.time()
        while not s.has('HueSp') and time.time()-t0<15: time.sleep(.1)      # this screen is never still, so wait() is no use here
        for (c,v),(d,w) in zip(stops,stops[1:]): s.pal(c,v,1); s.pal(d,w,3); s.tap('Sprd')
        if store: s.click(280,255); time.sleep(.3)
        s.leavepalette()
    def leavepalette(s):
        for _ in range(5):
            s.tap('Done',wait=.8)
            if s.has('IM R/t Paint') or not s.has('HueSp'): break      # a click here is sometimes lost
        s.wait('IM R/t Paint')
    def rgb(s,rgb,near=3):
        for c,v in zip(('Red:','Green:','Blue:'),rgb): s.slide(c,v,near=near)
    def brush(s,w,h,rgb,oval=True):
        """in the Paint panel: makes a plain brush of this size and colour"""
        s.press('Set Brush','IM R/t Brush'); s.fill(80,450,str(w),4); s.fill(190,450,str(h),4)
        s.rgb(rgb)
        if s.lit(516,457)!=oval: s.click(516,457)
        s.press('Done','IM R/t Paint')
    def new(s,w,h,rgb,target='New Buffer',x=0):
        """makes an empty picture"""
        s.main(); s.press('Buffers','IM R/t Buffers'); s.press('New','IM R/t New Buffer'); s.press('Custom','IM R/t New'); s.fill(65,415,str(w),5); s.fill(168,415,str(h),5)
        if not s.lit(510,421): s.click(510,421); time.sleep(.2)
        s.press('Done','Red:')
        s.rgb(rgb)
        s.press('Done'); 
        if s.has('Buffer Target'): s.press(target,'IM R/t Buffers')
        s.press('Done','File I/O')
    def display(s,mode='Hi-Res HAM',dither=None):
        """'Hi-Res 256 Col' or 'Hi-Res HAM', and how much to dither (0-63)"""
        s.main(); s.press('Display','IM R/t Display'); s.press('Select Mode','AGA Modes'); m=[t for t in s.text() if t[0]==mode.split(' ',1)[1]]
        if m: s.click(*m[0][1:3]); s.wait()
        if dither is not None: s.slide('Dither:',dither,span=(0,63))
        s.press('Done','IM R/t Display'); s.press('Done','File I/O')
    def main(s):
        """goes back to the main panel from anywhere that can be left with the right button, Done, Cancel or Continue"""
        t0=time.time()
        while s.x is None and not (s.has('File I/O') and s.has('Setup')) and time.time()-t0<15: time.sleep(.3)      # just started: the emulator's own message covers part of the panel for some seconds
        for _ in range(8):
            if s.has('File I/O') and (s.has('Process') or s.has('Setup')): return
            if s.has('from Blend') and s.has('Custom'): s.press('Custom'); continue      # this panel has no Cancel, but the next one has
            if s.has('Proceed without saving'): s.press('Proceed without saving'); continue
            if s.has('Click Here To Return'): s.press('Click Here To Return'); continue
            if not s.text((0,490,640,512)):      # the right button leaves drawing in the Paint panel, Escape leaves an area in the others
                s.click(320 if s.x is None else s.x,300 if s.y is None else s.y,3) if _%2==0 else s.key('Escape'); time.sleep(.3); s.quiet(); continue
            d=[k for k in('CANCEL','Cancel','Continue','Done') if s.find(k)] or (['Exit'] if s.has('IM R/t Morph') else [])
            if not d: raise Problem('no way back to the main panel from: '+' | '.join(t[0] for t in s.text()))
            s.press(d[min(_//2,len(d)-1)])      # on a few panels Cancel doesn't leave, but Done does
        raise Problem('could not get back to the main panel')
    def combine(s,*on):
        """how the next area joins the one before: union, exclude (all but the area), intersection, complement (either but not both). These stay on
        until switched off, so this sets all four; combine() is back to normal"""
        for k in('union','exclude','intersection','complement'):
            x,y=TOOL[k]; lit=lambda: any(grab().getpixel((OX+x+i,OY+y+j))==(0x33,0x33,255) for i in range(-9,10,3) for j in range(-7,8,2))
            if lit()!=(k in on):
                s.click(x,y); s.goto(320,503); time.sleep(.15)
                if lit()!=(k in on): raise Problem(f'{k} did not change')
    def area(s,tool,pts):
        """draws an area: tool is a name from TOOL (already picked), pts is [(x,y),(x2,y2)] for the ones that are dragged"""
        if tool in('freehand','dotted'): s.path(pts) if len(pts)>1 else s.click(*pts[0])
        elif tool in('polygon','spline','arc'):
            for q in pts[:-1]: s.click(*q)
            s.click(*pts[-1],b=3)
        elif tool in('colour','flood'): s.click(*pts[0])
        else: s.drag(*pts[0],*pts[1])
    def effect(s,group,name,tool='entire',pts=(),sets=(),limit=120,look=None):
        """Process > group > name on an area, and back to the main panel. sets is a list of (slider,value), of button names and of functions, done
        in order on whatever settings the effect asks for, before or after the area. look is called with the settings panel on show. Says how many seconds the effect took"""
        s.main(); s.press('Process','R,G,B Corr')
        if group: s.press(group)
        if not s.find(name) and s.has('IM R/t Effects'): s.click(594,492); s.wait()
        s.click(*TOOL[tool]); time.sleep(.1); p=s.find(name)
        if not p: raise Problem(f'no effect "{name}" in {group}')
        home=s.text((0,496,640,512))[0][0]; s.click(*p); t0=time.time(); drawn=tool=='entire'; time.sleep(.25)
        while True:
            s.quiet(.35,limit); T=s.text((0,496,640,512))
            if not T:
                if drawn: s.click(s.x,s.y,3); continue
                s.area(tool,pts); drawn=True; t0=time.time(); time.sleep(.25); continue
            if T[0][0]==home: break
            for q in sets:
                if callable(q): q()
                elif isinstance(q,str): s.press(q)
                else: s.slide(*q)
            if look: look(name)
            s.tap('Done' if s.find('Done') else 'Continue',wait=.1); t0=time.time(); time.sleep(.25)
        d=time.time()-t0-.35; s.main(); return round(d,2)
    def clip(s,tool,pts,target='New As Secondary'):
        """cuts an area out of the picture into a new one of its own, and says what it's for: 'New As Secondary', 'New As Brush', 'New As Blend' or 'New Buffer'"""
        s.main(); s.press('Process','R,G,B Corr'); s.press('Clipping'); s.click(*TOOL[tool]); s.click(*s.find('Clip Region')); time.sleep(.3); s.quiet(); s.area(tool,pts); time.sleep(.3); s.quiet()
        s.press('Done'); s.press(target); s.main()
    def compose(s,group,name,tool=None,pts=(),sets=(),limit=120):
        """Compose > group > name, which puts the secondary picture into the area; then back to the main panel. Combine takes one point"""
        s.main(); s.press('Compose'); s.press(group)
        if tool: s.click(*TOOL[tool])
        home=s.text((0,496,640,512))[0][0]; s.click(*s.find(name)); time.sleep(.3); drawn=tool=='entire'; t0=time.time()
        while True:
            s.quiet(.35,limit); T=s.text((0,496,640,512))
            if not T:
                if drawn: raise Problem(f'{name} does not finish')
                s.click(*pts[0]) if not tool else s.area(tool,pts); drawn=True; t0=time.time(); time.sleep(.3); continue
            if T[0][0]==home: break
            for q in sets: q() if callable(q) else s.press(q) if isinstance(q,str) else s.slide(*q)
            s.tap('Done' if s.find('Done') else 'Continue',wait=.3)
        d=time.time()-t0-.35; s.main(); return round(d,2)
    def request(s,path):
        """fills in the file requester with a whole path and presses OK"""
        t0=time.time()
        while not s.has('Drawer'):
            if time.time()-t0>20: raise Problem('no file requester')
            time.sleep(.1)
        d,_,n=path.rpartition(':') if '/' not in path else path.rpartition('/'); d+=':' if '/' not in path else ''
        for label,v in(('Drawer',d),('File',n)):
            q=s.find(label,0,(0,436,88,488)); now=''.join(t[0] for t in s.text((0,300,520,512)) if t[1]>95 and abs(t[2]-q[1])<4)
            if label=='Drawer' and now==v: continue
            s.click(500,q[1])      # the text cursor can hide a letter, so this always clears a bit more than it can see
            for _ in range(len(now)+2): s.key('BackSpace')
            s.type(v); s.key('Return'); time.sleep(.5)
            if not s.has('Drawer'): return
        s.tap('OK')
    def load(s,path,target='New Buffer',limit=60):
        """loads a picture by the File I/O panel; says how long the loading took"""
        s.main(); s.press('File I/O','Load Image File'); s.tap('Load Image File',wait=.8); s.request(path); t0=time.time(); time.sleep(.5); s.wait(limit=limit); d=time.time()-t0
        w=[t[0] for t in s.text((0,386,640,512))]
        if 'IM R/t Message' in ' '.join(w): s.press('Continu'); raise Problem(f'could not load {path}: '+' | '.join(w))
        if s.has('Buffer Target'): s.press(target)
        if s.has('Load Mask'): s.press('Done','File I/O')
        return d
    def name(s):
        """on the main panel: the name of the primary picture"""
        return ''.join(t[0] for t in s.text((0,484,140,498)))
    def chosen(s):
        """on that same screen: the name of the picture that Select would take"""
        return ''.join(t[0] for t in s.text((172,395,420,406))).strip()
    def pick(s,name):
        """on the screen with small pictures of everything loaded: chooses one by name. Refuses if two have the name, because it can't tell them apart"""
        t0=time.time(); tries=0
        while time.time()-t0<20:
            p=[t for t in s.text((0,12,620,380)) if t[0]==name]
            if len(p)>1: raise Problem(f'{len(p)} pictures are called {name}: rename or kill one first')
            if p:
                s.click(p[0][1],p[0][2]-40); time.sleep(.3); s.quiet()
                if s.chosen()!=name: continue      # the click was lost, and Select would take another picture
                s.press('Select'); return
            tries+=1
            if tries>2:      # twelve are shown at a time, so scroll down. The arrow can't be seen at the edge, so start from where it can
                s.goto(560,300); s.move(628,254); time.sleep(.1); s.down(); time.sleep(.11); s.up(); time.sleep(.1); s.move(560,300); s.quiet()
            time.sleep(.2)
        raise Problem(f'no picture called {name}')
    def savetype(s,name='PMBC exact'):
        """in the File I/O panel: picks the kind of file to save, from a list that has to be scrolled"""
        s.press('Set Save Type','Select Image Output Type')
        for _ in range(30):
            p=[t for t in s.text((14,404,420,482)) if t[0].startswith(name)]
            if p: s.click(*p[0][1:3]); break
            s.click(436,474); time.sleep(.1)
        else: raise Problem(f'no save type {name}')
        time.sleep(.2); s.press('Done','Save Image File')
        if not s.has(name): raise Problem(f'the save type did not become {name}')
    def save(s,path,kind='PMBC exact',limit=60):
        """saves the picture by the File I/O panel; gives the seconds it took"""
        s.main(); name=s.name(); s.press('File I/O','Load Image File')
        if not s.has(kind): s.savetype(kind)
        s.tap('Save Image File'); t0=time.time()
        while not s.has('Drawer') and time.time()-t0<20:
            if any('Select Image' in t[0] for t in s.text((150,0,500,16))): s.pick(name)      # it asks which one when several pictures are loaded
            time.sleep(.2)
        s.request(path); t0=time.time(); time.sleep(.5)
        while time.time()-t0<limit:
            s.quiet()
            if s.has('Replace'): s.press('Replace'); t0=time.time(); continue
            if s.has('Load Image File'): break
            if s.has('Done') or s.has('Continue'): s.press('Done' if s.find('Done') else 'Continue'); continue
            time.sleep(.1)
        d=time.time()-t0-.4; s.press('Done','File I/O'); return round(d,1)
    def rexx(s,*lines,limit=100):
        """runs script commands in the program (from the main panel) and gives [(command,return code,answer,seconds)]; needs loop.rexx running, as boot.sh sets up"""
        n='%.0f'%(time.time()*100); d=D+'/im/'; open(d+'cmd/x.txt','w').write('\n'.join(lines)+'\n'); open(f'{d}cmd/{n}','w').write(f'RX S:x.rexx SYS:cmd/x.txt >>SYS:out/{n}.log\n')
        open(d+'cmd/go.tmp','w').write(n+'\n'); os.rename(d+'cmd/go.tmp',d+'cmd/go'); t0=time.time()
        while not os.path.exists(f'{d}out/{n}.done'):
            if time.time()-t0>limit: raise Problem('script not finished: '+' ; '.join(lines))
            time.sleep(.1)
        out=[l.split('|') for l in open(f'{d}out/{n}.log',encoding='latin-1').read().splitlines()]
        return [(o[0].strip(),o[1].replace('rc','').strip(),o[2].strip(),float(o[3])) if len(o)==4 else tuple(o) for o in out]
def pids(): return [int(p) for p in open(D+'/pids').read().split()]
_lock=None
def awake(on):
    """wakes or pauses the emulator; only one program at a time may hold the mouse"""
    global _lock
    import fcntl,signal
    if on:
        _lock=open(D+'/lock','w')
        try: fcntl.flock(_lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
        except OSError: raise SystemExit('something else is using the mouse already')
    os.kill(pids()[1],signal.SIGCONT if on else signal.SIGSTOP)
    if not on and _lock: _lock.close(); _lock=None
def cli(a):
    awake(1); h=Studio()
    try:
        for c in a:
            k,_,v=c.partition(':')
            if k in('type','key'): getattr(h,k)(v)
            elif k=='where': print(pointer(),(h.x,h.y))
            elif k=='wait': time.sleep(float(v))
            elif k in('down','up'): getattr(h,k)(int(v or 1)); time.sleep(.15)
            elif k=='shot': grab().crop((OX,OY,752,572)).save(f'{D}/shots/{v}.png')
            elif k=='read': print('\n'.join(f'{x:4},{y:3} {c} {t}' for t,x,y,c in read()))
            elif k=='press': h.press(*v.split('>'))
            elif k=='slide': l,n=v.split('='); h.slide(l,int(n))
            elif k=='until': h.wait(v or None)
            elif k=='path': n=[float(z) for z in v.split(',')]; h.path(list(zip(n[::2],n[1::2])))
            else: getattr(h,k)(*[float(n) for n in v.split(',')] if v else [])
    finally: h.close(); awake(0)
if __name__=='__main__': cli(sys.argv[1:])
