import base64,ctypes,math,os,random,sys,time,zlib
import numpy as np
from PIL import Image
D=os.path.expanduser('~/FILM_FOLDER')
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
        _d=X.XOpenDisplay(b':171')
        if not _d: raise SystemExit('display :171 is not there; start the PC first (up)')
    return _d
def grab(w=640,h=480):
    """the picture, one image pixel for each pixel of the program"""
    d=dpy(); i=X.XGetImage(d,X.XDefaultRootWindow(d),0,0,2*w,2*h,0xffffffff,2); c=i.contents
    im=Image.frombuffer('RGB',(c.width,c.height),ctypes.string_at(c.data,c.bytes_per_line*c.height),'raw','BGRX',c.bytes_per_line,1); X.XDestroyImage(i)
    return im.resize((w,h),0)
SHIFTED=dict(zip('~!@#$%^&*()_+{}|:"<>?',"`1234567890-=[]\\;',./"))
NAMES={' ':'space','`':'grave','-':'minus','=':'equal','[':'bracketleft',']':'bracketright','\\':'backslash',';':'semicolon',"'":'apostrophe',',':'comma','.':'period','/':'slash','\n':'Return','\b':'BackSpace'}
def code(name): return X.XKeysymToKeycode(dpy(),X.XStringToKeysym(NAMES.get(name,name).encode()))
class Problem(Exception): pass
FONT='''c-n1LyNcs56ctmb5+S7ulWIS})gTss$y8!k#1tx01sB4k+G;<_q)=t1OclaZu9m@7ND-91_v#Vt?i`4nqa)q7%wz|UQZoE8W&qz<1#4}v=>b$a?+>GM{HOOW9$^PBglvuRNEGZ-yWMG;rXA20plf?V%9bFdK#p$$tfwueyWczWI3ndRL{F?<d>mjQu>X*Pd*U2|YxTI_(=x>We!g605AoABrFt1LB%Na{+WU|>?>f%Ye$h0You&X0Z^-osxZR4bv_|f;{gCV-l08sd(dpkXK$N1d<CZz&2dDEKYprz)RpU9;A^i{<Dl1aX*}i!6m-rcQ8b|WKR?5Osz%Y>CZ~~me=M8yh%mGt87}FuYT5AZ_UMW9gUf=ru?bVo2bFKAKoj-eHz9UCJK9D=|*U191zlqZzV1B3`GkWTK^g1J7bVT;&KR-h_9*aFc&zEpMzh@5fNScSStn$-2J{Q&F**UR#=$Pc3b*+@h{ThbhrH<D>;A(D_S{Hsi9s}4+9HdxumM)y38yM|DWqx7r4r%_nwt)2gIDTxEYF3;-kuC~4N;jJQ8uxoEzgX^taOu9X4=79@d+f3fH5kW~UxSV;+<>${=^^V-?;m<uN_`PK+zs`e`kw6D-Ol9t;#jJxo}6<AxgoGFv>zuR_h0=pFNohb0WbrZpW=j?D!$U6qT>uK%U|({%_iy)UmZW3-!|#|8X9rKZahCXS)U?GJ#tSorwItb77nwBb6M&14G`CB{G3e_eov|YE6jAe#pf!2_hfl77L~Y*aygyq*8Tz2bgPy'''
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
ARROW='KK KWK KWWK KWWWK KWWWWK KWWWWWK KWWWWWWK KWWWWWWWK KWWWWWWWWK KWWWWWKKKKK KWWKWWK KWKKKWWK KK..KWWK .....KWWK .....KWWK ......KK'.split()
def arrow(im=None):
    """where the tip of the arrow is, or None if there is no arrow"""
    a=np.asarray(im or grab()).astype(int).sum(2); w=np.pad(a>740,20); k=np.pad(a<30,20); m=np.ones((480,640),bool)
    for y,r in enumerate(ARROW):
        for x,c in enumerate(r):
            if c!='.': m&=(w if c=='W' else k)[20+y:500+y,20+x:660+x]
    h=np.argwhere(m); return (int(h[0][1]),int(h[0][0])) if len(h) else None
def cross(im=None):
    """where the two dotted lines of the drawing cursor meet, or None"""
    a=np.asarray(im or grab()).astype(int).sum(2)[47:452,3:610]; c=(np.abs(np.diff(a,axis=0))>100).sum(0); r=(np.abs(np.diff(a,axis=1))>100).sum(1)
    return (int(c.argmax())+3,int(r.argmax())+47) if c.max()>250 and r.max()>200 else None
class Hand:
    """the mouse and keyboard, moving at a person's speed. Positions are pixels of the program's own 640x480 screen"""
    def __init__(s,speed=1.0,seed=5):
        s.speed=speed; s.r=random.Random(seed); s.x,s.y=320,240
        try: s.x,s.y=map(float,open(D+'/pos.txt').read().split())
        except (OSError,ValueError): pass
    def close(s): open(D+'/pos.txt','w').write(f'{s.x} {s.y}')
    def put(s,x,y): T.XTestFakeMotionEvent(dpy(),-1,round(x*2)+1,round(y*2)+1,0); X.XFlush(dpy()); s.x,s.y=x,y
    def sync(s):
        """looks where the pointer really is: the program sometimes moves it by itself"""
        im=grab(); p=arrow(im) or cross(im)
        if p and math.hypot(p[0]-s.x,p[1]-s.y)>3: s.x,s.y=p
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
