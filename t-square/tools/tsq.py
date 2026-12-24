"""tsq.py - works T-Square 2.3 SS in DOSBox-X on the hidden display :321. The mouse is captured, so it only sees steps."""
import numpy as np
from studio import *
import studio,re
T.XTestFakeRelativeMotionEvent.argtypes=[P,ctypes.c_int,ctypes.c_int,ctypes.c_ulong]
class TSq(Hand):
    KX=KY=1.0
    def _put(s,x,y):
        s.fx=getattr(s,'fx',0)+(x-s.x)/s.KX; s.fy=getattr(s,'fy',0)+(y-s.y)/s.KY; dx,dy=round(s.fx),round(s.fy); s.fx-=dx; s.fy-=dy
        if dx or dy: T.XTestFakeRelativeMotionEvent(dpy(),dx,dy,0); X.XFlush(dpy())
        s.x,s.y=x,y
    def put(s,x,y):
        n=max(1,math.ceil(max(abs(x-s.x),abs(y-s.y))/100)); x0,y0=s.x,s.y
        for i in range(1,n+1):
            s._put(x0+(x-x0)*i/n,y0+(y-y0)*i/n)
            if i<n: time.sleep(.03)
    def sync(s): return None
_G=None
def glyphs():
    global _G
    if _G is None:
        b=open(D+'/vga.psf','rb').read(); _G={}
        for c in range(33,127):
            r=b[4+16*c:20+16*c]; _G.setdefault(r[1:15],chr(c))
    return _G
def lines(im=None,box=(0,0,640,480)):
    """the text on the screen in the PC's 8x16 letters, on columns of 8 dots: [(y,x,text)]"""
    a=np.asarray(im or grab()).astype(np.uint32); p=a[...,0]<<16|a[...,1]<<8|a[...,2]; G=glyphs(); L={}
    for col in np.unique(p):
        m=(p==col); bits=np.packbits(m.reshape(480,80,8),axis=2)[...,0]
        for x in range(box[0]//8,box[2]//8):
            c=bits[:,x].tobytes()
            for y in range(box[1],box[3]-15):
                w=c[y+1:y+15]
                if w in G and any(w): L.setdefault((y,int(col)),{})[x]=G[w]
    out=[]
    for (y,_),d in sorted(L.items()):
        if len(d)<2 and not any(v.isalnum() for v in d.values()): continue
        xs=sorted(d); t='';l=xs[0]-1
        for x in xs: t+=' '*min(x-l-1,40)+d[x]; l=x
        out.append((y,xs[0]*8,t))
    return out
def text(im=None,box=(0,0,640,480)): return [t for _,_,t in lines(im,box)]
def say(im=None): return [(y,x,t) for y,x,t in lines(im) if sum(c.isalnum() for c in t)>1]
class TSq(TSq):
    def arrowpos(s,im=None):
        """tip of the white arrow"""
        a=np.asarray(im or grab()).astype(int).sum(2)>740; h=np.argwhere(True&_arrow(a)); return (int(h[0][1]),int(h[0][0])) if len(h) else None
AR=['X.......','XX......','XXX.....','XXXX....','XXXXX...']
def _arrow(a):
    m=np.ones((470,620),bool)
    for y,r in enumerate(AR):
        for x,c in enumerate(r): m&=(a[y:470+y,x:620+x]==(c=='X'))
    return m
class TSq(TSq):
    def sync(s):
        p=s.arrowpos()
        if p: s.x,s.y=p; s.fx=s.fy=0
        return p
    def prompt(s,im=None):
        l=[t for y,x,t in lines(im,(0,400,640,480))]
        return ' | '.join(l)
    def still(s,rest=.35,limit=60):
        t0=since=time.time(); last=None
        while time.time()-t0<limit:
            b=np.asarray(grab())[18:].tobytes()
            if b!=last: last=b; since=time.time()
            elif time.time()-since>=rest: return round(since-t0,2)
            time.sleep(.03)
        raise Problem('the picture keeps changing')
    def nag(s):
        """past the notice of the unregistered copy"""
        t=' '.join(text())
        if 'WARNING' in t and 'dongle' in t: s.key('space'); s.still(); print('(notice)'); return True
    def page(s,title):
        """turns the menu pages with the right button until the title is there"""
        for i in range(6):
            t=[(x,w) for y,x,w in lines(None,(0,0,640,16))]
            if t and re.search(r'(?<!\S)'+re.escape(title.replace("'",' '))+r'(?=\s\s|$)',t[0][1]): return t[0]
            s.click(576,6,3); time.sleep(.5); s.nag()
        raise Problem(f'no menu {title}: {t}')
    def menu(s,title,item,nth=0,b=1):
        s.nag(); x0,line=s.page(title); i=-1
        for _ in range(nth+1): i=line.index(title,i+1)
        s.click(x0+8*i+12,7); time.sleep(.45)
        for go in range(8):
            for y,x,t in lines(None,(0,16,640,460)):
                if item.lower() in ' '.join(t.lower().split()): s.click(max(x+30,x0+8*i+30),y+8,b); s.still(.5); s.nag(); return
            # the arrow may hide a letter
            s.move(x0+8*i+100,300); time.sleep(.3)
        raise Problem(f'no item {item} in {title}: {say()}')
    def ans(s,*a):
        """answers prompts one after the other, None keeps the value"""
        for v in a:
            if v is not None: s.type(str(v))
            s.key('Return'); time.sleep(.35)
    def right(s): s.press(3); time.sleep(.4)
MENUS=[]      # [(title,[items])] in the order of the program's own menu file
for l in open(D+'/c/TSQUARE/SYSTEM/NMENU1.DAT',encoding='cp437'):
    l=l.strip()
    if l.startswith('#'): MENUS.append((l[1:].split(',')[0].strip(),[]))
    elif ',' in l: MENUS[-1][1].append(' '.join(l.split(',')[0].split()))
class TSq(TSq):
    def menu(s,title,item,nth=0,b=1,wait=True):
        s.nag(); its=[m for t,m in MENUS if t==title][nth]; row=its.index(item); x0,line=s.page(title); i=-1
        cols=[m.start() for m in re.finditer(r'(?<!\S)'+re.escape(title.replace("'",' '))+r'(?=\s\s|$)',line)]; x=x0+8*cols[nth]
        s.click(x+12,7); time.sleep(.45)
        s.click(x+36,24+16*row,b); 
        if wait: s.still(.5); s.nag()
class TSq(TSq):
    def still(s,rest=.35,limit=60):
        """waits until nothing changes except a blinking text cursor"""
        t0=since=time.time(); last=None
        while time.time()-t0<limit:
            a=np.asarray(grab())[18:].astype(int)
            if last is not None:
                h=np.argwhere(abs(a-last).sum(2)>0)
                if len(h) and (np.ptp(h[:,1])>9 or np.ptp(h[:,0])>17): since=time.time()
            last=a
            if time.time()-since>=rest: return round(since-t0,2)
            time.sleep(.03)
        raise Problem('the picture keeps changing')
class TSq(TSq):
    def clear(s):
        s.menu('DISPLAY','Clear Sheet')
        for i in range(4):
            if 'Y or N' not in s.prompt(): break
            s.key('y'); s.still(.6); s.nag()
    def at(s,*pts):
        """typed positions, each fixed with D: (x,y) ..."""
        for x,y in pts: s.type(f'x{x}\n'); time.sleep(.12); s.type(f'y{y}\n'); time.sleep(.12); s.key('d'); time.sleep(.35)
    def save(s,name,num='1'):
        s.menu('FILE','Save Drawing')
        t0=time.time()
        while 'name' not in s.prompt() and time.time()-t0<30: time.sleep(.2)
        s.type('\b'*0); s.key('Escape') if 0 else None
        s.ans(name,num); s.still(1); return s.prompt()
class TSq(TSq):
    def idle(s,im=None): return any(y==0 and 'MORE' in t for y,x,t in lines(im,(0,0,640,16)))
    def ask(s): return ' / '.join(t for y,x,t in lines(None,(0,380,640,440)))
    def menu(s,title,item,nth=0,b=1,wait=True):
        super().menu(title,item,nth,b,False); t0=time.time()
        while s.idle() and time.time()-t0<3: time.sleep(.05)
        if wait: s.still(.5); s.nag()
    def walk(s,*a,**new):
        """goes through a chain of questions, printing them; new values by number: q2='5'"""
        i=0
        while not s.idle() and i<30:
            q=s.ask()
            if not q: break
            i+=1; v=new.get(f'q{i}'); print('   ',i,q,'<-',v if v is not None else 'Enter')
            if v is not None: s.type(str(v))
            s.key('Return'); time.sleep(.25); s.still(.35)
        return i
class TSq(TSq):
    def menu(s,title,item,nth=0,b=1,wait=True):
        its=[m for t,m in MENUS if t==title][nth]; row=[i for i,m in enumerate(its) if m==item.split('#')[0]][int((item+'#1').split('#')[1])-1]
        for go in range(3):
            s.nag(); x0,line=s.page(title)
            cols=[m.start() for m in re.finditer(r'(?<!\S)'+re.escape(title.replace("'",' '))+r'(?=\s\s|$)',line)]; x=x0+8*cols[nth]
            s.click(x+12,7); t0=time.time()
            while 'Select' not in s.prompt() and time.time()-t0<2: time.sleep(.05)
            time.sleep(.15); s.move(x+36,25+16*row); time.sleep(.2); s.press(b); t0=time.time()
            while s.idle() and time.time()-t0<2: time.sleep(.05)
            if not s.idle(): break
            print('(menu again)',title,item)
        if wait: s.still(.5); s.nag()
class TSq(TSq):
    def idle(s,im=None): return 'Use Left mouse key to select' in s.prompt(im)
    def opt(s,title,nth=0,quiet=True,item='Options',**q):
        s.menu(title,item,nth); i=0
        while not s.idle() and i<30:
            a=s.ask(); i+=1
            if not a: time.sleep(.2); a=s.ask()
            if not quiet: print('  ',i,a)
            v=q.get(f'q{i}')
            if v is not None: s.type(str(v))
            s.key('Return'); time.sleep(.2); s.still(.3)
    def line(s,*pts):
        """LINES, 2 points: one joined-up line through typed positions"""
        s.menu('LINES','2 points'); s.at(*pts); s.right(); s.home()
    def home(s):
        for i in range(8):
            if s.nag(): continue
            if s.idle(): return
            s.right(); time.sleep(.2)
        raise Problem('not back at the menu: '+str(say()))
class TSq(TSq):
    def yes(s,limit=6):
        """answers Y to Y/N questions until the menu is back"""
        t0=time.time()
        while time.time()-t0<limit:
            if 'Y or N' in s.ask(): print('  y:',s.ask()); s.key('y'); time.sleep(.3); s.still(.4); t0=time.time()
            elif s.nag(): pass
            elif s.idle(): return
            else: time.sleep(.2)
    def quant(s,name,num='1'):
        """saves the drawing, makes its DXF and HPGL, and takes a picture of the whole sheet"""
        s.home(); s.menu('FILE','Save Drawing'); t0=time.time()
        while 'drawing name' not in s.ask() and time.time()-t0<60: time.sleep(.2)
        s.ans(name); time.sleep(.3); s.ans(num); s.yes(20); s.still(.6); s.yes()
        fn=name.replace(' ','')[:8]
        for i in ('Make DXF','Make HPGL'):
            s.menu('OUTPUT',i); s.ans(fn); time.sleep(.6); s.still(1); s.yes(30)
        s.home(); s.menu('DISPLAY','Redraw Sheet'); s.still(1); s.nag(); s.home(); s.move(600,440); time.sleep(.3)
        im=grab(); im.save(f'{D}/pics/{fn}.png'); print('saved',name)
class TSq(TSq):
    def pts(s,*a,show=True):
        """like at, but prints the prompt after each point"""
        for p in a:
            s.at(p); s.nag()
            if show: print('   ',p,'->',s.prompt()[:150])
class TSq(TSq):
    def show(s): 
        a=s.ask(); b=s.prompt(); return (a if a and any(c.isalnum() for c in a) else '')+' || '+b[-90:]
    def do(s,t,i,*p,nth=0,verbose=True):
        """a command and what follows: (x,y) a typed position and D; '!F8' a key; other text is typed (end with a newline)"""
        s.menu(t,i,nth)
        if verbose: print('##',t,i,':',s.show())
        for q in p:
            if isinstance(q,tuple): s.at(q); s.still(.25)
            elif q.startswith('!'): s.key(q[1:]); time.sleep(.2); s.still(.3)
            else: s.type(q); time.sleep(.15); s.still(.25)
            s.nag()
            if verbose: print('   ',q,'->',s.show())
class TSq(TSq):
    """quicker"""
    def menu(s,title,item,nth=0,b=1,wait=True):
        its=[m for t,m in MENUS if t==title][nth]; row=[i for i,m in enumerate(its) if m==item.split('#')[0]][int((item+'#1').split('#')[1])-1]
        for go in range(4):
            s.nag(); x0,line=s.page(title)
            cols=[m.start() for m in re.finditer(r'(?<!\S)'+re.escape(title.replace("'",' '))+r'(?=\s\s|$)',line)]; x=x0+8*cols[nth]
            s.move(x+12,7); time.sleep(.05); s.press(1); t0=time.time()
            while 'Select' not in s.prompt() and time.time()-t0<1.5: time.sleep(.03)
            time.sleep(.06); s.move(x+36,25+16*row); time.sleep(.08); s.press(b); t0=time.time()
            if title=='DISPLAY': time.sleep(.4); break
            while s.idle() and time.time()-t0<1.5: time.sleep(.03)
            if not s.idle(): break
            print('(menu again)',title,item)
        if wait: s.still(.3); s.nag()
    def opt(s,title,nth=0,quiet=True,item='Options',**q):
        s.menu(title,item,nth,wait=False); i=0; old=None
        while i<30:
            t0=time.time()
            while time.time()-t0<1.2:
                if s.idle(): return
                a=re.sub(r'[^A-Za-z(]','',s.ask().split(':')[0])
                if a and a!=old: break
                time.sleep(.03)
            old=a; i+=1; time.sleep(.04)
            if not quiet: print('  ',i,s.ask())
            v=q.get(f'q{i}')
            if v is not None: s.type(str(v))
            s.key('Return'); time.sleep(.1)
    def at(s,*pts):
        for x,y in pts: s.type(f'x{x}\n'); time.sleep(.06); s.type(f'y{y}\n'); time.sleep(.06); s.key('d'); time.sleep(.2)
class TSq(TSq):
    def idle(s,im=None):
        p=s.prompt(im); return 'mouse key to select' in p or 'mouse key for manual' in p or 'Use Left mouse' in p
def _log(w): open(D+'/notices.txt','a').write(f'{time.time():.1f} {w}\n')
class TSq(TSq):
    def nag(s):
        t=' '.join(text())
        if 'dongle' in t and 'WARNING' in t: _log('notice'); s.key('space'); s.still(); print('(notice)'); return True
class TSq(TSq):
    def home(s):
        for i in range(6):
            s.nag()
            if s.idle(): return
            w=s.show()
            if 'Esc to Abort' in w: s.key('Escape')
            elif 'Include' in w: [s.key('BackSpace') for _ in range(12)]; s.walk()
            elif 'ALL ON' in w: s.key('Return')
            elif 'Type in' in w and i<4: s.walk()
            elif 'Y or N' in w or 'Y/N' in w: s.key('n')
            elif 'B or L' in w: s.key('l')
            elif 'any key' in w or 'other key' in w: s.key('space')
            elif re.search('Enter |Type in|Type T',w): [s.key('BackSpace') for _ in range(14)]; s.key('Return')
            elif not any(y==0 and 'Xd' in q for y,x,q in say()) and i%2==0: s.press(1)
            else: s.right()
            t0=time.time()
            while time.time()-t0<1.5 and not s.idle(): time.sleep(.05)
        s.still()
        if not s.idle(): raise Problem('not back at the menu: '+repr(say())[:300])
class TSq(TSq):
    def at(s,*pts):
        for x,y in pts: s.type(f'x{x}\n'); time.sleep(.08); s.type(f'y{y}\n'); time.sleep(.08); s.key('d'); time.sleep(.35)
class TSq(TSq):
    def jam(s):
        """pushes the pointer into the top left corner, to know again where it is"""
        for i in range(12): T.XTestFakeRelativeMotionEvent(dpy(),-100,-100,0); X.XFlush(dpy()); time.sleep(.03)
        s.x=s.y=0; s.fx=s.fy=0; s._put(40,40); time.sleep(.1)
    def page(s,title):
        for i in range(12):
            t=[(x,w) for y,x,w in lines(None,(0,0,640,16))]
            if t and re.search(r'(?<!\S)'+re.escape(title.replace("'",' '))+r'(?=\s\s|$)',t[0][1]): return t[0]
            if i%3==2: s.jam()
            s.click(576,6,3); time.sleep(.5); s.nag()
        raise Problem(f'no menu {title}: {t}')
    def plain(s):
        """the settings that all our drawings start from"""
        s.home(); s.clear()
        for a,q in (('Datum Origin',(0,0)),('Ruler Scale',(1,)),('Cursor Step',(1,)),('Grid Step',(1.25,1.25)),('Sheet Size',(3,)),('Set Vanish',(0,400,200,0,0))):
            s.menu('OPTIONS',a); s.walk(**{f'q{i+1}':v for i,v in enumerate(q)}); s.home()
        s.menu('BOX_EDIT','Options'); s.walk(q1=1,q2=1,q3=0); s.home()
        s.opt('LINES',q1=1,q2=1,q3=1); s.opt('CIRCLES',q1=1,q2=1,q3=1); s.opt('ARCS',item='Options#2',q1=1,q2=1,q3=1,q4=20); s.opt('LINES',nth=1,q1=1,q2=1,q3=1,q4=5)
        s.opt('TEXT',q1=8,q2=4,q3=-1,q4=0,q5=0,q6=1,q7=5,q8=1); s.opt('DIMS',q1=1,q2='B',q3=5,q4=6,q5=5,q6=3,q7=3,q8=1,q9=1,q10=0,q11=2)
        s.opt('AREAS',q1=1,q2=2,q3=3,q4=45,q5=4); s.opt("SYM's",q1='GATE',q2=1,q3=1,q4=0,q5=2); s.opt('LINES',q1=1,q2=1,q3=1); s.clear()
class TSq(TSq):
    def ask(s):
        w=super().ask(); return w if re.search('[A-Za-z]',w) else ''
class TSq(TSq):
    def spot(s,x,y,b=1):
        """points with the mouse at a position in mm (whole A3 sheet on the screen)"""
        s.move(1.45*x-1,462-1.45*y); time.sleep(.15); s.press(b); time.sleep(.3)
class TSq(TSq):
    def zoom(s,x,y,w,item='Window 1:N'):
        """window w mm wide with its lower left corner at (x,y)"""
        s.menu('DISPLAY',item,wait=False); t0=time.time()
        while 'BOTTOM LEFT' not in s.prompt() and time.time()-t0<8: time.sleep(.05)
        for i in range(12): T.XTestFakeRelativeMotionEvent(dpy(),-100,-100,0); X.XFlush(dpy()); time.sleep(.03)
        s.x=s.y=0; s.fx=s.fy=0; s.put(1.45*x-1,462-1.45*y); time.sleep(.4); s.press(1); time.sleep(.6)
        s.put(s.x+1.45*w,s.y-1.45*w*.7); time.sleep(.4); shot('zoom') if 'shot' in globals() else None; s.press(1); time.sleep(.8); s.still(.8)
class TSq(TSq):
    def quant(s,name): s.menu('DISPLAY','Sheet View'); s.still(.6); s.home(); return super().quant(name)
class TSq(TSq):
    def opt(s,title,nth=0,quiet=True,item='Options',**q):
        for go in range(3):
            s.menu(title,item,nth,wait=False); t0=time.time()
            while not s.ask() and time.time()-t0<2: time.sleep(.03)
            if s.ask(): break
            print('(no question)',title); s.home()
        i=0; old=None
        while i<30:
            t0=time.time(); a=None
            while time.time()-t0<1.5:
                a=re.sub(r'[^A-Za-z(]','',s.ask().split(':')[0])
                if a and a!=old: break
                if not a and s.idle(): return
                time.sleep(.03)
            old=a; i+=1; time.sleep(.05)
            v=q.get(f'q{i}')
            if v is not None: s.type(str(v)); time.sleep(.03)
            if not quiet: print('  ',i,s.ask())
            s.key('Return'); time.sleep(.1)
class TSq(TSq):
    def folder(s,user,project):
        s.home(); s.menu('FILE','Change Dir'); s.walk(q1=user,q2=project); s.home()
class TSq(TSq):
    def where(s):
        m=re.search(r'Xd=\s*(-?[\d.]+)\s*Yd=\s*(-?[\d.]+)',' '.join(t for y,x,t in say() if y==0)); return (float(m[1]),float(m[2])) if m else None
    def mouse(s,x,y,press=True):
        """draws with the mouse: moves the cross to (x,y) mm on the whole A3 sheet, looking at the position line"""
        for go in range(4):
            p=s.where()
            if not p: raise Problem('no position line')
            dx,dy=(x-p[0])*1.45*s.k,-(y-p[1])*1.45*s.k
            if abs(x-p[0])<.51 and abs(y-p[1])<.51: break
            d=math.hypot(dx,dy); n=max(2,int((.16+.16*math.log2(1+d/14))/s.speed/.0165)) if go==0 else 2; q=(0,0)
            for i in range(1,n+1):
                u=i/n; e=u*u*u*(10-15*u+6*u*u); a=(round(dx*e),round(dy*e)); T.XTestFakeRelativeMotionEvent(dpy(),a[0]-q[0],a[1]-q[1],0); X.XFlush(dpy()); q=a; time.sleep(.0165)
            time.sleep(.12)
        if press: s.press(1); time.sleep(.25)
        return s.where()
    k=1.0
class TSq(TSq):
    def where(s):
        for i in range(12):
            p=super().where()
            if p: return p
            time.sleep(.05)
class TSq(TSq):
    def home(s):
        w=say()
        if any(y==0 and 'MORE' in q for y,x,q in w) and any('Digitize' in q and 'corner of window' not in q for y,x,q in w):
            for i in range(4): T.XTestFakeRelativeMotionEvent(dpy(),-20,50,0); X.XFlush(dpy()); time.sleep(.1)   # the cross went off the top: that opens the menu
            time.sleep(.3); s.right(); time.sleep(.5)
        super().home()
class TSq(TSq):
    def mouse(s,x,y,press=True):
        for d in ((-3,-3),(-3,-3)): T.XTestFakeRelativeMotionEvent(dpy(),*d,0); X.XFlush(dpy()); time.sleep(.12)    # the position line is old until the cross moves
        return super().mouse(x,y,press)
