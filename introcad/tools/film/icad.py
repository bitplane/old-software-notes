"""icad.py - works IntroCAD 2.0 with the mouse and keyboard, like a person would. Runs on the emulator machine, next to amiga.py."""
from amiga import *
class Problem(Exception): pass
class Icad(Hand):
    def dclick(s,x,y):
        """a double click"""
        s.goto(x,y); s.pause()
        for _ in 1,2: s.down(); time.sleep(.08); s.up(); time.sleep(.12)
        s.pause()
    M=dict(project=(30,10),part=(90,5),options=(150,13),draw=(210,9),edit=(258,8),colors=(315,10),linetype=(390,8))      # where to press for each menu, and how many items it has
    def menu(s,name,item,sub=None,hold=False):
        """picks menu item number item (from 0), and number sub of its own list. hold= leaves the button down"""
        x=s.M[name][0]; s.goto(x,5); s.pause(); s.down(3); time.sleep(.25)
        s.menuto(name,item,sub)
        if not hold: time.sleep(.15); s.up(3); time.sleep(.3)
    def menuto(s,name,item,sub=None):
        x=s.M[name][0]; y=15+10*item; s.move(x,s.y); s.move(x,y); time.sleep(.3)
        if sub is not None: X={'project':110,'options':235,'edit':340}[name]; s.move(X,y,curve=0); time.sleep(.15); s.move(X,y+10*sub,curve=0); time.sleep(.2)
    def bar(s): return ' '.join(t[0] for t in read(None,(0,388,640,400)))
    def restore(s,slot=1):
        """brings back a saved memory state; the pointer is somewhere else then, so push it into the corner"""
        s.key({1:'Page_Down',2:'End',3:'Page_Up'}[slot]); time.sleep(5); s.home(); s.move(60,60); s.home(); time.sleep(.5)
    def keep(s,slot):
        """saves the memory state, and waits until the file is there and whole"""
        f=f'{D}/states/Default/Saved State {slot}.uss'; t=time.time(); s.key({1:'F11',2:'Insert',3:'Home'}[slot])
        while time.time()-t<20 and not (os.path.exists(f) and os.path.getmtime(f)>t-.5 and time.time()-os.path.getmtime(f)>1): time.sleep(.2)
        time.sleep(1)
    def view(s):
        """reads the rulers when the picture has stopped changing"""
        old=None
        for _ in range(40):
            try: s.view1(); new=(tuple(s.vx),tuple(s.vy))
            except (ValueError,AssertionError,TypeError): new=None
            if new and new==old: return
            old=new; time.sleep(.2)
        raise Problem('the rulers cannot be read')
    def shade(s,n,r,g,b):
        """Modify Colors: picks square n and pulls its three sliders to r,g,b (0 to 15)"""
        s.color(16); time.sleep(1.2); s.click(163+16*n,128)
        for k,(v,now) in enumerate(zip((r,g,b),(12,11,10))): y=91+11*k; s.drag(252.4-6.4*(12-now),y,252.4-6.4*(12-v),y)
        s.click(166,79); time.sleep(.6)
    def view1(s):
        """reads the rulers, so that at() knows where every inch is"""
        im=grab().crop((OX,OY,OX+640,OY+400)); a=np.asarray(im).astype(np.uint32); p=a[...,0]<<16|a[...,1]<<8|a[...,2]; red=p==p[367,300]
        def fit(ticks,labels):
            g=[t for t in ticks]; n=min(len(g),len(labels)); assert n>1,(ticks,labels)
            return np.polyfit(labels[:n],g[:n],1)
        num=lambda t: float(t.rstrip('.')) if t.replace('.','').replace('-','').isdigit() else None
        T=read(None,(0,8,640,390)); X=sorted((x,num(t)) for t,x,y,c in T if y>370 and x<600 and num(t) is not None); Y=sorted((y,num(t)) for t,x,y,c in T if x<56 and y<370 and num(t) is not None)
        tx=[x for x in range(58,639) if red[369,x] and red[371,x]]; ty=[y for y in range(12,366) if red[y,51] and red[y,53]]; ty=[y for y in ty if y-1 not in ty]
        # match each label with the tick nearest to it
        px=[(v,min(tx,key=lambda t:abs(t-x-5))) for x,v in X]; py=[(v,min(ty,key=lambda t:abs(t-y-3))) for y,v in Y]
        s.vx=np.polyfit([v for v,_ in px],[t for _,t in px],1); s.vy=np.polyfit([v for v,_ in py],[t for _,t in py],1); return s.vx,s.vy
    def px(s,x,y):
        if not hasattr(s,'vx'): s.view()
        return float(np.polyval(s.vx,x)),float(np.polyval(s.vy,y))
    def xy(s):
        """the position that the program shows"""
        for t,x,y,c in read(None,(0,386,160,400)):
            if ',' in t: return tuple(float(v) for v in t.split(','))
    def at(s,x,y,check=True):
        """moves to a place on the paper, in inches"""
        s.goto(*s.px(x,y)); time.sleep(.12)
        if check:
            for i in range(24):
                g=s.xy()
                if g and abs(g[0]-x)<.006 and abs(g[1]-y)<.006: return
                time.sleep(.1)
                if i%8==7: a,b=s.px(x,y); s.step(a+2,b); time.sleep(.05); s.step(a,b)
            raise Problem(f'wanted {x},{y} and got {g}')
    def click_(s,b=1): s.pause(); s.down(b); time.sleep(.11); s.up(b); s.pause(.12,.2)
    def c(s,x,y,b=1,check=True): s.at(x,y,check); s.click_(b)
    def line(s,*pts):
        """a joined-up line with the Line tool; ends with a double click"""
        for p in pts[:-1]: s.c(*p)
        s.at(*pts[-1]); s.pause()
        for _ in 1,2: s.down(); time.sleep(.08); s.up(); time.sleep(.12)
        s.pause()
    def two(s,a,b): s.c(*a); s.c(*b)
    def pick(s,x,y,yes=True):
        """points at an object, then answers the Y?N pointer: left button is yes, right is no"""
        s.c(x,y,1,False); time.sleep(.25)
        if yes is not None: s.click_(1 if yes else 3); time.sleep(.25)
    def fresh(s,fine=1):
        """the program just started, with positions shown, a half-inch grid, and snap to grid"""
        for _ in range(3):
            s.restore(); s.menu('options',9); [(s.menu('options',8,0),time.sleep(.3)) for _ in range(fine)]; s.menu('options',7,0); time.sleep(.4); s.view(); s.goto(300,200); time.sleep(.3); g=s.xy()
            if g and 'Grid:0.5' in s.bar() and all(abs(v*2-round(v*2))<.001 for v in g): return
        raise Problem('the settings did not take')
    def field(s,x,y,text,n=36):
        """clears a text box and types in it"""
        s.click(x,y)
        for k in 'Delete','BackSpace':
            for _ in range(n): s.send('key '+k); time.sleep(.045)
        time.sleep(.2); s.type(text)
    def fileok(s,name,where='DH1',wait=2.5):
        """fills in the program's own file window: device button, name, first button at the bottom left"""
        time.sleep(1.2); s.home()
        if where: s.click(430,178); time.sleep(.8)
        s.field(150,167,name,22); s.click(125,190); time.sleep(wait)
    def saveas(s,name): s.menu('project',3); s.fileok(name)
    def adraw(s,name): s.menu('project',4); s.fileok(name)
    def wbrun(s,cmd):
        """runs one command from the Workbench's own menu"""
        s.goto(300,5); s.down(3); time.sleep(.2); s.goto(40,5); s.move(40,42); time.sleep(.2); s.up(3); time.sleep(.8); s.type(cmd); s.key('Return')
    def color(s,n):
        s.goto(315,5); s.pause(); s.down(3); time.sleep(.25); s.move(*( (300+30*(n%4),20+20*(n//4)) if n<16 else (345,95+10*(n-16)))); time.sleep(.3); s.up(3); time.sleep(.3)
    def ltype(s,n): s.menu('linetype',n)      # 0 to 6; 7 switches Thick on and off
    def grid(s,n): s.menu('options',5,n); time.sleep(.5); s.view() if n<4 else None
    def finer(s,n=1): [s.menu('options',8,0) for _ in range(n)]; time.sleep(.4); s.view()
    def zoom(s,a,b): s.menu('options',1); s.c(*a,1,False); s.c(*b,1,False); time.sleep(.8); s.view()
    def tool(s,n): s.menu('draw',['line','free','box','circle','arc','measure','clone','textsize','cursor'].index(n))
    def edit(s,n,sub=None): s.menu('edit',['erase','size','move','rotate','point','color','ltype','snap'].index(n),sub)
    def text(s,x,y,t):
        s.tool('cursor'); s.c(x,y); s.type(t); time.sleep(.3)
    def group(s,a,b): s.menu('part',3); s.c(*a,1,False); s.c(*b,1,False); time.sleep(.3)
    def plot(s,name):
        """Plot, Drawing, with the HPGL file, at 1:1, to a file on the second drive"""
        s.menu('project',5,1); time.sleep(1.5); s.click(230,54); s.click(125,190); time.sleep(1.5); s.click(315,160); s.click(415,180); s.field(330,204,'DH1:'+name,20); s.key('Return'); time.sleep(.2); s.click(205,225); time.sleep(2.5)
    def prnt(s,name,wait=60):
        """Print, Drawing, on the 24-pin Epson: 180 dots an inch, landscape, 1:1, to a file"""
        s.menu('project',6,1); time.sleep(1.5); s.click(260,82); s.click(125,190); time.sleep(1.5); s.click(255,105); s.click(415,105); s.click(315,160); s.click(415,180); s.field(330,204,'DH1:'+name,20); s.key('Return'); time.sleep(.3); a=grab(); s.click(205,225); f=D+'/work/'+name; t=time.time()
        while time.time()-t<wait and not (time.time()-t>4 and os.path.exists(f) and os.path.getmtime(f)>t-1 and open(f,'rb').read()[-3:].count(12)): time.sleep(.5)      # a finished page ends with a form feed
        else: time.sleep(1.5)
        return a
