#!/usr/bin/env python3
"""emu.py - drives DynaCADD in Hatari in emulated time.
Hatari writes one picture per Atari screen refresh into an AVI while it runs. The clock here is the number of pictures in that
file, so a busy host makes the take slower to make, but not different. Every action is logged with its picture number.
usage: emu.py AVI LOG CMD...   (commands as in the workshop's drive.py, see do())"""
import ctypes,json,math,os,struct,sys,time
W=os.path.expanduser('~/work/dynacadd-atari'); DISP=':324'; FPS=71.0
X=ctypes.CDLL('libX11.so.6'); T=ctypes.CDLL('libXtst.so.6'); P=ctypes.c_void_p
X.XOpenDisplay.restype=P; X.XFlush.argtypes=[P]; X.XSync.argtypes=[P,ctypes.c_int]; X.XStringToKeysym.restype=ctypes.c_ulong
X.XKeysymToKeycode.argtypes=[P,ctypes.c_ulong]; X.XKeysymToKeycode.restype=ctypes.c_ubyte
T.XTestFakeMotionEvent.argtypes=[P,ctypes.c_int,ctypes.c_int,ctypes.c_int,ctypes.c_ulong]
T.XTestFakeButtonEvent.argtypes=[P,ctypes.c_uint,ctypes.c_int,ctypes.c_ulong]
T.XTestFakeKeyEvent.argtypes=[P,ctypes.c_uint,ctypes.c_int,ctypes.c_ulong]
SHIFTED=dict(zip('~!@#$%^&*()_+{}|:"<>?',"`1234567890-=[]\\;',./"))
NAMES={' ':'space','`':'grave','-':'minus','=':'equal','[':'bracketleft',']':'bracketright','\\':'backslash',';':'semicolon',"'":'apostrophe',',':'comma','.':'period','/':'slash'}
KNOWN=(b'00dc',b'01wb',b'ix00',b'ix01',b'idx1',b'JUNK',b'RIFF',b'LIST')
class Avi:
    """follows the growing AVI: index of picture -> offset, size"""
    def __init__(s,path):
        s.f=open(path,'rb',buffering=0); s.idx=[]; s.off=None
        d=b''
        while s.off is None:
            s.f.seek(0); d=s.f.read(65536); i=d.find(b'movi')
            if i>=0: s.off=i+4
            else: time.sleep(.2)
    def n(s):
        end=os.fstat(s.f.fileno()).st_size
        while s.off+8<=end:
            s.f.seek(s.off); h=s.f.read(8)
            if len(h)<8: break
            if h[:4] in(b'RIFF',b'LIST'): s.off+=12; continue     # after 1 GB the file goes on in a new section
            if h[:4] not in KNOWN: break
            size=struct.unpack('<I',h[4:])[0]; nxt=s.off+8+size
            if not size or nxt+8>end: break      # the size is filled in after the data
            s.f.seek(nxt)
            if s.f.read(4) not in KNOWN: break
            if h[:4]==b'00dc': s.idx.append((s.off+8,size))
            s.off=nxt
        return len(s.idx)
    def png(s,i):
        s.n(); o,z=s.idx[i]; s.f.seek(o); return s.f.read(z)
class Emu:
    def __init__(s,avi,log=None,speed=1.0):
        s.avi=Avi(avi); s.d=X.XOpenDisplay(DISP.encode()); assert s.d,'no display'
        s.pf=W+'/run/pos'; s.log=open(log,'a') if log else None; s.speed=speed
        try: s.p=tuple(map(float,open(s.pf).read().split()))
        except Exception: s.p=(0.,0.)
    def note(s,**k):
        if s.log: s.log.write(json.dumps(dict(k,f=s.avi.n()))+'\n'); s.log.flush()
    def until(s,n):
        t=time.time()
        while s.avi.n()<n:
            time.sleep(.004)
            if time.time()-t>240: sys.exit('the emulator stands still')
    def wait(s,sec): s.until(s.avi.n()+max(1,round(sec*FPS)))
    def put(s,x,y): T.XTestFakeMotionEvent(s.d,-1,round(x),round(y),0); X.XSync(s.d,0)
    def move(s,x,y,t=None):
        # quick hops here; the visible travel is drawn in the edit from the logged positions
        x0,y0=s.p; L=math.hypot(x-x0,y-y0)
        if L<1: return
        s.wait(.1); s.note(a='move0',x=x0,y=y0); n=max(2,math.ceil(L/90))
        for i in range(1,n+1): s.put(x0+(x-x0)*i/n,y0+(y-y0)*i/n); s.wait(.035)
        s.p=(x,y); open(s.pf,'w').write(f'{x} {y}'); s.wait(.14); s.note(a='move1',x=x,y=y,x0=x0,y0=y0)
    def home(s):
        x,y=s.p
        for tx,ty in((0,399),(0,0),(0,399),(639,399),(320,200)):
            for i in range(8): s.put(x+(tx-x)*(i+1)/8,y+(ty-y)*(i+1)/8); s.wait(.03)
            x,y=tx,ty; s.wait(.12)
        s.p=(x,y); open(s.pf,'w').write(f'{x} {y}')
    def btn(s,b,on): T.XTestFakeButtonEvent(s.d,b,on,0); X.XSync(s.d,0)
    def click(s,b=1,t=.11): s.note(a='click',b=b,x=s.p[0],y=s.p[1]); s.btn(b,1); s.wait(t); s.btn(b,0); s.wait(.12)
    def code(s,n): return X.XKeysymToKeycode(s.d,X.XStringToKeysym(NAMES.get(n,n).encode()))
    def raw(s,n,on): T.XTestFakeKeyEvent(s.d,s.code(n),on,0); X.XSync(s.d,0)
    def key(s,k,hold=.07,gap=.07):
        *m,k=k.split('+')
        for i in m: s.raw(i,1); s.wait(.05)
        s.raw(k,1); s.wait(hold); s.raw(k,0); s.wait(gap)
        for i in reversed(m): s.raw(i,0); s.wait(.04)
    def typ(s,t):
        s.note(a='type',t=t)
        for c in t:
            if c in SHIFTED: s.key('Shift_L+'+NAMES.get(SHIFTED[c],SHIFTED[c]))
            elif c.isupper(): s.key('Shift_L+'+c.lower())
            else: s.key(c)
    def image(s):
        from PIL import Image
        import io
        return Image.open(io.BytesIO(s.avi.png(s.avi.n()-1))).convert('L')
    def lit(s,x,y):
        x=round((x-16)/32)*32+16; y=[k for k in(31,54,78,109,133,157,181,205,234,258,282,312,336,360,384) if abs(k-y)<9][0]
        im=s.image().crop((x-12,y-8,x+12,y+6)); px=im.tobytes(); return sum(v<128 for v in px)/len(px)>.5
    def icon(s,x,y):
        # an icon that has to turn dark; the first press after a redraw is sometimes lost
        s.move(x,y)
        for k in range(7):
            s.click(); s.wait(.6+.3*k); 
            if s.lit(x,y): s.note(a='lit',x=x,y=y,tries=k+1); return
        s.shot('stuck'); sys.exit(f'icon {x},{y} stays unlit')
    def value(s,x,y,v):
        # a number icon: press, type into the calculator, Return; it must be dark afterwards
        for k in range(4):
            s.move(x,y); s.click(); s.wait(1); s.typ(v); s.wait(.6); s.key('Return'); s.wait(1.2)
            if s.lit(x,y): s.note(a='lit',x=x,y=y,tries=k+1); return
        s.shot('stuck'); sys.exit(f'value {x},{y} did not take')
    def shot(s,name):
        s.wait(.05); n=s.avi.n(); open(f'{W}/run/shots/{name}.png','wb').write(s.avi.png(n-1))
    def do(s,c):
        k,_,a=c.partition(':'); v=[float(q) for q in a.split(',')] if k in('m','c','d','g','w') else []
        if k=='home': s.home()
        elif k=='m': s.move(*v[:2])
        elif k=='c': s.move(*v[:2]); s.click(int(v[2]) if len(v)>2 else 1)
        elif k=='i': x,y=map(float,a.split(',')); s.icon(x,y)
        elif k=='v': x,y,z=a.split(','); s.value(float(x),float(y),z)
        elif k=='u':
            x,y=map(float,a.split(',')); n=s.avi.n()
            while not s.lit(x,y):
                s.wait(.15)
                if s.avi.n()-n>60*FPS: s.shot('stuck'); sys.exit('waited in vain for '+c)
            s.wait(.3)
        elif k=='d': s.move(*v[:2]); s.click(1,.05); s.click(1,.05)
        elif k=='down': s.btn(1,1)
        elif k=='up': s.btn(1,0)
        elif k=='k': s.key(a)
        elif k=='t': s.typ(a)
        elif k=='cmd': s.typ(a.strip()+' '); s.wait(.8)
        elif k=='p': s.key('Return'); s.wait(.8); s.typ(a); s.wait(.25); s.key('Return'); s.wait(.7)
        elif k=='w': s.wait(v[0])
        elif k=='s': s.shot(a)
        elif k=='n': print(a,s.avi.n(),flush=True)
        else: sys.exit('what is '+c)
if __name__=='__main__':
    e=Emu(sys.argv[1],sys.argv[2] if sys.argv[2]!='-' else None)
    for c in sys.argv[3:]: e.do(c)
