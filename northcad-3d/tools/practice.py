# practice.py - draws at a person's speed, without reading the screen: everything from the cursor keys, as somebody would
import time
PL=['FB','TB','LR']                                             # the order that D goes through
class Walk:
    """the view is turned less than 90 degrees, so Right is +X or +Y and Up is +Z or +Y"""
    def __init__(w,s,unit=100,rate=.16): w.s=s; w.p=[0,0,0]; w.pl=0; w.u=unit; w.n=0; w.rate=rate; w.pts=0
    def key(w,k): w.s.key(k); w.n+=1; time.sleep(w.rate*w.s.r.uniform(.6,1.4))
    def unit(w,u):
        if u!=w.u: w.key('F9'); time.sleep(.2); w.s.type(f'{u}\n'); time.sleep(.2); w.u=u
    def plane(w,to):
        while PL[w.pl]!=to: w.key('d'); w.pl=(w.pl+1)%3
        time.sleep(.1)
    def go(w,x,y,z,enter=True):
        d=[(b-a)/w.u for a,b in zip(w.p,(x,y,z))]
        assert all(abs(v-round(v))<1e-6 for v in d),(w.p,(x,y,z),w.u)
        d=[round(v) for v in d]
        axes=dict(FB=(0,2),TB=(0,1),LR=(1,2))
        while any(d):
            need={i for i in range(3) if d[i]}
            cur=PL[w.pl]; best=max((cur,*PL),key=lambda q:(len(need&set(axes[q])),q==cur)); w.plane(best); h,v=axes[best]
            while d[h] and d[v]:
                w.key({(1,1):'Prior',(1,-1):'Next',(-1,1):'Home',(-1,-1):'End'}[(1 if d[h]>0 else -1,1 if d[v]>0 else -1)]); d[h]-=1 if d[h]>0 else -1; d[v]-=1 if d[v]>0 else -1
            while d[h]: w.key('Right' if d[h]>0 else 'Left'); d[h]-=1 if d[h]>0 else -1
            while d[v]: w.key('Up' if d[v]>0 else 'Down'); d[v]-=1 if d[v]>0 else -1
        w.p=[x,y,z]
        if enter: time.sleep(.15); w.key('Return'); w.pts+=1
    def line(w,*pts):
        w.key('Return')                                         # LINES, the pointer is on it already
        for p in pts: w.go(*p)
        w.key('Escape')
def check(s,w):
    p=s.pos()[:3]; print('   cursor',p,'expected',tuple(w.p),'OK' if tuple(w.p)==p else 'WRONG','keys',w.n,'points',w.pts)
def shed(s,w,shot):
    """a garden shed: floor, walls, gable roof, door, window"""
    t0=time.time(); say=lambda m:(print(f'{time.time()-t0:6.1f} {m}'),check(s,w),s.item('LINES',go=False))
    s.item('LINES',go=False); w.unit_key=None
    w.key('Return'); w.unit(500); w.key('Escape'); w.pl=0
    X,Y=1000,1500
    w.line((-X,-Y,-1000),(X,-Y,-1000),(X,Y,-1000),(-X,Y,-1000),(-X,-Y,-1000),(-X,-Y,500),(X,-Y,500),(X,Y,500),(-X,Y,500),(-X,-Y,500)); say('floor and eaves'); shot('shed1')
    for x,y in((X,-Y),(X,Y),(-X,Y)): w.line((x,y,-1000),(x,y,500))
    say('corners')
    w.line((-X,-Y,500),(0,-Y,1500),(X,-Y,500)); w.line((-X,Y,500),(0,Y,1500),(X,Y,500)); w.line((0,-Y,1500),(0,Y,1500)); say('roof'); shot('shed2')
    s.color(4); s.item('LINES',go=False); w.key('Return'); w.unit(100); w.key('Escape')
    w.line((-300,-Y,-1000),(-300,-Y,200),(300,-Y,200),(300,-Y,-1000)); w.line((200,-Y,-400),(200,-Y,-300)); say('door')
    s.color(6); s.item('LINES',go=False)
    w.line((X,-500,-300),(X,500,-300),(X,500,200),(X,-500,200),(X,-500,-300)); w.line((X,0,-300),(X,0,200)); say('window'); shot('shed3')
def mast(s,w,shot):
    """a lattice mast: four legs that lean in, rings and cross braces, and an aerial"""
    t0=time.time(); say=lambda m:(print(f'{time.time()-t0:6.1f} {m}'),check(s,w),s.item('LINES',go=False))
    s.item('LINES',go=False); L=[(1000,-2400),(800,-1200),(600,0),(400,1200),(200,2400)]; C=((-1,-1),(1,-1),(1,1),(-1,1))
    w.key('Return'); w.unit(200); w.key('Escape')
    for n,(r,z) in enumerate(L):
        w.line(*[(a*r,b*r,z) for a,b in C+C[:1]]); say(f'ring {n+1}')
    shot('mast1')
    for n,(a,b) in enumerate(C[::-1]):                          # down one leg and up the next, so the cursor never travels for nothing
        e=((a*200,b*200,2400),(a*1000,b*1000,-2400)); w.line(*(e if n%2==0 else e[::-1]))
    say('legs'); shot('mast2'); s.color(6); s.item('LINES',go=False)
    w.line(*[((-1)**n*r,-r,z) for n,(r,z) in enumerate(L)]); w.line(*[(r,(-1)**n*r,z) for n,(r,z) in enumerate(L)][::-1])
    say('braces on two sides'); s.color(14); s.item('LINES',go=False); w.line((0,0,2400),(0,0,2800)); say('aerial'); shot('mast3')
