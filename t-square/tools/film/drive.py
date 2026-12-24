"""drive.py - the film's drawing, one function for each line of the script, in the real program. Sizes are real millimetres; the sheet is A3 at 1:2"""
from tsq import *
import math
VERB=False; LOG=[]; LINE=['']; hold=time.sleep
def mark(k): LOG.append((LINE[0]+'.'+k,time.time())); print('  @',LINE[0]+'.'+k)
CUT=[0.0]
class off:
    """with off(s): more of the same kind, done fast and cut out of the film"""
    def __init__(o,s): o.s=s
    def __enter__(o): mark('cut'); o.t=time.time(); o.v=o.s.speed; o.s.speed=8
    def __exit__(o,*a): o.s.speed=o.v; CUT[0]+=time.time()-o.t; mark('back')
M=(215,200); S=(630,200); P=(200,455); Q=395; Y=455      # motor shaft, saw shaft, pulley from the front, middle of the section
r2=lambda p:(round(p[0],2),round(p[1],2))
def pol(c,r,a): return r2((c[0]+r*math.cos(math.radians(a)),c[1]+r*math.sin(math.radians(a))))
class Film(TSq):
    f=1.45/2         # screen dots for a real millimetre, whole sheet
    x0=y0=0
    def crossing(s,im=None):
        """where the dotted cross is: the row and the column that have dots right at both edges of the drawing"""
        a=np.asarray(im or grab()).astype(int).sum(2)>0
        def one(m,n):
            best=None
            for i in range(n):
                l=m(i); q=[z[:24].mean() for z in (l,l[::-1])]
                if all(.2<v<.8 for v in q) and .2<l.mean()<.8: best=(abs(l.mean()-.45),i) if best is None else min(best,(abs(l.mean()-.45),i))
            return best and best[1]
        y=one(lambda i: a[18+i,:],445); x=one(lambda i: a[18:463,i],640)
        return None if x is None or y is None else (x,18+y)
    def sync(s):
        c=s.crossing() if any(y==0 and 'Xd' in w for y,_,w in lines(None,(0,0,640,16))) else None
        if c: s.x,s.y=c; s.fx=s.fy=0; return c
        return super().sync()
    def go(s,t,i,nth=0):
        """picks a command and makes sure that it stays"""
        for k in range(3):
            s.menu(t,i,nth); time.sleep(.45)
            if not s.idle(): return
            print('(command left again)',t,i)
        raise Problem('no '+i)
    def px(s,x,y): return s.f*(x-s.x0)-1,462-s.f*(y-s.y0)
    def at(s,*pts):
        super().at(*pts); s.x,s.y=map(round,s.px(*pts[-1])); s.fx=s.fy=0
    def mouse(s,x,y,press=True):
        """moves the cross to (x,y) as a hand does, checks the position line, and clicks"""
        w=s.px(x,y)
        for go in range(5):
            s.still(.12); c=s.crossing()
            if VERB: print('     mouse',(x,y),'cross',c,'want',w)
            if c and max(abs(c[0]-w[0]),abs(c[1]-w[1]))<(1.6 if go<3 else 4.5): break
            if go==0 or not c or max(abs(c[0]-w[0]),abs(c[1]-w[1]))>25: s.move(*w)
            else: T.XTestFakeRelativeMotionEvent(dpy(),round(w[0]-c[0]),round(w[1]-c[1]),0); X.XFlush(dpy())
            time.sleep(.15)
        else: raise Problem(f'the cross is at {c}, not {w}')
        p=s.where()
        if press: s.press(1); time.sleep(.3)
        return p
    def cmd(s,t,i,*p,nth=0,log=False):
        """a command, then: (x,y) typed; ['m',x,y] with the mouse; '!F8' a key; other text typed"""
        s.go(t,i,nth); hold(.2/s.speed)
        for q in p:
            if isinstance(q,tuple): s.at(q); s.still(.2)
            elif isinstance(q,list): s.mouse(*q[1:]); s.still(.2)
            elif q.startswith('!'): s.key(q[1:]); time.sleep(.2); s.still(.3)
            else: s.type(q); time.sleep(.15); s.still(.25)
            s.nag()
            if log: print('   ',q,'->',s.show())
    def lines_(s,*q): s.opt('LINES',**{f'q{i+1}':v for i,v in enumerate(q)})
    def circ(s,c,*rr): s.cmd('CIRCLES','Circle',*[p for r in rr for p in (c,(c[0]+r,c[1]))]); s.home()
    def path(s,*p): s.line(*p)
    def see(s,item='Sheet View'): s.menu('DISPLAY',item); s.still(.6); s.home()
    def erase(s,t,i,*p):
        s.go(t,i); hold(.2/s.speed)
        for q in p:
            if isinstance(q,list): s.mouse(*q[1:])
            else: s.at(q)
            t0=time.time()
            while 'Y or N' not in s.show() and time.time()-t0<3: time.sleep(.05)
            print('  erase',q,s.show()[:60]); hold(.5/s.speed)
            if 'Y or N' not in s.show(): raise Problem('nothing to erase: '+s.show())
            s.key('y'); time.sleep(.5); s.still(.5)
        s.home()
    def setbox(s,what,**q): s.menu('BOX_EDIT',what); s.walk(**q); s.home()
def b2(s):
    s.menu('OPTIONS','Sheet Size'); hold(.6/s.speed); s.type('3'); hold(.5/s.speed); s.key('Return'); s.still(.5); s.home(); mark('scale'); s.menu('OPTIONS','Ruler Scale'); hold(.6/s.speed); s.type('2'); mark('two'); hold(.8/s.speed); s.key('Return'); s.still(.4); s.home()
def c1(s): s.lines_(1,3,1); mark('rect'); s.cmd('LINES','Rectangle',(45,60),(775,90)); s.home(); mark('base')
def c2(s):
    s.lines_(6,4,2); mark('six'); s.path((130,200),(745,200)); s.path((215,45),(215,300)); mark('gap'); s.path((630,15),(630,315))
    with off(s): s.lines_(1,1,1)
def d1(s): s.circ(M,50); mark('big'); s.circ(S,115); mark('there')
def d3(s): s.zoom(265,20,90); mark('close'); shot('close'); hold(3/s.speed); s.see(); mark('out')
def d4(s): s.erase('CIRCLES','Erase Circ',['m',630,315],['m',215,250]); mark('gone')
def d5(s): s.lines_(1,5,1); mark('new'); s.cmd('CIRCLES','Circle',M,(175,200)); s.home(); mark('small'); s.circ(S,92); mark('big')
def e4(s): s.lines_(1,1,1); s.circ(M,43); mark('rim'); s.circ(S,95)
def e1(s):
    with off(s): s.lines_(1,5,1)
    mark('tan')
    s.cmd('LINES','Tan to 2 Arc',['m',215,240],['m',630,292]); mark('four'); hold(2/s.speed); s.mouse(420,268); mark('picked'); hold(.6/s.speed); s.home()
    s.cmd('LINES','Tan to 2 Arc',['m',215,160],['m',630,108],['m',420,132]); s.home(); mark('both')
def e2(s):
    hold(.5); s.menu('TRIM',[m for t,m in MENUS if t=='TRIM'][0][0],wait=False); time.sleep(.4); mark('trim'); print(s.show()); shot('trim'); hold(2/s.speed); s.key('space'); s.still(.4); s.home(); mark('erase')
    s.erase('CIRCLES','Erase',['m',243.3,228.3],['m',243.3,171.7],['m',550.3,246]); s.see('Redraw Sheet'); mark('belt')
def f1(s): hold(0); s.lines_(7,7,3); mark('guard'); s.path((125,90),(125,290),(520,325),(755,325),(755,90)); mark('drawn')
def f2(s):
    s.opt('ARCS',item='Options#2',q1=7,q2=7,q3=3,q4=60); mark('radius')
    s.cmd('ARCS','Lin to Lin',['m',755,250],['m',680,325],['m',738,308]); mark('t'); hold(1/s.speed); s.key('t'); s.still(.5); print(s.show()); mark('one')
    for q in (125,220),(200,296.6),(142,276): s.mouse(*q); s.still(.3)
    print(s.show()); s.key('t'); s.still(.5); s.home(); mark('two')
    with off(s): s.opt('ARCS',item='Options#2',q1=1,q2=1,q3=1,q4=60); s.lines_(1,1,1)
    s.see('Redraw Sheet')
def g0(s):
    """the motor and the saw's stand, sped up"""
    s.lines_(1,3,1); s.circ(M,75); mark('motor'); s.path((140,90),(140,102),(290,102),(290,90)); 
    with off(s): s.path((185,102),(185,131.3)); s.path((245,102),(245,131.3)); s.path((525,90),(525,102),(595,102),(595,90)); s.path((665,90),(665,102),(735,102),(735,90)); s.path((585,102),(585,116.3)); s.path((675,102),(675,116.3))
def g4(s):
    s.lines_(4,3,1); mark('dashed'); [s.path((x,60),(x,90)) for x in (135,185)]
    with off(s): [s.path((x,60),(x,90)) for x in (245,295)]; s.lines_(1,1,1)
def g1(s):
    with off(s): s.lines_(1,1,1)
    s.cmd('LINES','Rectangle',(484,400),(516,404),(488,404),(512,414)); s.home(); mark('drawn')
    with off(s): s.path((496,404),(496,414)); s.path((504,404),(504,414)); s.see('Redraw Sheet')
    mark('save'); s.menu("SYM's",'Save'); s.still(.4); print(s.show()); shot('sv1')
    for q in (478,394),(522,420): s.mouse(*q); s.still(.4); print(q,s.show())
    s.at((500,400)); s.still(.4); print(s.show()); s.key('n'); s.still(.5); print(s.show()); mark('name'); s.type('BOLT'); hold(.6/s.speed); s.key('Return'); s.still(1); print(s.show()); s.home(); mark('saved')
def g1x(s): s.cmd('BOX_EDIT','Box Erase',['m',470,388],['m',530,426],log=True); s.yes(3); s.home(); s.see('Redraw Sheet'); mark('gone')
def g2(s):
    s.menu("SYM's",'Options',wait=False); mark('trap'); s.still(.3); print(s.show()); shot('trap')
    for j,v in enumerate(('BOLT','1','1','0','1')): s.still(.3); print(s.show()); hold((1.1 if j in (1,2) else .3)/s.speed); s.type(v); hold(.3/s.speed); s.key('Return')
    s.home()
def g3(s):
    s.cmd("SYM's",'Draw'); hold(.5/s.speed); s.type('BOLT'); hold(.4/s.speed); s.key('Return'); s.still(.4); mark('draw'); [s.at((x,102)) or s.still(.4) for x in (160,270,545,715)]; print(s.show()); mark('four')
    with off(s): s.home(); g1x(s)

f2_=lambda x,y:(round(Q+x,2),round(Y+y,2))
def h1(s):
    with off(s): s.lines_(1,1,1)
    s.cmd('CIRCLES','Circle',P,(295,455),P,(278,455),P,(230,455)); mark('rings'); s.home()
    with off(s): s.lines_(6,4,2); s.path((95,455),(305,455)); s.path((200,350),(200,560)); s.lines_(1,1,1)
def h2(s):
    a=math.degrees(math.asin(4/15)); L=pol(P,15,90+a); R=pol(P,15,90-a); mark('part')
    s.cmd('CIRCLES','Part Circ',P,L,R); s.home(); mark('gap'); s.path(L,(196,473),(204,473),R); mark('slot')
def h3(s):
    s.cmd('CIRCLES','Circle',(200,509),(216,509)); s.home(); mark('one'); s.setbox('Rad Repeat',q1=5,q2=60); mark('five')
    s.cmd('BOX_EDIT','Box Copy',['m',180,529],['m',222,489],log=True); shot('bc1')
    if 'Y or N' in s.show(): s.key('y'); s.still(.4)
    s.at(P); s.still(.4); print(s.show()); shot('bc2'); s.at(P); s.still(1); print(s.show()); s.yes(2); s.home(); mark('six')
def h4(s): s.setbox('Rad Repeat',q1=0); mark('zero')
def hatchset(s): s.opt('AREAS',q1=1,q2=6,q3=2,q4=45,q5=4)
RIM=[(-10,95),(-6.5,95),(-2.5,83),(2.5,83),(6.5,95),(10,95),(10,78),(6,78),(6,70),(-6,70),(-6,78),(-10,78),(-10,95)]
def i1(s):
    with off(s): s.zoom(130,178,138)
    mark('rim'); s.path(*[f2_(*q) for q in RIM[:4]])
    with off(s): s.path(*[f2_(*q) for q in RIM[3:]])
    mark('closed'); hatchset(s); s.hatch(f2_(-10,86)); mark('hatched'); s.home()
def i2(s):
    s.menu('BOX_EDIT','Options'); mark('box'); s.walk(q1=1,q2=1,q3=180); s.home(); mark('turned')
    s.cmd('BOX_EDIT','Box Copy',f2_(-16,34),f2_(16,102)); s.at(f2_(0,0)); s.still(.4); s.at(f2_(0,0)); s.still(1); print(s.show()); mark('copy'); s.yes(2); s.home()
    with off(s): s.menu('BOX_EDIT','Options'); s.walk(q1=1,q2=1,q3=0); s.home()
def hub(k,b): return [(-6,38*k),(-6,30*k),(-22.5,30*k),(-22.5,b),(22.5,b),(22.5,30*k),(6,30*k),(6,38*k),(-6,38*k)]
def i3(s):
    H=[f2_(*q) for q in hub(1,18)]; s.path(*H[:4])
    with off(s): s.path(*H[3:])
    s.hatch(f2_(-15,30)); s.home(); mark('half')
    with off(s): s.path(*[f2_(*q) for q in hub(-1,-15)])
    s.hatch(f2_(-15,-30)); s.home(); mark('half2')
def i4(s):
    with off(s):
        for k in 1,-1: s.path(f2_(-6,70*k),f2_(-6,38*k)); s.path(f2_(6,70*k),f2_(6,38*k))
        s.path(f2_(-22.5,18),f2_(-22.5,-15)); s.path(f2_(22.5,18),f2_(22.5,-15)); s.path(f2_(-22.5,15),f2_(22.5,15)); s.lines_(6,4,2); s.path(f2_(-35,0),f2_(35,0)); s.lines_(1,1,1); s.see()
    s.see('Redraw Sheet')
DIM=dict(q1=2,q2='B',q3=4,q4=6,q5=8,q6=1,q7=5,q8=1,q9=1,q10=0,q11=0)
def j1(s): s.opt('DIMS',**DIM); mark('set')
def dim(s,*p): s.cmd('DIMS','Line Dims',*p); s.home()
def j2(s): dim(s,(215,45),(630,45),(630,22)); mark('level'); dim(s,(745,90),(745,200),(800,200)); mark('up')
def j3(s): dim(s,f2_(10,-95),f2_(10,95),(470,550)); dim(s,f2_(-10,95),f2_(10,95),f2_(10,112)); dim(s,f2_(-22.5,-30),f2_(22.5,-30),(417.5,340))
def words(s,h=8,w=5,pen=1,font=1): s.opt('TEXT',q1=h,q2=w,q3=-1,q4=0,q5=0,q6=pen,q7=5,q8=font)
def label(s,a,b,w): s.cmd('TEXT','Label',a,b,w+'\n'); s.home()
def j4(s):
    with off(s): words(s)
    label(s,(630,104),(665,28),'15 CLEAR'); mark('clear'); label(s,(630,325),(655,355),'GUARD, 30 CLEAR')
def j4b(s):
    with off(s): label(s,(139.4,420),(115,385),'6 HOLES 32'); label(s,(185,429),(135,342),'HUB 60'); label(s,(207.5,442),(265,342),'BORE 30'); label(s,(135,70),(120,30),'SLOTS 50')
def j5(s):
    with off(s): words(s,14,8,7,3)
    s.cmd('TEXT','Input',(520,520),'SAW DRIVE\n',log=True); s.home()
    with off(s): words(s,8,7)
    N=list(enumerate(('MOTOR 3450, SAW 1500','MOTOR PULLEY 80','SAW PULLEY 184','WHERE THE BELT RUNS','BELT 1250 LONG','KEYWAY 8 WIDE, 3 DEEP','SCALE 1 TO 2, IN MM')))
    def note(q): s.cmd('TEXT','Input',(520,492-18*q[0]),q[1]+'\n'); s.home()
    note(N[0])
    with off(s): [note(q) for q in N[1:]]

def a3(s): s.move(320,250); hold(3)
def e3(s): s.move(560,120); hold(3)
def k3(s): s.home(); s.see('Redraw Sheet'); s.move(612,440); s.still(1); hold(1); mark('still'); shot('final'); hold(4)
def b1(s):
    mark('more'); s.click(620,7); s.still(.5); hold(1/s.speed); s.click(620,7); s.still(.5); hold(1/s.speed); s.click(620,7); s.still(.5); mark('first')
    s.menu('LINES','Rectangle',b=3); s.still(.6); mark('help'); print(s.show()); shot('help'); hold(2.5/s.speed); s.key('End'); s.still(.5); s.home(); mark('shut')
def j6(s):
    for m in 'off','on':
        s.menu('LEVELS','Set Levels'); s.still(.4); s.click(266,392); s.still(.4); hold(.4/s.speed); s.click(530,424); s.still(.5); s.home(); s.see('Redraw Sheet'); mark(m); shot('lev'+m); hold(1.2/s.speed)
def k1(s,name='SAW DRIVE'):
    s.menu('FILE','Save Drawing'); t0=time.time()
    while 'drawing name' not in s.ask() and time.time()-t0<60: time.sleep(.1)
    mark('name'); s.type(name); hold(.4/s.speed); s.key('Return'); time.sleep(.3); s.still(.4); s.type('1'); hold(.4/s.speed); s.key('Return'); s.yes(4); s.home(); mark('saved')
def k2(s,name='SAWDRIVE'):
    for i in 'Make DXF','Make HPGL': s.menu('OUTPUT',i); s.still(.4); mark(i[5:]); s.type(name); hold(.4/s.speed); s.key('Return'); time.sleep(.5); s.yes(3); s.home()
    mark('done')
TAKES=['a3 b1 b2 c1 c2 d1 d3 d4 d5 e1 e2 e3 e4'.split(),'f1 f2 g0 g1 g2 g3 g4'.split(),'h1 h2 h3 h4 i1 i2 i3 i4'.split(),'j1 j2 j3 j4 j4b j5 j6 k1 k2 k3'.split()]
def prepare(s,n):
    """off camera: folder, clean sheet or the drawing so far, and the settings that the film does not show"""
    s.home(); s.menu('FILE','Change Dir'); s.type('WORK\n'); s.still(.5); s.type('SAW\n'); s.still(.8)
    for i in range(3):
        if 'Y or N' in s.show(): s.key('y'); s.still(.8)
    s.home()
    if n==0: s.clear(); s.home()
    else:
        s.menu('FILE','Get Drawing'); s.still(1); print(s.show()); s.type(open(f'saved{n-1}').read().strip()+'\n'); time.sleep(1); s.still(1.5); print(s.show()); s.yes(3); s.home()
        s.menu('OPTIONS','Ruler Scale'); s.walk(q1=2); s.home()
    s.menu('OPTIONS','Cursor Step'); s.walk(q1=.25); s.home(); s.lines_(1,1,1); s.opt('CIRCLES',q1=1,q2=1,q3=1); s.opt('ARCS',item='Options#2',q1=1,q2=1,q3=1,q4=60); s.see()
def take(s,n,only=None):
    for l in only or TAKES[n]:
        LINE[0]=l; mark('start'); t=time.time(); CUT[0]=0; globals()[l](s); s.nag(); mark('end'); print(f'= {l} {time.time()-t-CUT[0]:.1f}',flush=True); shot(l)

def shot(n): im=grab(); im.save(f'{D}/shots/{n}.png'); print(n+'.png',file=open(D+'/shots/new.txt','a'))
