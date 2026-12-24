import json,ctypes,math,os,random,sys,time,zlib
import numpy as np
from PIL import Image
D=os.path.expanduser('~/desi-film')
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
        _d=X.XOpenDisplay(b':181')
        if not _d: raise SystemExit('display :181 is not there; start the PC first (up)')
    return _d
def grab(w=1024,h=768):
    """the picture of the PC's screen"""
    d=dpy(); i=X.XGetImage(d,X.XDefaultRootWindow(d),0,0,w,h,0xffffffff,2); c=i.contents
    im=Image.frombuffer('RGB',(c.width,c.height),ctypes.string_at(c.data,c.bytes_per_line*c.height),'raw','BGRX',c.bytes_per_line,1).copy(); X.XDestroyImage(i)
    return im
SHIFTED=dict(zip('~!@#$%^&*()_+{}|:"<>?',"`1234567890-=[]\\;',./"))
NAMES={' ':'space','`':'grave','-':'minus','=':'equal','[':'bracketleft',']':'bracketright','\\':'backslash',';':'semicolon',"'":'apostrophe',',':'comma','.':'period','/':'slash','\n':'Return','\b':'BackSpace'}
def code(name): return X.XKeysymToKeycode(dpy(),X.XStringToKeysym(NAMES.get(name,name).encode()))
class Problem(Exception): pass
def hair(im=None):
    """where the crosshair is, or None"""
    a=np.asarray(im or grab()).astype(int)[62:738,16:918].sum(2); m=(a>150); c,r=m.sum(0),m.sum(1)
    return (int(c.argmax())+16,int(r.argmax())+62) if c.max()>600 and r.max()>800 else None
T.XTestFakeRelativeMotionEvent.argtypes=[P,ctypes.c_int,ctypes.c_int,ctypes.c_ulong]
def rel(dx,dy): T.XTestFakeRelativeMotionEvent(dpy(),int(dx),int(dy),0); X.XFlush(dpy())
HANDS=["ggggWWWWWggW...WWWWWWWWWWWW.WWWW.WWW..","gggggggggg......WWWWWWWWWWWW..WWW.WWW..","ggggggggg..WWW.....WWWWWWWWWWW.WWWWWWW.","ggggggggg.WWWWWW...WWWWWWWWWWWW.WWWWWW.","ggggggggg.WWWW.WWW..WWWWWWWWWWWWWWWWWWW."]      # rows 15 to 19 of the pointing hand
TIP=["WWW...WWWW...",".WWWWWWWWWWW...","..WWWWWWWWWWWW...","g..WWWWWWWWWWWWW..","gg...W.WWWWWWWWWWW."]      # rows 10 to 14, when something is written over the lower part
ARROWS=["...",".W...","..WW...","g.WWWW...","g..WWWWW...","gg.WWWWWWW...","gg..WWWWWWWW.","ggg.WWWWWWW..","ggg..WWWWW.."]
FINGER=["WWWW.WWWWW", "WWWWW.WWWW", "WWWWW..WWW", "WWWW.W.WWW", ".WW.WWW.WW"]      # rows 17 to 21 of the hand that picks items
def find(im,rows):
    """places where these rows of W and . are on the screen: [(x,y)] of the top left"""
    a=np.asarray(im).astype(int).sum(2); w=a>740; k=a<30; n=max(map(len,rows)); m=np.ones((768-len(rows),1024-n),bool)
    for y,r in enumerate(rows):
        for x,c in enumerate(r):
            if c in 'W.': m&=(w if c=='W' else k)[y:y+m.shape[0],x:x+m.shape[1]]
            if not m.any(): return []
    return [(int(x),int(y)) for y,x in np.argwhere(m)]
def where(im=None):
    """where the pointer is and which one: (x,y,'cross' or 'hand' or 'arrow' or 'row'), or None"""
    im=im or grab(); h=hair(im)
    if h: return (*h,'cross')
    f=find(im,HANDS)
    if f: return f[0][0]+8,f[0][1]-7,'hand'
    f=find(im,TIP)
    if f: return f[0][0]-1,f[0][1]-2,'hand'
    f=find(im,FINGER)
    if f: return f[0][0]-8,f[0][1]-14,'finger'
    f=find(im,ARROWS)
    if f: return f[0][0]+1,f[0][1]+1,'arrow'
    return None
_F=None
def chars(im=None,box=(0,0,1024,768)):
    """every letter of the program's lettering in the box: [(y,x,letter,colour)]"""
    global _F
    if _F is None:
        q=json.load(open(D+'/font.json')); _F={(int.from_bytes(bytes(g[2:10]),'big'),int.from_bytes(bytes(g[10:14]),'big')):c for c,g in q.items()}
    a=np.asarray((im or grab()).crop(box)).astype(np.uint32); p=a[...,0]<<16|a[...,1]<<8|a[...,2]; out=[]; K=np.array(sorted({k[0] for k in _F}),np.uint64)
    for col in np.unique(p):
        m=(p==col).astype(np.uint64); h,w=m.shape; row=np.zeros((h,w-7),np.uint64)
        if m.sum()<6: continue
        for i in range(8): row|=m[:,i:w-7+i]<<np.uint64(7-i)
        k=np.zeros((h-7,w-7),np.uint64)
        for r in range(8): k|=row[r:h-7+r]<<np.uint64(8*(7-r))
        for y,x in np.argwhere(np.isin(k[:-4],K)):
            lo=0
            for r in range(4): lo=lo<<8|int(row[y+8+r,x])
            c=_F.get((int(k[y,x]),lo))
            if c: out.append((box[1]+int(y)-2,box[0]+int(x),c,'%06x'%int(col)))
    return sorted(out)
def words(im=None,box=(0,0,1024,768)):
    """the same as pieces of text: [(text,x,y,colour)], x,y the top left of the first letter; two spaces or more divide pieces"""
    L={}; out=[]
    for y,x,c,k in chars(im,box): L.setdefault((y,k),[]).append((x,c))
    for (y,k),cs in L.items():
        while cs:
            run=[cs[0]]
            for c in cs[1:]:
                if c[0]-run[-1][0] in(8,16): run.append(c)
            t='';lx=run[0][0]-8
            for q,c in run: t+=' '*((q-lx)//8-1)+c; lx=q
            cs=[c for c in cs if c not in run]
            if any(c.isalnum() for c in t): out.append((t.strip(),run[0][0],y,k))
    return sorted(out,key=lambda t:(t[2],t[1]))
def text(im=None,box=(0,0,1024,768)):
    L={}
    for t,x,y,k in words(im,box): L.setdefault(y,[]).append(t)
    return ['  '.join(L[y]) for y in sorted(L)]
def prompt(im=None):
    """the line at the bottom left, where the program says what it wants"""
    return ' '.join(text(im,(6,744,772,768)))
def same(t,what):
    """does the text begin with this? Letters below the line are often lost, so they do not count"""
    f=lambda q: ''.join(c for c in q if c not in 'pgqyjD,/\\ ') or q
    return t.startswith(what) or f(t).startswith(f(what))
GAIN=1.44
class Hand:
    """the mouse and keyboard. The mouse only gives distances, like a real one, so after a move it looks where the pointer went and corrects. Positions are pixels of the program's own 1024x768 screen"""
    def __init__(s,speed=1.0,seed=5): s.speed=speed; s.r=random.Random(seed)
    def close(s): pass
    def go(s,dx,dy,pace=1.0,curve=1.0):
        """moves by a distance in pixels, at a person's speed"""
        d=math.hypot(dx,dy)
        if d<1: return
        t=(.16+.16*math.log2(1+d/14))/s.speed/pace; n=max(2,int(t/.0165)); bend=s.r.uniform(-.05,.05)*curve*(d>60); X0=Y0=0; t0=time.time()
        for i in range(1,n+1):
            u=i/n; e=u*u*u*(10-15*u+6*u*u); b=math.sin(math.pi*e)*bend; x=round((dx*e-dy*b)*GAIN); y=round((dy*e+dx*b)*GAIN)
            if x!=X0 or y!=Y0: rel(x-X0,y-Y0); X0,Y0=x,y
            w=t0+t*i/n-time.time()
            if w>0: time.sleep(w)
    def move(s,x,y,pace=1.0,near=4):
        for i in range(12):
            time.sleep(.05); p=where()
            if not p:
                time.sleep(.2); p=where()
                if not p: s.go(*((30,-60),(-150,150),(150,60),(-150,150))[i%4],3); continue
            dx,dy=x-p[0],y-p[1]
            if abs(dx)<=near and abs(dy)<=near: return p
            s.go(dx,dy,pace if i==0 else 2,1 if i==0 else 0); s.last=(dx,dy)
        raise Problem(f'the pointer does not get to {x},{y}, it is at {where()}')
    def pause(s,a=.12,b=.25): time.sleep(s.r.uniform(a,b)/s.speed)
    def button(s,b,on): T.XTestFakeButtonEvent(dpy(),b,on,0); X.XFlush(dpy())
    def press(s,b=1): s.button(b,1); time.sleep(.09); s.button(b,0)
    def click(s,x,y,b=1,pace=1.0): s.move(x,y,pace); s.pause(); s.press(b); s.pause()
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
AID=dict(points=100,lines=136,snap=172,ortholong=208,orthoshort=244,holdangle=280,xy=316,al=352,lineattr=388,symattr=424,area=460,zoom=496,format=532,undo=568,undoblock=604,cursors=640)      # left column of buttons, x 943
CMD=dict(group=100,split=136,move=172,mirror=208,copy=244,trim=280,scale=316,delete=352,modify=388,define=424,line=496,special=532,entities=568,symbol=604,text=640,macro=676,tasks=724)      # right column, x 990
class Studio(Hand):
    """the program itself"""
    def rows(s,im=None,box=(14,58,922,742)):
        """the words on the screen, and the places of texts on white: the lit row of a list, or fields"""
        im=im or grab(); g=np.abs(np.asarray(im.crop(box)).astype(int)-198).sum(2)<30; r=np.where(g.sum(1)>60)[0]; c=np.where(g.sum(0)>20)[0]; lit=[]
        if not len(r) or not len(c): return [],[]
        box=(box[0]+max(0,int(c[0])-4),box[1]+max(0,int(r[0])-24),min(box[2],box[0]+int(c[-1])+4),min(box[3],box[1]+int(r[-1])+4)); w=words(im,box)
        for t,x,y,k in w:
            if k!='ffffff' and all(im.getpixel((x-3,y+q))==(255,255,255) for q in (3,8,12)): lit.append((x,y))
        return w,lit
    def pick(s,what,nth=0,b=1,wait=.35,scroll=False):
        """picks a line of the open menu or list by its first letters. scroll: also looks above and below"""
        seen=0; still=False
        for go in range(70 if scroll else 24):
            time.sleep(.12); w,lit=s.rows(); f=[t for t in w if same(t[0],what)]
            if not f:
                if scroll and go>1: seen+=1; s.go(0,60 if seen<9 or seen>14 else -400,3,0); continue
                if go<6: continue
                break
            def crowd(c):      # how many lines are in one column with it, at the line distance of a list
                n=0
                for d in (16,-16):
                    q=c
                    while True:
                        z=[t for t in w if abs(t[1]-c[1])<34 and 8<(t[2]-q[2])*(d//16)<34]
                        if not z: break
                        q=min(z,key=lambda t:abs(t[2]-q[2])); n+=1
                return n
            if len(f)>1: m=max(map(crowd,f)); f=[c for c in f if crowd(c)==m]
            t,x,y,k=f[min(nth,len(f)-1)]; q=[b for a,b in sorted(lit,key=lambda q:abs(q[0]-x)) if abs(a-x)<40]; lit=q[0] if q else None
            if lit is not None and abs(lit-y)<8:
                if still: s.press(b); time.sleep(wait); return
                still=True; time.sleep(.15); continue      # the bar may still be moving; choosing the dashes between two groups gives a line pattern without sense
            still=False
            s.go(0,(y-lit)*.45 if lit is not None else 10,2 if go else 1,0)
        raise Problem(f'cannot pick {what!r}: {[t[0] for t in w]} lit {lit}')
    def press_on(s,what,nth=0,wait=.4):
        """clicks a button or a box of a window by its words"""
        f=[t for t in s.rows()[0] if same(t[0],what)]
        if len(f)<=nth: raise Problem(f'cannot see {what!r}: {s.menu()}')
        t,x,y,k=f[nth]; s.click(x+min(len(t),6)*4,y+7); time.sleep(wait)
    def field(s,what,dx=8,wait=.4,nth=0):
        """clicks the white field to the right of these words"""
        f=[t for t in s.rows()[0] if same(t[0],what)]
        if len(f)<=nth: raise Problem(f'cannot see {what!r}: {s.menu()}')
        t,x,y,k=f[nth]; im=grab(); q=x+len(t)*8
        while q<1000 and not all(im.getpixel((q+i,y-1))==(255,255,255) for i in range(12)): q+=1
        s.click(q+dx+4,y+7); time.sleep(wait)
    def menu(s): return [t[0] for t in s.rows()[0]]
    def cmd(s,name): s.click(990,CMD[name])
    def aid(s,name): s.click(943,AID[name])
    def until(s,what,limit=6):
        """waits for a word on the screen"""
        t=time.time()
        while time.time()-t<limit:
            if any(same(x,what) for x in s.menu()) or what in prompt(): return
            time.sleep(.15)
        raise Problem(f'{what!r} does not come: {s.menu()} / {prompt()}')
    def gone(s,what,limit=20):
        t=time.time()
        while any(same(x,what) for x in s.menu()):
            if time.time()-t>limit: raise Problem(f'{what!r} does not go away: {s.menu()}')
            time.sleep(.2)
    def tasks(s,*items):
        """the big button at the bottom right, then a line of its menu"""
        if s.menu()[:1]==['EXPORT']: s.pick('Cancel'); time.sleep(.5)
        if 'DESI-III TASKS' not in s.menu(): s.cmd('tasks')
        s.until('DESI-III TASKS')
        for i in items: s.pick(i); time.sleep(.3)
    def calm(s,limit=15):
        """waits until a pointer is there again; while the program is busy it has none"""
        t=time.time(); n=0
        while time.time()-t<limit:
            time.sleep(.12); n=n+1 if where() else 0
            if n>1 or time.time()-t>1 and not n and s.rows()[1]: return      # a list has its lit row for a pointer
            if n==0 and time.time()-t>1.5 and len(prompt())>8 and not s.menu(): s.go(-90,-60,2)      # a name tag may cover the hand
        raise Problem('no pointer: '+str(s.menu())+prompt())
    def export(s,kind,name,which='All',project='Glass'):
        """writes drawings of a project to a file in FILES. kind: binary, ascii"""
        s.tasks('Export'); s.pick('DESI-III '+kind); s.until('File'); s.calm(); s.press(); time.sleep(.4); s.type(name+'\n'); s.calm()
        s.press(); s.until('DRAWING PROJECTS'); s.pick(project,nth=-1,scroll=True); s.until('DRAWINGS'); s.pick(which,scroll=True); s.calm()
        for i in range(4):
            s.press()
            try: s.until('Skip',4); break
            except Problem: s.calm()
        time.sleep(.3); s.press_on('All'); time.sleep(1); s.gone('Skip',400); s.calm(); s.leave(('EXPORT','DESI-III TASKS')); time.sleep(.3)
        if s.menu()[:1]==['EXPORT']: s.pick('Cancel')
        s.until('DESI-III TASKS')
    def edit(s,name,project='Glass'):
        """opens a drawing, or makes it if the list of the project does not have it"""
        s.tasks('Edit drawing'); s.until('DRAWING PROJECTS'); s.pick(project,nth=-1,scroll=True); time.sleep(.5)
        if 'DRAWINGS' not in s.menu(): s.field('Drawing'); s.until('DRAWINGS')
        s.pick('New'); time.sleep(.4); s.type(name+'\n'); time.sleep(.6); s.press(); s.until('POSITION')
    def on(s,name,im=None):
        """is this button of the left column pushed in? (it turns white)"""
        im=im or grab(); y=AID[name]; return im.getpixel((930,y-13))==(255,255,255)
    def switch(s,name,want=True):
        if s.on(name)!=want: s.aid(name); time.sleep(.3)
    def at(s,*pts):
        """types positions, for example '100\\\\50' """
        if 'OPPOSITE' in prompt():      # a box is being stretched, and there is no pointer to look for
            s.go(8,8); time.sleep(.3)
            for q in pts: s.type(q+'\n'); time.sleep(.5)
            return
        s.calm(); p=where()
        if not p or p[1]<64 or p[0]>900: s.go(-150,20); s.move(700,400)      # on a button the program takes no letters
        else: s.go(-14,9); time.sleep(.3)
        for q in pts: s.type(q+'\n'); time.sleep(.35)
    def start(s):
        """from the title picture to the task menu"""
        for i in range(12):
            if 'DESI-III TASKS' in s.menu(): return
            s.press(); time.sleep(.8)
        raise Problem('the task menu does not come')
    def bring(s,name,limit=300):
        """Import, DESI-III binary: reads all drawings of a file in FILES"""
        s.tasks('Import'); s.pick('DESI-III binary'); s.until('FILES',10); s.pick(name); time.sleep(.6); s.calm(60); s.press_on('All'); time.sleep(.5); t=time.time()
        while time.time()-t<limit:
            m=s.menu()
            if 'WARNING !' in m: print('W',m[1:8]); s.press(); time.sleep(.5); continue
            if 'FILES' in m: s.pick('Cancel'); time.sleep(.6); s.pick('Cancel'); s.until('DESI-III TASKS'); return
            if where() and 'Skip' in m: print('again',m[3:9]); s.press_on('All'); time.sleep(.5)
            time.sleep(.3)
        raise Problem('import takes too long')
    def ok(s):
        time.sleep(.2)
        if 'Ok' in s.menu(): s.press_on('Ok')
        else: s.press(); time.sleep(.4)      # the pointer already covers the word
        s.calm(); time.sleep(.2)
    def pen(s,width=None,pattern=None):
        """line width (1 to 10, also the colour) and line pattern of what is drawn next"""
        s.window(s.top('pen'),37,'LINE DRAWING'); time.sleep(.3)
        if width: s.field('Width'); s.until('LINE WIDTHS'); s.pick(f'{width}:',nth=-1)
        if pattern: s.field('Pattern'); s.until('LINE PATTERNS'); s.pick(f'{pattern+(pattern>6)}:',nth=-1,scroll=True)
        time.sleep(.5); s.asked=[]
        for i in range(8):          # a special pattern asks for its variables, one list after another; the first line is taken
            if where(): break
            s.asked.append([t for t in s.menu() if len(t)<4][:9]); s.press(); time.sleep(.6)
        s.ok()
    def say(s): return prompt()
    def layer(s,n,state='Active'):
        """changes the state of a layer: Active, Detectable, Not detectable, Invisible"""
        s.window(s.top('layer'),37,'LAYER STATUS'); s.pick(f'{n}.',scroll=True); s.until('New name'); s.pick(state); time.sleep(.4)
        if 'LAYER STATUS' in s.menu(): s.pick('Cancel',scroll=True)
        s.calm()
    def go_to(s,*path):
        """PARAMETRIC ITEMS and then lines of its menus"""
        if 'PARAMETRIC ITEMS' not in s.menu(): s.cmd('entities'); s.until('PARAMETRIC')
        for q in path: s.pick(q); time.sleep(.35)
    def full(s):
        """all lines of the open menu, also those below the edge"""
        out=[]
        for i in range(7):
            for t in s.menu():
                if t not in out: out.append(t)
            s.go(0,120,3,0); time.sleep(.2)
        return out
    def open(s,name=None,new=None,project='Glass'):
        """Edit drawing: an old one, or a new one with this name"""
        s.tasks('Edit drawing'); s.until('DRAWING PROJECTS'); s.pick(project,nth=-1,scroll=True)
        try: s.until('DRAWINGS',9)
        except Problem: s.field('Drawing'); s.until('DRAWINGS')
        s.pick(name or 'New',scroll=bool(name))
        if new: time.sleep(.4); s.type(new+'\n')
        time.sleep(.6); s.calm(); s.press(); time.sleep(1)
        for i in range(40):
            if any(q in s.menu() for q in ('DRAWING INFORMATION','Local special line patterns')): s.calm(); s.press()
            if 'POSITION' in prompt(): return
            time.sleep(.5)
        raise Problem('the drawing does not open')
    def back(s,*path):
        """to the menu PARAMETRIC ITEMS from anywhere: the right button closes lists"""
        for i in range(6):
            if 'PARAMETRIC ITEMS' in s.menu(): break
            if s.menu(): s.press(3)
            else: s.cmd('entities')
            time.sleep(.7)
        for q in path: s.pick(q); time.sleep(.5)
    view=(14.5,744.5,1.535)      # screen place of 0,0 and pixels per mm of the whole sheet A2
    def px(s,x,y): return s.view[0]+x*s.view[2],s.view[1]-y*s.view[2]
    def on_item(s,x,y,b=1): s.click(*s.px(x,y),b); time.sleep(.5)
    def take(s,x,y):
        """picks the item at this place of the sheet and says yes to 'is it the indicated ...?'"""
        s.on_item(x,y); t=time.time()
        while 'indicated' not in prompt():
            if time.time()-t>3: raise Problem('nothing picked: '+prompt())
            time.sleep(.1)
        s.press(); time.sleep(.5)
    ZONES={1:(26,26),2:(26,0),3:(26,-26),4:(0,26),5:(0,0),6:(0,-26),7:(-26,26),8:(-26,0),9:(-26,-26),12:(62,0),13:(45,-45),11:(45,45),14:(0,62),16:(0,-62),18:(-62,0),17:(-45,45),19:(-45,-45)}
    def write(s,x,y,t,zone=3):
        """a text at x,y; zone 3 begins there, 5 has its middle there, 9 ends there"""
        s.at(f'{x}\\{y}'); s.until('RELATIVE'); X,Y=s.px(x,y); a,b=s.ZONES[zone]; s.click(X+a,Y+b); time.sleep(.5); s.type(t+'\n'); time.sleep(.5)
    def leave(s,upto=('PARAMETERS','DESI-III TASKS','PARAMETRIC ITEMS')):
        """closes windows and lists without a change"""
        for i in range(6):
            m=s.menu()
            if not m or m[0] in upto: return
            w=s.rows()[0]; o=[t for t in w if t[0]=='Ok']; c=[t for t in w if t[0]=='Cancel' and o and abs(t[2]-o[0][2])<5]
            if where() and (c or o): t=(c or o)[0]; s.click(t[1]+10,t[2]+7)
            else: s.press(3)
            time.sleep(.6)
    def choices(s,field,keep):
        """what the list behind a field offers; then takes the line keep (the right button does not close such a list cleanly)"""
        a=set(s.menu()); s.field(field); time.sleep(.6); f=[q for q in s.full() if q not in a]; s.pick(keep,nth=-1,scroll=True); time.sleep(.5); return f
    def window(s,x,y,title):
        """clicks, and clicks again if the window does not come"""
        for i in range(4):
            s.click(x,y)
            try: s.until(title,3); return
            except Problem: pass
        raise Problem(f'{title!r} does not come')
    def top(s,name):
        """x of a field in the top row. The fields move when the name of the drawing is longer, so it looks for the black box of the line pattern"""
        a=np.asarray(grab()).astype(int)[30,:640].sum(1); run=0
        for x,v in enumerate(a):
            run=run+1 if v==0 else 0
            if run==26: break
        else: raise Problem('no line field')
        x-=12; return x+dict(pen=0,layer=47,text=-60,grid=-140,scale=-225,unit=-285,format=-345)[name]
    def delete(s,name,project='Glass'):
        """Delete drawings: this one"""
        s.tasks('Delete drawings'); s.until('DRAWING PROJECTS'); s.pick(project,nth=-1,scroll=True); s.until('DRAWINGS'); time.sleep(.5)
        s.pick(name,nth=-1,scroll=True); time.sleep(.6)
        for i in range(3):
            m=s.menu()
            if 'DELETE DRAWINGS' not in m or 'DRAWING PROJECTS' in m: break
            s.calm(); s.ok() if 'Ok' in s.menu() else s.press(); time.sleep(1)
    def line(s,x1,y1,x2,y2):
        """one line, with a look at the question after each point"""
        for q,(x,y) in (('ENDPOINT',(x1,y1)),('BEGIN POINT',(x2,y2))):
            for i in range(3):
                s.at(f'{x}\\{y}'); time.sleep(.2)
                if q in s.say(): break
            else: raise Problem(f'the line does not start or end: {s.say()}')
    def dims(s,**k):
        """DESI-III parameters, Dimensions: Format, Size, Position, Leaders, Extension (this closes the drawing)"""
        s.tasks('DESI-III param'); time.sleep(.5); s.pick('Dimensions',scroll=True); s.until('DIMENSION PARAMETERS'); time.sleep(.3)
        for f,v in k.items():
            for i in range(3):      # a field with two values changes at each click, the others open a list
                s.calm(); y=[t[2] for t in s.rows()[0] if same(t[0],f)][0]
                if any(v in t[0] for t in s.rows()[0] if abs(t[2]-y)<5): break
                s.field(f); time.sleep(.5)
                if not where(): s.pick(v,nth=-1,scroll=True); time.sleep(.5)
        s.calm(); s.ok(); time.sleep(.5); s.press(3); time.sleep(.5)
    def dim(s,kind,*pts,level='-1',ext='Left and',text=''):
        """one dimension: answers the questions as they come. pts are the positions in their order"""
        s.back('Dimensions'); s.pick(kind,scroll=True); time.sleep(.5); pts=list(pts); s.asked=log=[]
        for i in range(30):
            m,q=s.menu(),s.say(); log.append((q,m[:1]))
            if m and not where():
                if any('XX0' in t for t in m[1:4]): s.pick('XXXXX' if 'XXXXX' in m else 'XXX°' if 'Angle' in kind else 'XXXXX',nth=-1)
                elif 'None' in m: s.pick(ext)
                elif '-1' in m or '+1' in m or '0' in m: s.pick(level,scroll=True)
                elif 'DIMENSION LINE' in m[0] or 'PARAMETRIC' in m[0]: break
                else: s.press()
            elif 'TEXT' in q and 'POSITION' not in q:
                s.type(text+'\n'); time.sleep(.8)
                if not pts: break
            elif pts: s.at(pts.pop(0))
            else: break
            time.sleep(.5)
        s.asked=log
