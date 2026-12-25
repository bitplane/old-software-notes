"""drive.py - the film's work at the program, line by line, with marks for the cut. Runs on the emulator machine.
drive.py TAKE...  goes through takes at a person's speed. Positions are mm in the drawing: the end view round 36,52, the cut view from x 72 to 107, later 117"""
import sys,os,contextlib; sys.path.insert(0,os.path.expanduser('~/tmp/megacad-film/tools')); from mg import *
import mg
LOG=[]; LINE=['']; N=[0]; RINGS=[]                    # RINGS: from, to, middle and size of the marks that the cut draws round a button
def mark(n): LOG.append((f'{LINE[0]}.{n}',time.time()))
def hold(t): nap(t)
LINGER=[.9]
def pick(p,w=58,h=58):
    """rests on a button, with a mark round it, and then clicks it"""
    move(*p); a=time.time(); hold(LINGER[0]); click(*p); RINGS.append((a,time.time()+.12,p[0],p[1],w,h))
EDITB=(MB['edit'],37)
HOR=(194,264); INL=(145,244)                          # the sizes box: number level, number in the line
@contextlib.contextmanager
def off():
    """work that is left out of the film"""
    mark('cut'); f=FILM[0]; FILM[0]=False; yield
    FILM[0]=f; nap(.3); N[0]+=1; mark(f'on{N[0]}')
FV=[23.5,961.7,8.827]                                 # the film's view
def fresh():
    home(); men('rys','new')
    if waitbox(t=1.2): click(726,514); waitbox(False)       # "Zapamietac?" (save it?): nie
    home(); shot('empty')
    from PIL import Image
    if any(p[0]>180 and p[1]>180 and p[2]<90 for p in Image.open(D+'/shots/empty.png').convert('RGB').crop((116,62,1438,924)).getdata()): lost('not empty')
    V[:]=[114,925.5,3.78]; grid(1,10); home(); view(); home(); V[:]=FV; col(14); width(2); tool(R[0]); key('f'); rclick(); home()
def window(a,b): click(*L[2]); nap(.2); click(*px(*a)); nap(.2); click(*px(*b)); nap(.4)
def enough(): rclick(); nap(.45); rclick(); nap(.45)
def ret(): key('Return'); nap(.4)
def back(n=1):                                        # right clicks where the pointer is, until the main buttons are there
    for _ in range(n): rclick(); nap(.25)
    if not ishome(): 
        for _ in range(3):
            if ishome(): break
            rclick(); nap(.3)
        else: home()
def need(b=True):
    if not waitbox(b): lost(f'box {b}')
def a3():
    mark('left'); move(28,90); move(28,800,1.6); mark('right'); move(85,90,.6); move(85,800,1.6); hold(.6)
def b1():
    move(*R[0]); mark('line'); click(*R[0]); move(520,560); hold(.4); mark('L'); move(230,936); hold(1.3); mark('P'); move(230,951); hold(1.6); mark('both'); hold(1)
def b2(): mark('modus'); move(330,936); hold(1.4); mark('g'); key('g'); hold(2); mark('step'); move(560,520); [move(*px(60+i,48),t=.2) or nap(.12) for i in range(1,9)]; hold(.4)
def b3(): mark('back'); move(200,951); hold(1.6); mark('out'); move(640,560); rclick(); nap(.5); hold(.6); home()
def circle(r): click(*R[9]); nap(.4); g((36,52),(36+r,52)); 
def c1():
    mark('button'); pick(R[9]); nap(.3); key('g'); nap(.2); mark('middle'); g((36,52)); mark('edge'); g((52,52)); hold(.6); mark('bore'); g((36,52),(44,52)); hold(.5); back()
def c2():
    mark('strip'); move(602,53); hold(1); mark('style'); style(2); mark('circle'); click(*R[9]); nap(.3); key('g'); g((36,52),(47,52)); hold(.6); back()
    with off(): style(1)
def d1():
    mark('button'); pick(R[0]); nap(.3); key('g'); nap(.2); mark('flange'); g((72,60),(72,68),(77,68),(77,63)); mark('body'); g((107,63),(107,60),(72,60)); hold(.4); back()
def d2():
    mark('edit'); pick(EDITB,40,20); nap(.5); mark('last'); pick(R[11]); need(); mark('one'); sel(1); key('Tab'); sel(1); hold(.3); ret(); mark('two'); click(*px(95,63)); hold(.3); click(*px(107,61)); hold(.9); back()
def d3():
    click(*EDITB); nap(.4); mark('button'); pick(R[8]); nap(.4); mark('window'); window((69,71),(110,58)); mark('enough'); move(700,700); enough()
def d4():
    mark('axis'); key('g'); g((70,52),(110,52)); need(); hold(.5); mark('n'); sel(1); hold(.5); ret(); hold(.4); home()
def d5(): mark('ends'); click(*R[0]); nap(.3); g((72,44),(72,60)); rclick(); nap(.2); g((107,44),(107,60)); hold(.3); back()
def d6():
    with off(): col(11); width(1); move(1250,840)
    mark('button'); pick(L[11]); need(); hold(.4); mark('pattern')
    click(157,100); nap(.5); mark('red'); pick(L[8]); nap(.4); mark('inside'); click(*px(74,65)); hold(.4); click(*px(74,39)); hold(.4); mark('done'); move(700,700); rclick(); nap(.5); rclick(); hold(1); home()
def d7():
    mark('style'); style(4); mark('colour'); col(10); mark('lines'); click(*R[0]); nap(.3); key('g'); g((18,52),(54,52)); rclick(); g((36,34),(36,70)); rclick(); g((68,52),(111,52)); hold(.4); back()
    with off(): style(1); col(11)
def e1():
    mark('layer'); pick((273,53),104,16); need(); mark('two'); pick((152+64,98),32,16); waitbox(False); nap(.4); move(1250,840); hold(.6)
    with off(): dimbox(); click(*HOR); nap(.2); click(*INL); nap(.2); shot('box'); click(*DB['H']); nap(.4); home(); move(1250,840)
def across(a,b,c): click(*L[12]); need(); nap(.3); click(*DB['H']); nap(.4); key('g'); g(a,b,c); hold(.5)
def e2():
    mark('button'); pick(L[12]); need(); mark('H'); pick(DB['H'],36,30); nap(.4); key('g'); mark('one'); g((77,63)); mark('other'); g((107,62)); mark('put'); move(*px(92,75)); hold(.3); g((107,75)); hold(1); back()
    mark('second'); across((72,68),(107,62),(107,84)); hold(.6); back()
def e3():
    mark('box'); click(*L[12]); need(); mark('V'); move(*DB['V']); a=time.time(); hold(LINGER[0]); RINGS.append((a,time.time()+.1,*DB['V'],36,30)); mark('sign'); pick(DB['dsign'],30,16); hold(.3); mark('flange'); click(*DB['V']); nap(.4); g((72,36),(72,68),(61,60)); hold(.8); back()
def tolerance(a,b):
    sel_=(310,327),(310,347); click(*sel_[0]); sel(a); click(*sel_[1]); sel(b); hold(.4)
def e4():
    mark('box'); click(*L[12]); need(); mark('button'); pick(DB['tol'],30,16); nap(.6); mark('type'); click(310,327); sel('+0.035'); click(310,347); sel('+0.022'); hold(.5); click(208,377); nap(.5); mark('place'); click(*DB['V']); nap(.4); g((106,41),(106,63),(132,58)); nap(.3); back(); mark('there'); move(1250,840); hold(2)
def e5():
    mark('box'); click(*L[12]); need(); click(*DB['tol']); nap(.6); mark('type'); click(310,327); sel('+0.205'); click(310,347); sel('+0.095'); hold(.4); click(208,377); nap(.5); mark('place'); click(*DB['D2']); nap(.5); click(*px(41.7,57.7)); nap(.4); g((58,28)); nap(.4); g((58,28)); nap(.3); back(); mark('there'); move(1250,840); hold(2)
def note(s,p): click(*L[9]); need(); nap(.2); key('Home','shift+End'); typ(s); hold(.2); ret(); key('g'); g(p); hold(.2); home()
def e6():
    with off(): tool(L[8]); need(); click(398,144); sel(3); click(274,362); nap(.4); home(); move(1250,840)
    mark('note'); note('Hinge bush, bronze, make 1',(16,16)); mark('corner'); note('End corner 1 x 45 deg.',(16,9)); mark('save')
    with off(): saveas(NAME[0]); home(); move(1250,840)
    mark('saved'); hold(1)
NAME=['BUSH30.PRT','BUSH40.PRT']
def f1(): mark('still'); move(*px(82,64.5)); hold(.4); move(*px(104,64.5),1.2); hold(.5); move(*px(98,77)); hold(1.2)
def f2():
    mark('edit'); pick(EDITB,40,20); nap(.5); mark('stretch'); pick(R[5]); nap(.5); mark('window'); click(*px(90.5,95)); nap(.3); mark('corner'); click(*px(148.5,27)); hold(.7)
def f3():
    mark('hold'); key('g'); g((107,63)); hold(.8); mark('over'); move(*px(117,63)); nap(.3); mark('go'); g((117,63)); nap(.6); hold(.3)
def f4():
    move(1250,840); home(); key('r'); nap(.8); mark('longer'); hold(3); mark('numbers'); hold(3.2); mark('still'); hold(2)
def f5(): mark('only'); hold(5)
def measure(xr):
    """where the drawing is on the screen now, read from its yellow lines: they go from x 20 to xr, and evenly up and down from y 52"""
    from PIL import Image
    move(640,930); nap(.3); shot('all'); im=Image.open(D+'/shots/all.png').convert('RGB').crop((116,62,1438,924)); q=im.load()
    p=[(x,y) for y in range(im.height) for x in range(im.width) if q[x,y][0]>180 and q[x,y][1]>180 and q[x,y][2]<90]
    x0=min(a for a,b in p)+117; x1=max(a for a,b in p)+116; y0=min(b for a,b in p)+62; y1=max(b for a,b in p)+62
    k=(x1-x0)/(xr-20); V[:]=[x0-20*k,(y0+y1)/2+52*k,k]
def backview(xr=117):
    """the film's view again: the same window round the same millimetres"""
    home(); click(*ZALL); nap(.9); click(*ZOUT); nap(.8); home(); measure(xr)
    click(*ZWIN); nap(.3); click(*px(10.05,102)); nap(.3); click(*px(160.05,4.1)); nap(.8); home(); measure(xr); print('view',[round(i,2) for i in V])
def reopen(n,xr):
    """open a saved drawing again in the film's view, with the attributes that the sizes were drawn with"""
    home(); men('rys','new')
    if waitbox(t=1.2): click(726,514); waitbox(False)
    home(); men('rys','load'); need(); nap(.3); typ('C:\\D\\'+n); key('Return'); nap(1.5); home(); grid(1,10); home(); col(11); width(1); style(1); layer(2); home(); backview(xr)
def g1():
    with off(): saveas(NAME[1]); home(); click(*ZOUT); nap(.7); home(); measure(117); move(1250,840)
    mark('edit'); click(*EDITB); nap(.5); mark('scale'); pick(R[7]); nap(.4); mark('window'); window((65,80),(124,33)); move(500,800); enough(); mark('point'); key('g'); g((56,146)); need(); mark('two'); sel(2); hold(.4); ret(); need(); mark('copy'); sel(1); hold(.4); ret(); hold(.5); home()
    mark('all'); click(*ZALL); nap(.7); move(330,860); hold(1)
def g2(): mark('eighty'); hold(4)
def g4(): mark('still'); hold(5)
def g3():
    mark('u'); key('u'); nap(.7); hold(1.2)
    with off(): backview(); shot('afteru'); move(1250,840)
def h1(): mark('save'); hold(2)
def h2(): mark('still'); hold(3)
TAKES=['a3 b1 b2 b3 c1 c2 d1 d2 d3 d4 d5 d6 d7'.split(),'e1 e2 e3 e4 e5 e6'.split(),'f1 f2 f3 f4 f5 g1 g2 g4 g3'.split()]
def take(n,ready=True):
    if ready and n==0: fresh()
    if ready and n==2: reopen(NAME[0],107)
    elif n!=2: V[:]=FV
    FILM[0]=True; dn=time.time()
    for l in TAKES[n]:
        LINE[0]=l; mark('start'); t=time.time(); c0=len(LOG); globals()[l](); mark('end'); cut=0; m=LOG[c0-1:]
        for (a,x0),(b,x1) in zip(m,m[1:]):
            if a.endswith('.cut'): cut+=x1-x0
        print(f'{l} {time.time()-t:5.1f} s, of it left out {cut:.1f}',flush=True); shot('line_'+l)
    FILM[0]=False
if __name__=='__main__':
    for n in sys.argv[1:]: take(int(n))
