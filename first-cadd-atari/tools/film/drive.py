#!/usr/bin/env python3
"""Mouse and keyboard on hidden display :306, paced by the emulated frames of the AVI while one is being recorded.
Positions are Atari screen pixels. Commands: home  m:X,Y  c:X,Y[,B]  k:NAME  t:TEXT  w:SECONDS  s:NAME
rec:NAME / stop (record clips/NAME.avi), ev:TEXT (log an event with its frame number)"""
import ctypes,math,os,struct,subprocess,sys,time,json
W=os.environ.get('FC_WORK',os.path.expanduser('~/work/first-cadd-atari')); RUN=W+'/run'; DISP=':306'; FPS=71.0
X=ctypes.CDLL('libX11.so.6'); T=ctypes.CDLL('libXtst.so.6'); P=ctypes.c_void_p
X.XOpenDisplay.restype=P; X.XFlush.argtypes=[P]; X.XStringToKeysym.restype=ctypes.c_ulong; X.XKeysymToKeycode.argtypes=[P,ctypes.c_ulong]; X.XKeysymToKeycode.restype=ctypes.c_ubyte
T.XTestFakeMotionEvent.argtypes=[P,ctypes.c_int,ctypes.c_int,ctypes.c_int,ctypes.c_ulong]; T.XTestFakeButtonEvent.argtypes=[P,ctypes.c_uint,ctypes.c_int,ctypes.c_ulong]; T.XTestFakeKeyEvent.argtypes=[P,ctypes.c_uint,ctypes.c_int,ctypes.c_ulong]
d=X.XOpenDisplay(DISP.encode())
if not d: sys.exit('no display '+DISP)
class Clock:
    """frames written to the AVI so far; without a recording, real time"""
    def __init__(s): s.path=None
    def start(s,path): s.path=path; s.f=None; s.n=0; s.at=None; s.last=None
    def frames(s):
        # unbuffered: Hatari writes a chunk's header with size 0 and patches it afterwards
        if s.f is None:
            try: s.f=os.open(s.path,os.O_RDONLY)
            except OSError: return 0
        if s.at is None:
            i=os.pread(s.f,1<<16,0).find(b'movi')
            if i<0: return 0
            s.at=i+4
        size=os.fstat(s.f).st_size; known=(b'00dc',b'00db',b'01wb')
        while s.at+8<=size:
            h=os.pread(s.f,8,s.at); cid=h[:4]; n=struct.unpack('<I',h[4:])[0]
            if cid not in known or not n or s.at+8+n+4>size: break
            if os.pread(s.f,4,s.at+8+n) not in known+(b'idx1',): break
            if cid!=b'01wb': s.n+=1; s.last=(s.at+8,n)
            s.at+=8+n
        return s.n
    def png(s):
        s.frames(); return os.pread(s.f,s.last[1],s.last[0]) if s.last else b''
    def image(s):
        from PIL import Image
        import io
        return Image.open(io.BytesIO(s.png()))
    def idle(s,still=14,limit=15):
        """until the picture has not changed for a while: the program is waiting for input again"""
        if not s.path: return
        t0=s.frames(); old=s.png(); since=t0
        while True:
            time.sleep(.02); n=s.frames(); new=s.png()
            if new!=old: old=new; since=n
            if n-since>=still or n-t0>limit*FPS: return
    def wait(s,sec):
        if not s.path: time.sleep(sec); return
        target=s.frames()+max(1,round(sec*FPS))+2; t0=time.time()
        while s.frames()<target:
            time.sleep(.004)
            if time.time()-t0>1200: sys.exit('the recording stopped growing')
C=Clock()
def fifo(cmd):
    fd=os.open(RUN+'/fifo',os.O_WRONLY|os.O_NONBLOCK); os.write(fd,(cmd+'\n').encode()); os.close(fd)
def rec(name):
    p=f'{W}/clips/{name}.avi'
    if os.path.exists(p): os.unlink(p)
    fifo('hatari-option --avi-file '+p); time.sleep(.4); fifo('hatari-shortcut recanim')
    C.start(p); t0=time.time()
    while C.frames()<8:
        time.sleep(.05)
        if time.time()-t0>600: sys.exit('no recording')
def stop():
    if not C.path: return 0
    n=C.frames(); fifo('hatari-shortcut recanim'); time.sleep(1.0); n=C.frames(); C.path=None; return n
SHIFTED=dict(zip('~!@#$%^&*()_+{}|:"<>?',"`1234567890-=[]\\;',./"))
NAMES={' ':'space','`':'grave','-':'minus','=':'equal','[':'bracketleft',']':'bracketright','\\':'backslash',';':'semicolon',"'":'apostrophe',',':'comma','.':'period','/':'slash'}
def code(n): return X.XKeysymToKeycode(d,X.XStringToKeysym(NAMES.get(n,n).encode()))
def raw(n,on): T.XTestFakeKeyEvent(d,code(n),on,0); X.XFlush(d)
def key(s,gap=.07):
    *m,k=s.split('+')
    for i in m: raw(i,1); C.wait(.06)
    raw(k,1); C.wait(.06); raw(k,0); C.wait(gap)
    for i in reversed(m): raw(i,0); C.wait(.05)
def typ(t,gap=.09):
    for c in t:
        if c in SHIFTED: key('Shift_L+'+NAMES.get(SHIFTED[c],SHIFTED[c]),gap)
        elif c.isupper(): key('Shift_L+'+c.lower(),gap)
        else: key(c,gap)
POSF=RUN+'/position'
def put(x,y): T.XTestFakeMotionEvent(d,-1,round(x),round(y),0); X.XFlush(d)
def pos():
    try: return tuple(map(float,open(POSF).read().split()))
    except Exception: return (0,0)
def save(x,y): open(POSF,'w').write(f'{x} {y}')
def move(x,y,t=None):
    x0,y0=pos(); L=math.hypot(x-x0,y-y0)
    if L<.5: return
    t=t or (.22+.17*math.log2(1+L/16)); n=max(2,int(t*35))
    for i in range(1,n+1):
        u=i/n; e=u*u*(3-2*u); bow=math.sin(math.pi*e)*min(9,L*.04)
        put(x0+(x-x0)*e-(y-y0)/L*bow,y0+(y-y0)*e+(x-x0)/L*bow); C.wait(t/n)
    put(x,y); save(x,y); C.wait(.1)
def home():
    # only while recording: two full sweeps inside the window leave the Atari's pointer at 0,0 with ours
    for k in range(2):
        for x,y in [(639,399),(0,0)]:
            x0,y0=pos()
            for i in range(1,17): put(x0+(x-x0)*i/16,y0+(y-y0)*i/16); C.wait(.05)
            save(x,y); C.wait(.4)
def btn(b,on): T.XTestFakeButtonEvent(d,b,on,0); X.XFlush(d)
def press(b=1): btn(b,1); C.wait(.14); btn(b,0); C.wait(.12)
def shot(n): subprocess.run(['import','-display',DISP,'-window','root','-crop','640x400+0+0','+repage',f'{W}/shots/{n}.png'],check=True,timeout=60)
def do(c):
    k,_,a=c.partition(':'); v=[float(q) for q in a.split(',')] if k in('m','c','w') else []
    if k=='home': home()
    elif k=='m': move(*v[:2])
    elif k=='c': move(*v[:2]); C.wait(.12); press(int(v[2]) if len(v)>2 else 1)
    elif k=='k': key(a)
    elif k=='t': typ(a)
    elif k=='w': C.wait(v[0])
    elif k=='s': shot(a)
    else: sys.exit('what is '+c)
    C.wait(.04)
if __name__=='__main__':
    for c in sys.argv[1:]: do(c)
