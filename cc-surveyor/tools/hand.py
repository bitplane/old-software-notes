"""studio.py - works DraftChoice 2.15 in DOSBox-X on the hidden display :381, with visible mouse movement and typing at a person's speed, and reads the program's own letters from the screen.

    from studio import *
    s=Studio(speed=1)          speed 1 is a person, 6 is quick
    awake(1)                   wakes the PC; awake(0) freezes it
    s.start()                  past the reminder of the unregistered copy, once after starting DC
    s.new(); s.keys('db'); s.pt(20,20); s.pt(80,60); s.home()        Draw, Box, two corners by mouse, back to the main menu
    s.menu('Draw','Line'); s.xy('20,80','r50,0'); s.home()           the same way with the menus and typed positions
    s.layer(2,'WALLS',6); s.fill('BRICK'); s.hatch('Slash'); s.style('DASHED','t'); s.say(20,150,'WORDS'); s.file('fs','NAME'); s.plot('HP7470','NAME.PLT')

Positions are in drawing units, by s.view (A4 at 1:1, or set it for another scale). Not ready means Problem is raised.
python3 studio.py test       checks it all on a PC that has just started DC; ends with 0 if it passed
"""
import base64,ctypes,math,os,random,sys,time,zlib
import numpy as np
from PIL import Image
D=os.path.expanduser('~/tmp/cc-surveyor-learn')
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
        _d=X.XOpenDisplay(b':381')
        if not _d: raise SystemExit('display :381 is not there; start the PC first (up)')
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
    def put(s,x,y): T.XTestFakeMotionEvent(dpy(),-1,round(x*2)+1,round(y*2*480/467)+1,0); X.XFlush(dpy()); s.x,s.y=x,y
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
    def press(s,b=1): s.button(b,1); time.sleep(.15); s.button(b,0)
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
MENU=dict(File=38,Draw=86,Edit=134,Alter=186,Image=243,Option=302,Symbol=366,Measure=434,Leader=502)
TOP=dict(I=178,O=197,S=216,A=235,XY=262,calc=287,grid=311,Pk=341,Wn=364,plus=387,minus=410,undo=441,perp=463,arcdir=486,buffer=509,zoomin=533,zoomout=555,all=579,last=602,help=624)      # the buttons of the top strip, at y 31
SIDE=dict(line=58,box=83,circle=108,arc=133,polygon=158,bezier=183,complex=208,spline=233,text=258,dimension=283,coordinate=308,radius=333,diameter=358,leader=383,arrow=408,boundary=433)      # the buttons at the right, at x 622
class Studio(Hand):
    """the program itself"""
    def pick(s,what,box=(0,0,640,470),b=1):
        """clicks a word on the screen, wherever it is"""
        for go in range(10):
            w=[t for t in words(None,box) if t[0].startswith(what)]
            if w: t,x,y=w[0]; s.click(x+min(len(t),6)*4,y+8,b); return x,y
            time.sleep(.1)
        raise Problem(f'cannot see {what!r}: {words(None,box)}')
    def menu(s,name,*items):
        """opens a menu with the mouse and picks the items one after the other"""
        s.click(MENU[name],6); time.sleep(.25)
        for i in items: s.pick(i,(0,20,640,300)); time.sleep(.25)
    def keys(s,k,wait=.35):
        """the same with the keyboard: one letter for each menu, for example 'dcp' is Draw, Circle, Place"""
        for c in k: s.key(c); time.sleep(wait)
    def xy(s,*at):
        """types positions, for example '3,4' or 'r2,0'"""
        for a in at: s.type(a); s.key('Return'); time.sleep(.2)
    def window(s,im=None):
        """is a window with a blue title open?"""
        a=np.asarray(im or grab()).astype(int)[48:300,4:600]; b=(a[...,0]==0)&(a[...,1]==0)&(a[...,2]==170); return bool((b.sum(1)>150).sum()>8)
    def still(s,rest=.12,limit=10):
        """waits until the picture stops changing, and gives the seconds that took"""
        t0=since=time.time(); last=None
        while time.time()-t0<limit:
            b=grab().tobytes()
            if b!=last: last=b; since=time.time()
            elif time.time()-since>=rest: return round(since-t0,2)
            time.sleep(.02)
        raise Problem('the picture keeps changing')
    def ready(s):
        """is the main menu line up with no window and no input field open under it?"""
        im=grab(); a=np.asarray(im).astype(int)[48:340,100:560]; field=(a[...,0]==0)&(a[...,1]==170)&(a[...,2]==170)
        return not s.window(im) and not (field.sum(1)>60).sum()>8 and any(t[0].startswith('File') for t in words(im,(0,0,130,24)))
    def home(s):
        """leaves menus and half-given commands with Escape until the main menu line is back"""
        for i in range(8):
            if s.ready(): return i
            s.key('Escape'); time.sleep(.3)
        raise Problem('the main menu does not come back: '+str(text()))
    def lit(s,name,im=None):
        """is this button of the top strip on?"""
        x=TOP[name]; a=np.asarray((im or grab()).crop((x-7,25,x+7,37))).astype(int).sum(2); return bool((a<30).mean()>.45)
    def switch(s,name,on=True):
        """clicks a button of the top strip if it isn't the way it should be"""
        if s.lit(name)!=on: s.click(TOP[name],31); time.sleep(.2); s.move(TOP[name],110,.3)      # off the strip again: while the pointer rests on it a waiting command takes no keys
    def new(s,size='a',dwg='1',paper='1',unit='m',decimals='2'):
        """File, New with the keyboard: metric sheet, size a to d or e for none, so many drawing units on so many millimetres of paper"""
        s.home(); s.keys('fnu'); s.key(unit); time.sleep(.2); s.key('x'); time.sleep(.2); s.type(decimals+'\n'); time.sleep(.2); s.key('o'); time.sleep(.4)
        s.key('s'); time.sleep(.2); s.key(size); time.sleep(.2); s.key('w'); time.sleep(.2); s.type(dwg+'\n'); time.sleep(.2); s.key('p'); time.sleep(.2); s.type(paper+'\n'); time.sleep(.2); s.key('o'); time.sleep(.8)
    def choose(s,name,box,arrows,way=1):
        """finds a name in a list, scrolling with the arrows at x,(top y,bottom y), and clicks it"""
        x,ys=arrows; old=None; same=0
        for go in range(200):
            s.still(); L=words(None,box)
            if [t[0] for t in L]==old: time.sleep(.5); L=words(None,box)      # perhaps only slow
            w=[t for t in L if t[0].split()[0]==name.split()[0] and t[0].startswith(name)]
            if go==0 and name.isdigit() and L and L[0][0]>name: way=0
            if w: s.click(w[0][1]+12,w[0][2]+8); return
            same=same+1 if [t[0] for t in L]==old else 0
            if same>=3:                 # it doesn't scroll any further this way
                if way==0: break
                way=0; same=0
            old=[t[0] for t in L]
            if math.hypot(s.x-x,s.y-ys[way])>3: s.move(x,ys[way]); s.pause()
            s.press()
        raise Problem(f'{name} is not in the list')
    def fill(s,name=None,seethru=None):
        """Option, Fill: the pattern for new shapes; None switches it off"""
        s.home(); s.menu('Option','Fill')
        if seethru is not None: s.click(401 if seethru else 297,300); time.sleep(.2)      # with the mouse: the S key picks the pattern SOLID and closes the window
        if name is None: s.pick('NONE',(400,200,480,260))
        else: s.choose(name,(50,100,150,300),(158,(114,284)))
        time.sleep(.3); s.home()
    def hatch(s,name):
        s.home(); s.menu('Option','Hatch'); s.choose(name,(200,105,380,240),(396,(115,229))); time.sleep(.3); s.home()
    def style(s,name=None,thick=None,space=None):
        """Option, Style: name SOLID, DASHED ..., thick n s t f for None Slim Thick Fat, space in drawing units"""
        s.home(); s.menu('Option','Style'); time.sleep(.2)
        if thick: s.key(thick); time.sleep(.2)
        if name: s.pick('Line Style'); time.sleep(.3); s.choose(name,(200,110,380,240),(392,(118,229))); time.sleep(.3)
        if space: s.key('p'); time.sleep(.2); s.type(f'{space}\n'); time.sleep(.2)
        s.key('o'); time.sleep(.3); s.home()
    def layer(s,n,name=None,colour=None,visible=None,protect=None):
        """opens the LAYER window, picks layer n (it becomes the current one) and changes what is given. colour is 0 to 15, as on the PC"""
        s.home(); s.click(20,31); time.sleep(.4)
        s.choose(f'{n:03d}',(140,195,330,310),(343,(207,302))); time.sleep(.25)
        if colour is not None:
            s.click(276,118); time.sleep(.35); s.click(213+32*(colour//4),136+25*(colour%4)); time.sleep(.2); s.key('o'); time.sleep(.3)
        if name: s.key('n'); time.sleep(.2); s.type(name+'\n'); time.sleep(.2)
        for k,want,at in(('v',visible,(438,118)),('p',protect,(438,144))):
            if want is not None:
                on=(np.asarray(grab().crop((at[0]-4,at[1]-4,at[0]+5,at[1]+5))).astype(int).sum(2)<30).mean()>.15
                if on!=want: s.key(k); time.sleep(.2)
        s.key('o'); time.sleep(.3); s.home()
    def win(s,a,b):
        """chooses everything whose reference mark lies between two typed corners, then ends choosing with Escape"""
        s.still()
        if not s.lit('Wn'): s.key('F4'); time.sleep(.2)      # by the key: after a click on the Wn button the program takes no typed positions until a mouse button is pressed in the drawing
        s.xy(a,b); time.sleep(.2); s.key('Escape'); time.sleep(.3)
    view=(4.4,444.6,2.086)      # where 0,0 is on the screen and the pixels for one drawing unit: A4 sheet, 1 on 1 mm, ASPECT 1
    def at(s,x,y): return s.view[0]+s.view[2]*x,s.view[1]-s.view[2]*y
    def calibrate(s,a=(30,30),b=(250,170)):
        """finds out where drawing positions are on the screen, by typing two of them into Line and looking where the cross goes; returns view and the difference between the scales across and up"""
        r=[]
        for p in(a,b):
            s.home(); s.move(320,250,.3); s.keys('dl'); time.sleep(.3); old=cross(); s.type(f'{p[0]},{p[1]}\n'); c=old; t0=time.time()
            while time.time()-t0<4 and (not c or c==old): time.sleep(.1); c=cross()
            s.home()
            if not c or c==old: raise Problem('no cross to calibrate with')
            r.append(c)
        k=(r[1][0]-r[0][0])/(b[0]-a[0]); s.view=(r[0][0]-k*a[0],r[0][1]+k*a[1],k); return s.view,k-(r[0][1]-r[1][1])/(b[1]-a[1])
    def pt(s,x,y,b=1): s.click(*s.at(x,y),b)
    def box(s,*points):
        """chooses objects by putting the pick box on their edges, then ends choosing with Escape"""
        s.still()
        if not s.lit('Pk'): s.key('F4'); time.sleep(.2)
        for p in points: s.pt(*p); time.sleep(.25)
        s.key('Escape'); time.sleep(.3)
    def text_setup(s,height=None,width=None,angle=None,space=None,align=None,font=None):
        """Draw, Text, SETUP: sizes in drawing units, align l c r f, font 1 or 2"""
        s.home(); s.keys('dts'); time.sleep(.2)
        for k,v in(('h',height),('w',width),('a',angle),('s',space)):
            if v is not None: s.key(k); time.sleep(.15); s.type(f'{v}\n'); time.sleep(.15)
        for v in(align,font):
            if v: s.key(str(v)); time.sleep(.15)
        s.key('o'); time.sleep(.3); s.home()
    def say(s,x,y,*lines):
        """Draw, Text, PLACE: lines of text, the first starting at x,y"""
        s.home(); s.keys('dtp'); s.xy(f'{x},{y}'); time.sleep(.25)
        for l in lines: s.type(l+'\n'); time.sleep(.2)
        s.key('Escape'); time.sleep(.2); s.home()
    def file(s,keys,name):
        """a File command that ends in the Select File window (fs Save, fl Load, fxd ...): types the name and presses OK"""
        s.home(); s.keys(keys); time.sleep(.5); s.key('f'); time.sleep(.2); s.type(name+'\n'); time.sleep(.3); s.key('o'); time.sleep(.6)
    def plot(s,device,name):
        """File, Plot into a file: device is HP7470 (pen plotter, HPGL) or Postscript"""
        s.home(); s.keys('fp'); time.sleep(.5); s.key('d'); time.sleep(.4); s.choose(device,(200,105,380,240),(396,(118,229))); time.sleep(.5)
        if (np.asarray(grab().crop((374,206,383,215))).astype(int).sum(2)<30).mean()>.15: s.key('c'); time.sleep(.2)      # Clip Window off
        s.key('o'); time.sleep(.4); s.click(330,246); time.sleep(.3); s.type(name+'\n'); time.sleep(.3); s.key('o'); time.sleep(.4); s.key('g'); time.sleep(.8)
        if any('FACTOR' in l for l in text()): s.key('o'); time.sleep(.5)
        t0=time.time()
        while not any('Printer Image Setup' in l for l in text()) and not s.ready() and time.time()-t0<60: time.sleep(.3)
        s.home()
    def dim_setup(s,arrow=None,kind=None):
        """Measure, Dimension, Setup: arrow n d w h s m (Notch Delta Wire Half Slash Msg), kind p o r (Parallel Ordinate hoRizon)"""
        s.home(); s.keys('mds'); time.sleep(.2)
        for k in(arrow,kind):
            if k: s.key(k); time.sleep(.15)
        s.key('y'); time.sleep(.3); s.home()
    def start(s):
        """cold start: waits for the reminder window of the unregistered copy and presses C (Continue)"""
        t0=time.time()
        while not any('UNREGISTERED' in l for l in text()):
            if time.time()-t0>40: raise Problem('the program did not start: '+str(text()[:3]))
            time.sleep(.5)
        s.pause(); s.key('c'); time.sleep(1.2); s.home()
    def aspect(s,value='1'):
        """File, Config, Default: ASPECT 1 makes circles round on square pixels; ends with Image All so that it shows"""
        s.home(); s.keys('fcd'); time.sleep(.3); s.key('a'); time.sleep(.2); s.type(value+'\n'); time.sleep(.2); s.key('o'); time.sleep(.3); s.home(); s.keys('ia'); s.still(); s.home()
def test():
    """for a PC that has just started DC: past the reminder, empty A4 sheet, one box, one circle and a word with mouse and keys, then checks that they are there. Saves nothing. Returns the number of things that failed"""
    s=Studio(speed=2); bad=0
    def check(name,ok): nonlocal bad; bad+=not ok; print('ok  ' if ok else 'FAIL',name,flush=True)
    def ink(x0,y0,x1,y1):
        a,b=s.at(x0,y1); c,d=s.at(x1,y0); im=np.asarray(grab().crop((int(a),int(b),int(c),int(d)))).astype(int); return int((abs(im-im[0,0]).sum(2)>60).sum())
    try:
        s.start(); check('main menu after Continue',s.ready())
        s.new(); s.keys('ot'); time.sleep(.3); s.key('Escape'); s.home(); check('new sheet',ink(20,20,260,180)<900)
        for name,keys,pts,area in(('box','db',((40,60),(100,120)),(38,58,60,125)),('circle','dcp',((160,90),(190,90)),(125,58,195,125))):
            n=ink(*area); s.keys(keys,.25); [s.pt(*p) for p in pts]; s.home(); s.move(560,440); s.still(.3); check(name,ink(*area)>n+60)
        n=ink(38,140,120,160); s.say(40,145,'SHED'); s.still(.3); check('text',ink(38,140,120,160)>n+30)
        grab().save(D+'/shots/test.png')
    except Problem as e: check('no trouble on the way: '+str(e),False); grab().save(D+'/shots/test.png')
    finally: s.close()
    return bad
if __name__=='__main__':
    if sys.argv[1:]!=['test']: print(__doc__); sys.exit(2)
    awake(1)
    try: n=test()
    finally: awake(0)
    print('test',f'failed: {n}' if n else 'passed'); sys.exit(1 if n else 0)
