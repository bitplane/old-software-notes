"""studio.py - drives X-CAD 2000 in the emulator with the mouse and keyboard, like a person would. Runs on the emulator machine, next to boot.sh.
Studio works the 2D part, Modeller the 3D part. Short use, with the emulator already up (see notes.md):
    awake(1); s=Studio(); s.restore(2); s.cmd('draw circle radius 40:','x 100 150 '); s.cmd('draw line:',mm(20,20),mm(120,20)); s.close(); awake(0)
    awake(1); m=Modeller(); m.restore(3); m.go('draw circle radius 50 colour 3 ','xyz 0 0 0 ',RET); m.go('rotate display x 65 z 25 '); m.close(); awake(0)
"python3 studio.py test" tries both parts and says whether they did what was asked.
All positions are pixels of the Amiga's own screen: 640 wide, 512 high (interlaced), with (0,0) at the top left."""
import ctypes,math,os,random,subprocess,sys,time
import numpy as np
from PIL import Image
D=os.path.expanduser('~/tmp/xcad-learn'); W=(208,28,1712,1172); OX,OY=74,36      # window on the X display; the Amiga screen's place in it
class Hand:
    """the mouse and keyboard, moving at a person's speed"""
    def __init__(s,speed=1.0,seed=5):
        s.env={k:v for k,v in os.environ.items() if not k.startswith('WAYLAND')}; s.env['DISPLAY']=':151'; s.speed=speed; s.r=random.Random(seed)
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
        L.XDestroyImage.argtypes=[ctypes.POINTER(XImage)]; d=L.XOpenDisplay(b':151'); _X=(L,d,L.XDefaultRootWindow(d))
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
    rom=open(os.path.expanduser('~/tmp/drawstudio-re/KICK31.ROM'),'rb').read(); b,m=0x1d706,192; f={}
    for c in range(33,127): f.setdefault(int.from_bytes(bytes(rom[b+r*m+c-32] for r in range(8)),'big'),chr(c))
    return f
_F=None
def read(im=None,box=(0,0,640,512)):
    """every piece of text in the box, in any colour: [(text,x,y,colour)], x,y the top left of its first letter"""
    global _F
    if _F is None: _F=_font()
    im=(im or grab()).crop((OX+box[0],OY+box[1],OX+box[2],OY+box[3])); a=np.asarray(im).astype(np.uint32); p=a[...,0]<<16|a[...,1]<<8|a[...,2]; keys=np.array([k for k in _F],np.uint64); out=[]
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
                if any(C.isalnum() or C in ':()' for _,C in run) and t.strip('p_`'): out.append((t,box[0]+run[0][0],box[1]+y,'%06x'%int(col)))
    return sorted(out,key=lambda t:(t[2],t[1]))
def awake(on):
    """wakes the emulator, or pauses it so that it uses no processor"""
    p=open(D+'/pids').read().split()
    if len(p)>1: os.kill(int(p[1]),18 if on else 19); time.sleep(.15)
class Problem(Exception): pass
def mm(x,y):
    """where a point of an A3 sheet (420x297 mm) is on the screen, with the whole sheet showing"""
    return 5.0+1.42731*x,457.9-1.42731*y
MENU={'File':24,'Draw':72,'Text':118,'Symbol':175,'Dimension':250,'Edit':320,'Display':378,'View':440,'Layer':488,'Plot':543,'Verify':600}      # where to press for each menu of the 2D part
RET='\n'
MENU3=dict(FILE=28,DRAW=88,EDIT=150,DISPLAY=222,LAYER=304,PLOT=370,VERIFY=438,SELECT=518)
class Modeller(Hand):
    """the 3D part. Its command line takes only letters that still fit a word it knows; a space completes the word,
    the first Return goes on to the positions, the last one carries the command out"""
    def __init__(s,like=None,**k):
        """like= takes over the hand of a Studio (or another Modeller) that is already open"""
        if like: s.__dict__.update(like.__dict__); s.lost=[]
        else: super().__init__(**k); s.lost=[]
    def echo(s):
        """the two lines of the command line, joined"""
        L={}
        for t,x,y,c in read(None,(18,483,622,502)): L.setdefault(y,[]).append((x,t))
        return ' '.join(t for y in sorted(L) for x,t in sorted(L[y]))
    def type(s,t):
        """types like a person"""
        for c in t: s.send(f'str {c}' if c!=' ' else 'key space'); time.sleep((s.r.uniform(.06,.14)+(.2 if c==' ' else 0))*(1 if s.speed<1.5 else .65))
    def abort(s):
        """leaves a half-given command"""
        s.key('Control_L+c'); time.sleep(.3)
    def listing(s):
        """what a listing window says, line by line"""
        L={}
        for t,x,y,c in read(None,(0,14,640,430)):
            if len(t)>1 or t.isalnum(): L.setdefault(y,[]).append((x,t))
        return [' '.join(t for x,t in sorted(L[y])) for y in sorted(L)]
    def words(s,t):
        """types a command and checks that every letter was taken; if not, it leaves the command and types it again"""
        squash=lambda q: ''.join(c for c in q.lower() if c.isalnum())
        for go in range(3):
            s.type(t); time.sleep(.2); e=squash(s.echo()); a,b=(squash(w) for w in t.split()[:2])
            if a in e and b in e[e.rindex(a):]: return
            s.lost.append((t,s.echo())); s.abort()
        raise Problem(f'could not type "{t}": {s.echo()}')
    lost=[]
    def cmd(s,words,*at,end=True,wait=.4,returns=1):
        """types a command and gives its positions: (x,y) is a click, a string is typed, None is one more Return. Gives the seconds the screen went on changing"""
        s.words(words)
        for i in range(returns): s.key('Return'); time.sleep(.25)
        for a in at:
            if a is None: s.key('Return')
            elif isinstance(a,str): s.type(a)
            else: s.click(*a)
            time.sleep(.12)
        if at and end: s.key('Return')
        return s.settle(wait)
    def settle(s,still=.4,limit=20):
        """waits until the picture stops changing"""
        t0=since=time.time(); last=None
        while time.time()-t0<limit:
            b=grab().tobytes()
            if b!=last: last=b; since=time.time()
            if time.time()-since>=still: return round(since-t0,2)
            time.sleep(.05)
        raise Problem('still busy')
    def go(s,words,*parts,wait=.3):
        """types a command and Return, then each part in turn: RET is a Return, (x,y) a click, anything else is typed. Gives what the command line said after each"""
        s.words(words); s.key('Return'); time.sleep(.3); said=[s.echo()]
        for a in parts:
            if a==RET: s.key('Return')
            elif isinstance(a,str): s.type(a)
            else: s.click(*a)
            time.sleep(.25); said.append(s.echo())
        s.settle(wait); return said
    def at(s,x,y,z=0,rx=0,rz=0,scale=1,mid=(323,224)):
        """where a point of the model is on the screen after "rotate display x rx z rz", without perspective or scrolling"""
        a,c=math.radians(rx),math.radians(rz); u=x*math.cos(c)+y*math.sin(c); v=y*math.cos(c)-x*math.sin(c)
        return round(mid[0]+u*scale),round(mid[1]-(v*math.cos(a)+z*math.sin(a))*scale)
    def menu(s,name,item):
        """picks a command from the menus with the right button; item is its number, counted from 0"""
        x=MENU3[name]; s.goto(x,30); s.move(x,4,curve=0); s.pause(.05,.1); s.down(3); time.sleep(.3); s.move(x+4,17+12*item,curve=0); s.pause(.1,.2); s.up(3); time.sleep(.5)
    def restore(s,slot=3):
        """brings back saved memory 3: the 3D part just started, 16 colours, interlaced"""
        s.key({1:'Page_Down',2:'End',3:'Page_Up'}[slot]); time.sleep(2.5); s.sync()
class Studio(Hand):
    """the program itself"""
    def say(s,t):
        """types a command and presses Return"""
        s.type(t); s.key('Return')
    def console(s):
        """what the console window says, line by line"""
        L={}
        for t,x,y,c in read(None,(3,424,622,496)):
            if len(t)>1 or t.isalnum() or t==':': L.setdefault(y,{})[x]=t
        return [' '.join(L[y][x] for x in sorted(L[y])) for y in sorted(L)]
    def prompt(s): return ([l for l in s.console() if len(l)>2] or [''])[-1]
    def error(s):
        """the complaint in the title of the console window, if there is one (only when the console is in front)"""
        t=' '.join(t[0] for t in read(None,(0,412,580,423))); return '' if t in('Console','') else t
    def ready(s,limit=20,still=.25):
        """waits until the program asks for the next command, and gives the seconds it took"""
        t0=since=time.time(); last=None
        while time.time()-t0<limit:
            b=grab().tobytes()
            if b!=last: last=b; since=time.time()
            if time.time()-since>=still and s.prompt()=='command:': return round(time.time()-t0-still,2)
            time.sleep(.05)
        raise Problem(f'not ready after {limit} s; the console says: '+' | '.join(s.console()[-3:]))
    def type(s,t,check=False):
        """types like a person, with a short rest after each word: the program opens its option panel there and loses letters that come too fast"""
        for c in t: s.send(f'str {c}' if c!=' ' else 'key space'); time.sleep((s.r.uniform(.06,.14)+(.2 if c in ' :' else 0))*(1 if s.speed<1.5 else .65))
    def point(s,x,y,b=1):
        """clicks a position and makes sure that the program took it. The first click is lost when another window was active"""
        for go in range(3):
            old=s.prompt(); s.click(x,y,b); t0=time.time()
            while time.time()-t0<.6:
                if s.prompt()!=old: return go
                time.sleep(.04)
            s.lost.append((x,y))
        raise Problem(f'the click at {x},{y} was not taken: {s.prompt()}')
    lost=[]
    def words(s,t):
        """types a command and checks that it arrived; if letters were lost it starts again"""
        squash=lambda q: ''.join(q.lower().split())
        for go in range(3):
            s.type(t); time.sleep(.25); p=squash(s.prompt()); w=squash(t)
            if p.startswith('command:'+w) or not p.startswith('command:'): return
            s.lost.append((t,s.prompt())); s.quit()
        raise Problem(f'could not type "{t}": {s.prompt()}')
    def cmd(s,words,*at,end=True,limit=20):
        """types a command, then gives its positions: (x,y) is a click there, a string is typed. Gives the seconds the program needed after Return"""
        s.words(words)
        for a in at:
            if isinstance(a,str): s.type(a)
            else: s.point(*a)
        if not end: return
        s.key('Return'); return s.ready(limit)
    def restore(s,slot):
        """brings back saved memory 1 (2D just started), 2 (2D with an A3 sheet, the console pushed behind) or 3"""
        s.key({1:'Page_Down',2:'End',3:'Page_Up'}[slot]); time.sleep(2.5); s.sync()
    def full(s,on=True):
        """shows the whole sheet with one line of the console (True), or the whole console (False)"""
        now=not any(t[0]=='Console' for t in read(None,(0,405,100,425)))
        if now!=on: s.click(632,418); time.sleep(.4)
    def quit(s):
        """leaves a half-given command, like the Quit button"""
        s.key('Control_L+q'); time.sleep(.3); return s.ready()
    def menu(s,name,item,titles=None):
        """picks a command from the menus with the right button; item is its number, counted from 0, or its words"""
        x=(titles or MENU)[name]; s.goto(x,30); s.move(x,5,curve=0); s.pause(.05,.1); s.down(3); time.sleep(.3)
        if isinstance(item,str):
            L=[t for t in read(None,(0,9,640,300)) if t[2]>10 and len(t[0])>2 and (t[2]-13)%10==0]; k=[t for t in L if t[0].replace('_',' ')==item] or [t for t in L if t[0].endswith(item[-6:])]
            if not k: s.move(x,460); s.up(3); raise Problem(f'{item} is not in {name}: {L}')
            y=k[0][2]+4
        else: y=17+10*item
        s.move(x+4,y,curve=0); s.pause(.1,.2); s.up(3); time.sleep(.5)
def test():
    """draws a little in both parts and checks the result by the program's own count"""
    awake(1); s=Studio(speed=2.5); ok=True
    def check(what,good):
        nonlocal ok; ok&=bool(good); print('ok  ' if good else 'BAD ',what)
    try:
        s.restore(2); check('2D is ready',s.ready()<5); s.full(False); s.click(300,440)
        s.cmd('draw circle radius 40:','x 100 200 '); s.cmd('draw line:',mm(200,150),mm(300,200)); s.cmd('rotate entity copy angle 90 ntimes 3:',mm(250,175),':','x 200 150 ')
        s.cmd('save drawing name ram:t'); L=s.console(); check('2D has the circle, 4 lines and the sheet: '+str([l for l in L if 'entities' in l]),any('for 7 entities' in l for l in L))
        check('2D menu picks a command',(s.menu('Draw','CIRCLE'),time.sleep(.3),'CIrcle' in s.prompt())[2]); s.quit()
        s.full(True); check('the whole sheet shows, with the prompt below it',not any(t[0]=='Console' for t in read(None,(0,405,100,425))) and s.prompt()=='command:')
        m=Modeller(s); m.restore(); m.move(560,300); m.go('draw circle radius 50 colour 3 ','xyz 0 0 0 ',RET); m.go('project entity','all ',RET,'xyz 0 0 0 ','xyz 0 0 70 ',RET); m.go('rotate display x 65 z 25 ')
        m.go('verify all count'); time.sleep(.4); L=m.listing(); check('3D has 2 circles and the 2 lines that join them (they lie on each other): '+str([l for l in L if l[:3] in('ARC','LIN')]),'ARC 2' in L and 'LINE 2' in L); m.key('Return')
        time.sleep(.4); m.menu('DRAW',1); check('3D menu picks a command: '+m.echo()[-12:],'Draw Line' in m.echo()); m.abort(); print('clicks or words that had to be repeated:',s.lost+m.lost); s.x,s.y=m.x,m.y
    except Problem as e: check(f'stopped: {e}',False)
    finally: s.close(); awake(0)
    return ok
if __name__=='__main__' and sys.argv[1:]==['test']: sys.exit(0 if test() else 1)
