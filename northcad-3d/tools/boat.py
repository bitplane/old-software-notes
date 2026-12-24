# boat.py - the boat: its lines, and drawing it at a person's speed in the program
import time
Z,B=-1200,-1800                                                    # the edge of the hull, and its bottom
RIM=[(0,-2000,-1000),(-600,-1000,Z),(-800,400,Z),(-600,1800,-1000),(600,1800,-1000),(800,400,Z),(600,-1000,Z),(0,-2000,-1000)]
FLOOR=[(0,-1600,B),(-400,-1000,B),(-600,400,B),(-400,1800,-1600),(400,1800,-1600),(600,400,B),(400,-1000,B),(0,-1600,B)]
PARTS=[(1,RIM),(1,FLOOR),(1,[RIM[0],FLOOR[0]])]+[(1,[RIM[i],FLOOR[i]]) for i in(6,5,4,3,2,1)]
MAST=[(0,-600,B),(0,-600,2200)]; BOOM=[(0,-600,-600),(800,1400,-600)]
MAIN=[(0,-400,-400),(0,-400,2000),(600,1200,-400),(0,-400,-400)]; JIB=[(0,-1800,-800),(0,-800,1400),(200,-800,-400),(0,-1800,-800)]
SEAT=[(-600,400,-1400),(600,400,-1400),(600,800,-1400),(-600,800,-1400),(-600,400,-1400)]
RUDDER=[(0,1800,-1000),(0,2200,-1000),(0,2200,-2000),(0,1800,-2000),(0,1800,-1000),(0,1200,-1000)]
PARTS+=[(2,MAST),(2,BOOM),(4,MAIN),(4,JIB),(6,SEAT),(6,RUDDER)]
from practice import Walk,PL
class Boat(Walk):
    """works the program without reading the screen, as somebody would. t = the times, by the name of the script line"""
    MODEL='XYZ MOVE SCALE LINES SNAP COLORS PICK ERASE ALL SAVE VIEW MAIN'.split()
    def __init__(w,s,rate=.15,shot=None): super().__init__(s,100,rate); w.m=0; w.log=[]; w.t0=time.time(); w.shot=shot
    def mark(w,name): w.log.append((name,round(time.time()-w.t0,1)))
    def rest(w,a=.6): time.sleep(a)
    def keys(w,*k):
        for x in k:
            n=1
            if '*' in x: x,n=x.split('*')
            for _ in range(int(n)): w.key(x)
    def menu(w,name,go=True):
        i=w.MODEL.index(name); w.keys(*(['Down']*(i-w.m) if i>w.m else ['Up']*(w.m-i))); w.m=i; w.rest(.25)
        if go: w.key('Return'); w.rest(.3)
    def view(w,k,plane=None):
        """F2 to F6"""
        if k=='F2': w.key('F2'); w.pl=0
        else: w.key(k); w.pl=PL.index({'F3':'LR','F4':'LR','F5':'TB','F6':'FB'}[k])
        w.rest(.5)
    def snap(w,at): w.key('period'); w.p=list(at); w.rest(.3)
    def enter(w): w.rest(.1); w.key('Return'); w.pts+=1
    def color(w,n): w.menu('COLORS'); w.keys('Down*2','Return'); w.rest(.3); w.keys(f'Down*{n}'); w.rest(.2); w.key('Return'); w.rest(.3); w.m=0
    def ok(w,what=''):
        p=w.s.pos()[:3]; t=time.time(); print(('ok   ' if tuple(w.p)==p else 'WRONG'),what,p,tuple(w.p)); 
# the film: each scene marks the moments that go with the words. A mark ID is where a line starts, ID.x a moment within it
def opening(w):
    w.mark('a2'); w.rest(3)
    w.mark('a3'); w.key('Down'); w.rest(.7); w.key('Up'); w.rest(.8); w.mark('a3.go'); w.key('Return'); w.rest(1.4); w.mark('a3.name'); w.key('F1'); w.rest(.5); w.s.type('BOAT\n'); w.rest(1.2)
    w.mark('b1'); w.menu('XYZ'); w.rest(.4); w.mark('b1.turn'); w.keys('Right*6'); w.rest(.4); w.mark('b1.up'); w.keys('Up*2'); w.rest(.4); w.mark('b1.go'); w.key('Return'); w.rest(1)
def hull(w):
    w.mark('c1'); w.menu('LINES'); w.rest(.4); w.mark('c1.unit'); w.unit(200); w.rest()
    w.mark('c2'); w.keys('Right*2','Up*2'); w.p=[400,0,400]; w.rest(); w.mark('c2.d'); w.keys('d'); w.pl=1; w.rest(.4); w.keys('Up*2'); w.p[1]+=400; w.rest(); w.mark('c2.again'); w.keys('d'); w.pl=2; w.rest(.4); w.keys('Left*2'); w.p[1]-=400; w.rest()
    w.mark('c3'); w.go(*RIM[0],enter=False); w.rest(.5); w.mark('c3.go'); w.enter(); w.rest(.7)
    w.mark('c4'); [w.go(*p) for p in RIM[1:]]; w.key('Escape'); w.rest()
    w.mark('c5'); w.key('Return'); [w.go(*p) for p in FLOOR]; w.mark('c5.up'); w.go(*RIM[0]); w.rest(.4); w.mark('c5.let'); w.key('Escape'); w.rest()
def ribs(w,wrong=(-400,-1000,B)):
    w.mark('d1'); w.key('Return'); w.go(*RIM[6],enter=False); w.rest(.3); w.mark('d1.side'); w.view('F4'); w.enter(); w.keys('Down*2'); w.p[2]-=400; w.rest(.4); w.mark('d1.snap'); w.snap(wrong); w.rest(.8); w.enter(); w.key('Escape'); w.rest()
    w.mark('d2'); w.rest(.5); w.mark('d2.back'); w.view('F2'); w.rest(1.5)
    w.mark('d3'); w.menu('ERASE'); w.key('Return'); w.rest(1); w.mark('d3.on'); w.key('space'); w.rest(1); w.key('space'); w.rest(1); w.mark('d3.go'); w.key('Return'); w.rest(1)
    w.mark('d4'); w.menu('LINES')
    for n,(a,b) in enumerate(((FLOOR[1],RIM[1]),(RIM[2],FLOOR[2]),(FLOOR[3],RIM[3]),(RIM[4],FLOOR[4]),(FLOOR[5],RIM[5]),(RIM[6],FLOOR[6]))):
        w.go(*a); up=b[2]>a[2]
        if 'LR' not in PL[w.pl] and PL[w.pl]!='FB': w.plane('LR')
        if n==0: w.rest(.3); w.mark('d4.up')
        w.keys(('Up' if up else 'Down')+'*3'); w.p[2]+=600 if up else -600
        if n==0: w.rest(.3); w.mark('d4.snap')
        w.snap(b)
        if n==0: w.mark('d4.go')
        w.enter(); w.key('Escape'); w.rest(.15)
        if n==0: w.rest(.3); w.mark('d4.more')
        w.key('Return'); w.rest(.1)
    w.key('Escape'); w.rest()
def spars(w):
    w.mark('e1'); w.color(2); w.mark('e1.foot'); w.menu('LINES'); w.go(*MAST[0]); w.mark('e1.up'); w.go(*MAST[1]); w.key('Escape'); w.rest()
    w.mark('e2'); w.key('Return'); w.go(*BOOM[0]); w.mark('e2.down'); w.view('F5'); w.rest(.4); w.go(*BOOM[1]); w.key('Escape'); w.rest(1); w.mark('e2.back'); w.view('F2'); w.rest()
def sails(w):
    w.mark('f1'); w.color(4); w.menu('LINES'); w.go(*MAIN[0]); w.mark('f1.side'); w.view('F4'); w.rest(.4); w.mark('f1.up'); w.go(*MAIN[1]); w.mark('f1.down'); w.go(0,*MAIN[2][1:],enter=False); w.rest(.7)
    w.mark('f2'); w.rest(.3); w.mark('f2.down'); w.view('F5'); w.rest(.3); w.mark('f2.out'); w.go(*MAIN[2],enter=False); w.rest(.3); w.mark('f2.go'); w.enter(); w.rest(.4); w.mark('f2.close'); w.view('F2'); w.go(*MAIN[3]); w.key('Escape'); w.rest()
    w.mark('f3'); w.key('Return'); [w.go(*p) for p in JIB]; w.key('Escape'); w.rest()
def fittings(w):
    w.mark('g1'); w.color(6); w.menu('LINES'); w.go(*SEAT[0]); w.mark('g1.seat'); [w.go(*p) for p in SEAT[1:]]; w.key('Escape'); w.rest(.3); w.mark('g1.rudder'); w.key('Return'); [w.go(*p) for p in RUDDER[:-1]]; w.mark('g1.stick'); w.go(*RUDDER[-1]); w.key('Escape'); w.rest()
def colours(w):
    w.mark('h1'); w.menu('COLORS'); w.keys('Down','Return'); w.rest(.4); w.keys('Down*4','Return'); w.rest(.6); w.mark('h1.right')
    for i in range(5): w.key('Right'); w.rest(.55)
    w.rest(.6); w.mark('h1.red'); w.key('Return'); w.rest(.4); w.keys('Down*13','Return'); w.rest(.4)           # there is an empty row in the list; this is Colors, which leaves for the Colors Menu
def water(w):
    w.mark('h2'); w.key('Return'); w.rest(.4); w.keys('Down*11'); w.rest(.2); w.mark('h2.go'); w.key('Return'); w.rest(1.2); w.keys('Down*5','Return'); w.m=0; w.rest(.5)
def save(w):
    w.mark('i1'); w.menu('SAVE'); w.rest(1.2); w.key('space'); w.rest(.4); w.menu('MAIN'); w.mark('i1.asks'); w.rest(3); w.mark('i1.stay'); w.key('Return'); w.m=0; w.rest(.6)      # the pointer is on Cancel
def looking(w):
    g=lambda n: w.shot and w.shot(n)
    w.mark('j1'); w.menu('VIEW'); w.keys('Down*2'); w.mark('j1.plan'); w.key('Return'); w.rest(5); g('four'); w.mark('j1.off'); w.key('space'); w.rest(.5)
    w.mark('j2'); w.keys('Down','Return'); w.rest(5); g('full'); w.key('space'); w.rest(.5)      # the pointer went back to the top line
    w.mark('j3')
    for n,(a,k) in enumerate(((120,6),(210,9),(300,9),(60,12))):                                               # once round, in the View Menu, where there is no cursor
        w.key('Return'); w.rest(.3); w.keys(f'Right*{k}'); w.rest(.3)
        if n==0: w.mark('j3.back')
        w.key('Return'); w.rest(2.2); g(f'turn{a}')
        if n==0: w.mark('j3.more')
    w.mark('j4'); w.keys('Down','Return'); w.rest(1); w.mark('j4.still'); w.rest(5); g('last')
SCENES=(opening,hull,ribs,spars,sails,fittings,colours,water,save,looking)
