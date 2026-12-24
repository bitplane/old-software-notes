"""dclib.py - works DANCAD3D in DOSBox-X on the hidden display :421 with visible mouse movement, and reads the letters on its screen"""
import base64,ctypes,math,os,random,sys,time,zlib
import numpy as np
from PIL import Image
D=os.path.expanduser('~/tmp/dancad3d-learn')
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
        _d=X.XOpenDisplay(b':421')
        if not _d: raise SystemExit('display :421 is not there; start the PC first (up)')
    return _d
VS=[2]      # screen rows for each row of the program: 2, or 4 in CGA
def grab(w=720,h=480):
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
def screen(im=None,w=9,h=16):
    """the letters of a text screen of 80 by 25, as lines. A picture (not a text screen) gives nonsense"""
    global _F
    im=im or grab(); chars(im,(0,0,40,40)); a=np.asarray(im).astype(np.uint32); p=a[...,0]<<16|a[...,1]<<8|a[...,2]; L=[]
    for r in range(25):
        t=''
        for c in range(80):
            q=p[r*h:r*h+16,c*w:c*w+8]
            if q.shape!=(16,8): break
            ch=' '
            for col in np.unique(q):
                b=np.packbits((q==col).astype(np.uint8),axis=1)[:,0].tobytes(); g=_F.get((int.from_bytes(b[:8],'big'),int.from_bytes(b[8:],'big')))
                if g: ch=g
            t+=ch
        L.append(t.rstrip())
    return L
def show(im=None): print('\n'.join(l for l in screen(im) if l)); print('-----')
import json
G={}      # letter shapes of the text screens, learned from lines that were read by eye (teach)
try: G=json.load(open(D+'/text.json'))
except OSError: pass
def cell(p,r,c,w=9,h=16):
    q=p[r*h:r*h+h,c*w:c*w+8]
    if q.shape!=(h,8): return []
    return [np.packbits(q==col,axis=1)[:,0].tobytes().hex() for col in np.unique(q)]
def pix(im): a=np.asarray(im).astype(np.uint32); return a[...,0]<<16|a[...,1]<<8|a[...,2]
def size(p): return (9,16) if p[:,644:].any() else (8,14)     # a text screen, or the 640x350 picture
def teach(im,r,c,text):
    p=pix(im); w,h=size(p)
    for i,t in enumerate(text):
        if t!=' ':
            for q in cell(p,r,c+i,w,h):
                if sum(bin(b).count('1') for b in bytes.fromhex(q))<=h*4: G[q]=t
    json.dump(G,open(D+'/text.json','w'))
def screen(im=None):
    p=pix(im or grab()); L=[]; w,h=size(p)
    for r in range(25):
        t=''
        for c in range(80):
            k=cell(p,r,c,w,h); t+=next((G[q] for q in k if q in G),' ' if len(k)<2 else '~')
        L.append(t.rstrip())
    return L
def show(im=None):
    im=im or grab()
    print('\n'.join(l.strip('~ ') if set(l)<=set('~ ') else l for l in screen(im) if l.strip('~ '))); print('-----')
def menu(im=None):
    """the menu at the right of the drawing screen, and the two status lines"""
    L=screen(im); print(' | '.join([L[0][:64].strip(),L[24][:64].strip()])); print('   '+' ; '.join(l[64:].strip() for l in L if l[64:].strip()))
_K=Hand.key
def lines(im=None,a=0,b=25):
    L=[l.strip('~ ') for l in screen(im)[a:b] if l.strip('~ ')]
    if a==5:
        if any('[O]ne, [T]en' in l for l in L): return ['(move the cursor)']
        L=[l for l in L if not l.startswith(('[Del] start','[/] hide','[U]ndo','[PgUp]','-~','---'))]
    return L
class DC(Hand):
    """the program by its keys"""
    def k(s,keys,wait=.45):
        for k in keys.split(): s.key(k); time.sleep(wait)
    def ask(s,text,wait=.6):
        """clears what a prompt offers, types something else and presses Return"""
        s.key('Escape'); time.sleep(.25); s.type(str(text)); time.sleep(.15); s.key('Return'); time.sleep(wait)
    def go(s,x,y,z=0):
        """[G]oto in the Drawing menu"""
        s.k('g'); [s.ask(v,.35) for v in(x,y,z)]
    def walk(s,answers,log=True):
        """answers one prompt after another. None = Return (keep what is offered), 'k:x' = press the key x, (x,y,z) = put the cursor there and press Escape, anything else is typed after clearing the field. Prints what was asked"""
        old=None
        for a in answers:
            L=lines(None,5,21)
            if log and L!=old: print('   ? '+' / '.join(l for l in (L[1:] if L and L[0].startswith('[Del]') else L) if not old or l not in old), ' ->',a)
            old=L
            if a is None: s.key('Return')
            elif isinstance(a,tuple): s.go(*a); s.key('Escape')
            elif isinstance(a,str) and a.startswith('k:'): s.k(a[2:])
            else: s.ask(a,.1)
            time.sleep(.6)
        if log: print('   = ',' / '.join(lines(None,5,21)),'|',screen()[24][:64])
    def title(s): return screen()[0][64:].strip('[] ~')
    def boxed(s):
        """is a question open over the drawing?"""
        a=pix(grab()); return bool((a[89,2:500]!=0).mean()>.9 or (a[88,2:500]!=0).mean()>.9)
    def root(s):
        """from anywhere in the drawing screen back to its first menu"""
        for _ in range(14):
            q=' '.join(lines(None,5,21))
            if s.boxed() or 'Press' in q:
                if 'Font file' in q: s.key('Escape'); time.sleep(.2); s.type('DANCAD3D.FON\n')
                elif 'line of lettering' in q: s.key('Escape'); time.sleep(.2); s.key('Return')
                elif 'grid spacing:' in q: s.type('.25\n')
                elif 'Scale to do the' in q: s.type('240\n')
                elif 'Tolerance' in q or 'Marked' in q or 'No element' in q: s.key('Return')
                elif 'confirm abort' in q: s.key('y')
                elif '(Y/N)' in q: s.key('n')
                else: s.key('Escape')
                time.sleep(.6); continue
            if s.title()=='Draw Menu': return
            s.key('Escape'); time.sleep(.5)
        raise Problem('no way back to the Draw Menu')
    def draw(s,*pts,new=False,centre=None):
        """[D]raw lines: start at the first point and draw to each of the others"""
        s.root(); s.k('d',.6)
        if new:
            s.k('b',.6)
            if centre: s.key('Return'); time.sleep(.5); s.go(*centre); s.key('Escape'); time.sleep(.5)
            else: s.key('Return'); time.sleep(.5); s.key('Escape'); time.sleep(.5)
        s.go(*pts[0]); s.k('Delete')
        for q in pts[1:]: s.go(*q); s.k('Insert')
        s.root()
    def cmd(s,keys,*answers,log=True): s.root(); s.k(keys,.7); s.walk(answers,log)
def mid(im=None):
    """what the box in the middle of the drawing screen, or the body of a text screen, says"""
    print('\n'.join('   '+l for l in lines(im,5,21)))
def body():
    L=lines(None,1,21); print('\n'.join('     '+l for l in L if not l.startswith(('Drawing l','Automatic r','Macro deb','Press the high')))); print('     ---')
def main(s):
    """from any text screen back to the main menu"""
    for _ in range(10):
        q=' '.join(lines()); 
        if 'interpreter, run a CAD' in q: return
        if 'Enter filename' in q or 'filename' in q.lower() and 'return to' not in q: s.key('Escape'); time.sleep(.3); s.key('Return')
        elif 'Number of The Element' in q: s.key('Escape'); time.sleep(.2); s.type('0\n')
        elif 'these values are correct' in q or 'Enter' in q and 'return to' not in q: s.key('Return')
        else: s.key('Escape')
        time.sleep(.8)
    raise Problem('no way back to the main menu')
DC.main=main
def edit(s,view='f'):
    """main menu -> Draw Menu"""
    s.main(); s.k('d',2)
    q=' '.join(lines())
    if 'pick elements to display' in q: s.k('Return',1.5); q=' '.join(lines())
    if 'orthographic' in q: s.k(view,1.5)
    s.root()
DC.edit=edit
_main=main
def main2(s):
    if 'to return to' in ' '.join(lines(None,0,1)) or 'Escape' in ' '.join(lines(None,0,1)): s.k('Return',1.5)
    if grab().size[0]>=640 and not np.asarray(grab())[:,644:].any():
        try: s.root(); s.k('q',2)
        except Problem: s.k('Escape',1)
    _main(s)
DC.main=main2
def run(s,n,w=3):
    """run MAC\\n.MAC; waits until the screen stays the same"""
    s.main(); s.k('r',.8); s.ask('MAC\\'+n+'.MAC'); time.sleep(w); L=lines(None,0,8); print(n,L[:3]); s.main()
DC.run=run
def main3(s):
    for _ in range(4):
        if 'to return to' in ' '.join(lines(None,0,1)): s.k('Return',1.5)
        if s.title() in ('Draw Menu','Drawing'):
            s.root(); s.k('q',2); continue
        try: _main(s); return
        except Problem: s.k('Escape',1)
    raise Problem('no way back to the main menu')
DC.main=main3
def still(t=8):
    """wait until the drawing area doesn't change any more"""
    e=time.time()+t; a=None
    while time.time()<e:
        b=np.asarray(grab())[17:330,3:505].copy()
        if a is not None and (a==b).all(): return
        a=b; time.sleep(.7)
def edit2(s,view='f'):
    s.main(); s.k('d',2); q=' '.join(lines())
    if 'pick elements to display' in q: s.k('c i',.5); s.k('Return',1.5); q=' '.join(lines())
    if 'orthographic' in q: s.k(view,1)
    still(); s.root()
DC.edit=edit2
