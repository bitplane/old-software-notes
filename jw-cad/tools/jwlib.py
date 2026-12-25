"""radlib.py - works Jw_cad in DOSBox-X on the hidden display :441 with visible mouse movement, and reads the letters on its screen"""
import base64,ctypes,math,os,random,sys,time,zlib
import numpy as np
from PIL import Image
D=os.path.expanduser('~/tmp/jw-cad-film')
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
        _d=X.XOpenDisplay(b':441')
        if not _d: raise SystemExit('display :441 is not there; start the PC first (up)')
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
import json
_G=None      # the shapes of the PC's own screen letters, 8 and 16 pixels wide and 16 high, made by showing them all in the emulator (fontpages); kept out of the repos
_M=[np.uint64(v) for v in(0x9E3779B97F4A7C15,0xC2B2AE3D27D4EB4F,0x165667B19E3779F9,0x27D4EB2F165667C5)]
def _hash(m):
    """a number for the 16 rows high cell that starts at each pixel of m"""
    w=_W[0]; h,l=m.shape; row=np.zeros((h,l-w+1),np.uint64)
    for i in range(w): row|=m[:,i:l-w+1+i]<<np.uint64(w-1-i)
    out=np.zeros((h-15,l-w+1),np.uint64)
    with np.errstate(over='ignore'):
        for r in range(16): out=out*_M[0]+(row[r:h-15+r]+_M[1])*_M[2]
    return out
_W=[8]
def words(im=None,box=(0,0,640,480),one=False):
    """pieces of text on the screen in any colour: [(text,x,y,colour)], x,y the top left of the first letter"""
    im=im or grab(); a=np.asarray(im.crop(box)).astype(np.uint32); p=a[...,0]<<16|a[...,1]<<8|a[...,2]; L={}; out=[]
    for k,w in enumerate((8,16)):
        g=_GS(k); _W[0]=w; K=np.array(sorted(g),np.uint64)
        for col in np.unique(p):
            h=_hash((p==col).astype(np.uint64))
            for y,x in np.argwhere(np.isin(h,K)): L.setdefault((box[1]+int(y),int(col)),[]).append((box[0]+int(x),w,g[int(h[y,x])]))
    for (y,col),cs in L.items():
        cs.sort(); used=set()
        for s0 in cs:
            if s0 in used: continue
            run=[s0]; used.add(s0); e=s0[0]+s0[1]
            for c in cs:
                if c not in used and c[0]>=e and c[0]-e<=16 and (c[0]-e)%8==0: run.append(c); used.add(c); e=c[0]+c[1]
            t=''; e=run[0][0]
            for x,w,c in run: t+=' '*((x-e)//8)+c; e=x+w
            if len(run)>1 or one or run[0][1]==16 and run[0][2] not in '一ー－—―‐‥…・．，、。＿￣｜': out.append((t,run[0][0],y,'%06x'%col))
    return sorted(out,key=lambda t:(t[2],t[1]))
def _GS(k):
    global _G
    if _G is None:
        _G=[]
        for w,t in zip((8,16),json.load(open(D+'/font.json'))):
            _W[0]=w; d={}
            for c,h in t.items():
                if c not in '＿￣_~─┬┤├┴┼┃━│┌┐┘└｜|‐－―' or c=='|' and w==8: d.setdefault(int(_hash(np.unpackbits(np.frombuffer(bytes.fromhex(h),np.uint8))[:19*w].reshape(19,w)[1:17].astype(np.uint64))[0,0]),c)
            if w==8:
                d={int(_hash(np.unpackbits(np.frombuffer(bytes.fromhex(h),np.uint8)).reshape(16,8).astype(np.uint64))[0,0]):c for c,h in json.load(open(D+'/half.json')).items() if c not in '_'}
            _G.append(d)
    return _G[k]
def lines(im=None,box=(0,0,640,480)):
    L={}
    for t,x,y,_ in words(im,box): L.setdefault(y,[]).append(f'{x}:{t}')
    return [f'{y:3} '+' | '.join(L[y]) for y in sorted(L)]
class Hand:
    """the mouse and keyboard, moving at a person's speed. Positions are pixels of the program's own 640x480 screen"""
    def __init__(s,speed=1.0,seed=5):
        s.speed=speed; s.rnd=random.Random(seed); s.x,s.y=320,240
        try: s.x,s.y=map(float,open(D+'/pos.txt').read().split())
        except (OSError,ValueError): pass
    def close(s): open(D+'/pos.txt','w').write(f'{s.x} {s.y}')
    def put(s,x,y): T.XTestFakeMotionEvent(dpy(),-1,round(x*2)+1,round(y*VS[0])+1,0); X.XFlush(dpy()); s.x,s.y=x,y
    def _sync(s):
        """looks where the pointer really is: """
        im=grab(); p=arrow(im) or cross(im)
        if p and math.hypot(p[0]-s.x,p[1]-s.y)>3: s.x,s.y=p
        return p
    def move(s,x,y,pace=1.0,curve=1.0):
        x0,y0=s.x,s.y; d=math.hypot(x-x0,y-y0)
        if d<.3: return s.put(x,y)
        t=(.16+.16*math.log2(1+d/14))/s.speed/pace; n=max(3,int(t/.0165)); bend=s.rnd.uniform(-.07,.07)*d*curve; nx,ny=-(y-y0)/d,(x-x0)/d; t0=time.time(); pk=s.rnd.uniform(.9,1.15)
        for i in range(1,n+1):
            u=(i/n)**pk; e=u*u*u*(10-15*u+6*u*u); b=math.sin(math.pi*e)*bend; s.put(x0+(x-x0)*e+nx*b,y0+(y-y0)*e+ny*b)
            w=t0+t*i/n-time.time()
            if w>0: time.sleep(w)
        s.put(x,y)
    def pause(s,a=.12,b=.25): time.sleep(s.rnd.uniform(a,b)/s.speed)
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
            time.sleep(s.rnd.uniform(.02,.09)/s.speed)
def awake(on):
    """wakes the PC, or freezes it so that it uses no processor"""
    p=open(D+'/pids').read().split()
    if len(p)>1: os.kill(int(p[1]),18 if on else 19); time.sleep(.1)
class Jw(Hand):
    def top(s,im=None):
        """the message bar"""
        return ' | '.join(w[0] for w in words(im,(0,0,640,48)))
    def esc(s): s.key('Escape'); time.sleep(.3)
    def say(s,*box): print('\n'.join(lines(None,box or (124,0,640,464))))
    def k(s,keys,wait=.35):
        """single keys, one after another; 'A' is Shift and a"""
        for c in keys.split() if ' ' in keys else keys: s.key('Shift_L+'+c.lower() if len(c)==1 and c.isupper() else c); time.sleep(wait)
    def num(s,t,wait=.4): s.type(t); s.key('Return'); time.sleep(wait)
    def save(s,name,memo=()):
        s.k('q11',.5); s.key('3'); time.sleep(.5)
        if 'ファイル名入力' not in s.top(): raise Problem('save: '+s.top())
        for i in range(9): s.key('Delete'); time.sleep(.04)
        s.num(name); memo=list(memo)
        for i in range(8):
            if 'ｍｅｍｏ' not in s.top(): break
            s.type(memo.pop(0) if memo else ''); s.key('Return'); time.sleep(.5)
        for i in range(3):
            if any(t in s.top() for t in('上書','実 行')): s.key('1'); time.sleep(1.2)
        return s.top()
    def L(s,x,y): s.click(120.8+1.2315*x,462-1.2315*y); time.sleep(.25)
    def R(s,x,y): s.click(120.8+1.2315*x,462-1.2315*y,3); time.sleep(.25)
    def M(s,x,y): s.move(120.8+1.2315*x,462-1.2315*y)
    def pen(s,n=None,t=None):
        """pen 1 to 6; line type 1 to 8, or 9 for the helper line"""
        s.click(60,312); time.sleep(.4)
        if n: s.click(90,72+16*(n-1)); time.sleep(.2)
        if t: s.click(90,168+16*(t-1)); time.sleep(.2)
        s.move(300,240); time.sleep(.3)
    def dxf(s,name):
        s.k('q161',.5); s.key('3'); time.sleep(.5)
        for i in range(9): s.key('Delete'); time.sleep(.04)
        s.num(name,.6)
        for i in range(3):
            if any(t in s.top() for t in('上書','実 行')): s.key('1'); time.sleep(1.5)
        return s.top()
    def new(s):
        """a new drawing"""
        s.k('q5',.5)
        if '新規図面' not in s.top(): print('new:',s.top()); s.key('1'); time.sleep(.8)
        return s.top()
    def tell(s,*a): time.sleep(.2); print(*a,s.top())
    def file(s,name):
        """picks a file, or a folder, in the file window and confirms it"""
        for go in range(8):
            w=[w for w in words(None,(124,104,240,452)) if name.upper()==w[0].upper().split('.')[0].strip('<> ')]
            if w:
                a=lines(None,(124,0,640,32)); s.click(w[0][1]+20,w[0][2]+8); time.sleep(.6); s.move(600,470); time.sleep(.2)
                if lines(None,(124,0,640,32))==a: s.key('1'); time.sleep(.8)
                return
            s.move(600,470); s.key('Prior'); time.sleep(.4)
        raise Problem(f'{name} is not in '+str(lines(None,(124,104,240,452))))
    def load(s,name):
        s.k('q12',.5); s.file(name); time.sleep(.6); s.move(600,300); time.sleep(.3); return s.top()
    def lay(s,n,b=3):
        """button on the layer (or group) n: right = draw on it, left = change its state"""
        s.click(16+14*(n%8),362+16*(n//8),b); time.sleep(.3); s.move(400,300); time.sleep(.3)
    def group(s,n,b=3):
        s.click(95,344); time.sleep(.4); s.lay(n,b)
    def scale(s,n):
        """the scale of the group that is drawn on: 1 to n"""
        s.click(98,328); time.sleep(.4); s.num(str(n)); print('scale:',s.top())
    def name(s,t):
        s.click(30,344); time.sleep(.4); s.num(t); s.move(400,300); time.sleep(.3)
    def poly(s,*P):
        """joined lines through typed positions in real mm, from the bottom left of the sheet"""
        s.k('b31')
        for x,y in P: s.num(f'{x},{y}',.25)
        s.key('Return'); s.k('X')
    def fresh(s):
        """a new drawing, throwing away what is on the sheet"""
        s.k('X'); s.k('q5'); time.sleep(.4)
        if '1)新規' in s.top(): s.k('1'); time.sleep(.8)
        s.k('X'); print('fresh:',s.top())
    def zoom(s,x1,y1,x2,y2):
        """space, then a window from corner to corner; Lz and Rz then click in mm in that view"""
        s.key('space'); s.L(x1,y1); s.L(x2,y2); time.sleep(.6)
        s.z=(min(518/abs(x2-x1),448/abs(y2-y1)),(x1+x2)/2,(y1+y2)/2)
    def whole(s): s.key('space'); s.key('space'); time.sleep(.6)
    def at(s,x,y): f,a,b=s.z; return 380.5+(x-a)*f,243.5-(y-b)*f
    def Lz(s,x,y): s.click(*s.at(x,y)); time.sleep(.25)
    def Rz(s,x,y): s.click(*s.at(x,y),3); time.sleep(.25)
    # the same as R, L, M for a sheet W mm wide shown whole: A4 is 297
    f=518/297
    z=eval(open(D+'/z.txt').read()) if os.path.exists(D+'/z.txt') else (1,0,0)
    def paper(s,W): s.f=518/W
    def p(s,x,y): return 120.8+s.f*x,462-s.f*y
    def r(s,x,y): s.click(*s.p(x,y),3); time.sleep(.25)
    def l(s,x,y): s.click(*s.p(x,y)); time.sleep(.25)
    def win(s,x1,y1,x2,y2):
        s.whole(); s.key('space'); s.l(x1,y1); s.l(x2,y2); time.sleep(.6); s.z=(min(518/abs(x2-x1),448/abs(y2-y1)),(x1+x2)/2,(y1+y2)/2)
        open(D+'/z.txt','w').write(repr(s.z))
