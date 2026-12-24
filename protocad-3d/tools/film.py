# film.py - the film's drawing, made by mouse and keyboard in the real program, one function for each line of the script. go(s,shot,'c1','c2') runs lines; every line prints its seconds
from pc3d import *
NAME='CHESS'
class At:
    """where a place in the drawing is on the screen, in a flat view. x0,y0 is the bottom left corner and k the pixels in a unit"""
    x0,y0,k=0,0,1; px,py=8,460
    def __call__(a,x,y): return a.px+(x-a.x0)*a.k,a.py-(y-a.y0)*a.k
at=At()
FOUND=[]
LOG=[]; LINE=['']      # moments for the film: (name, time). A name is the line and what happens, for example c4.box or c4.box2
def mark(k=''):
    n=LINE[0]+('.'+k if k else ''); c=sum(x[0].rstrip('0123456789')==n for x in LOG) if k else 0; LOG.append((n+(str(c+1) if c else ''),time.time()))
def told(): return grab().crop((384,1,534,15)).tobytes()
def base(): at.x0,at.y0,at.k,at.px,at.py=0,0,1,8,460
def zoom(s,x0,y0,x1,y1,flat=None):
    """Image, Window. By two clicks if we know where things are now, otherwise typed: flat gives the full positions"""
    mark('zoom')
    first=at.k==1 and at.px==8; s.keys('iw')
    if flat:
        for p in flat: s.type(p); time.sleep(.15); s.key('Return'); time.sleep(.3); s.move(s.x+(9 if s.x<300 else -9),s.y); time.sleep(.1)      # a place out of sight stops the keyboard until the mouse moves
    else:
        for x,y in ((x0,y0),(x1,y1)): a,b=at(x,y); s.click(a,b-35); time.sleep(.3)
    s.settle(); at.x0,at.y0,at.k,at.px,at.py=(x0+x1)/2,(y0+y1)/2,min(520/(x1-x0),416/(y1-y0)),*((259.4,247.9) if first else (263.3,251.2))      # measured with snap off. The first zoom after File, New is a little different
def pts(s,*q):
    mark('pts')
    for x,y in q: s.click(*at(x,y)); time.sleep(.12)
def typed(s,*q,wait=.35):
    mark('type')
    for p in q: s.type(p); time.sleep(.2); s.key('Return'); time.sleep(wait)
def box(s,x0,y0,x1,y1):
    """chooses by a window with two clicks, then Escape"""
    mark('box'); time.sleep(.5); mode(s,'window'); time.sleep(.2)
    for x,y in ((x0,y0),(x1,y1)): a,b=at(x,y); s.click(a,b-35); time.sleep(.25)
    s.key('Escape'); time.sleep(.5)
def touch(s,*q):
    mark('pick')
    time.sleep(.5); mode(s,'pick'); time.sleep(.2)
    for x,y in q:
        a,b=at(x,y); s.move(a-24,b-60); w=told(); s.click(a,b-35); t=time.time()
        while told()==w:      # 'Found' comes only when the whole piece has been marked, which takes a second or so for a big one
            if time.time()-t>4: raise Problem(f'nothing found at {x},{y}')
            time.sleep(.1)
        time.sleep(.3); FOUND.append(grab().crop((384,1,534,15)))
    # the sidestep matters: a pointer that is already there sends no movement
    s.key('Escape'); time.sleep(.5)
def field(s,k,v): mark('set'); s.key(k); time.sleep(.25); s.type(f'{v}\n'); time.sleep(.25)
def ok(s): mark('ok'); s.key('o'); time.sleep(.4)
def done(s): s.esc(2)
def clean(s): mark('clean'); s.keys('iu'); s.settle(); s.esc(1)
def layer(s,n,name=None):
    """makes layer n, 1 to 6, the current one by a click on its row"""
    mark('layer'); s.click(24,30); time.sleep(.5); s.key('Prior'); time.sleep(.3); s.click(130,163+14*(n-1)); time.sleep(.4)
    if name: field(s,'n',name)
    ok(s); s.esc(1)
def view(s,k): mark('view'); s.key(k); s.settle(); s.esc(1)
def save(s,again=True):
    mark('save'); s.keys('fs'); time.sleep(.5); field(s,'f',NAME); ok(s); time.sleep(.7)
    if again: s.key('o'); time.sleep(.8)
    s.esc(2)
def finished(limit):
    """waits until the program is done and shows its menu again"""
    t=time.time(); time.sleep(1.5)
    while time.time()-t<limit:
        a=np.asarray(grab().crop((200,29,280,41))).astype(int)
        if ((a[:,:,2]>90)&(a[:,:,0]<40)&(a[:,:,1]<40)).mean()>.5: time.sleep(.3); return      # the Surf menu has come back, with Revolve on blue
        time.sleep(.15)
    raise Problem('it never finished')
def revolve(s,x,y0,y1,choose,wait=4):
    mark('menu'); s.keys('sr'); choose(); time.sleep(.3); field(s,'d',35); ok(s); time.sleep(.3); pts(s,(x,y0),(x,y1)); mark('turn'); s.settle(.6,4) if wait<5 else finished(wait); mark('end'); done(s); wait<5 or time.sleep(4)
ROOK=[(16,0),(16,4),(13,6),(10,12),(8,34),(12,38),(12,47),(8,47),(8,44),(0,44)]
PAWN=[(14,0),(14,4),(11,6),(7,12),(5,28),(9,30),(9,32),(6,32)]
BISH=[(15,0),(15,4),(12,6),(8,13),(5,40),(10,43),(10,45),(6,45),(10,51),(9,57),(6,62),(3,66)]
KING=[(19,0),(19,5),(15,8),(10,16),(7,56),(13,60),(13,62),(9,62),(9,65),(14,80),(12,82),(0,86)]
def profile(s,P,x,z):
    s.keys('do'); typed(s,f'{x+P[0][0]},{P[0][1]},{z}'); pts(s,*[(x+a,b) for a,b in P[1:]]); done(s)
def arc(s,x,y,a,b):
    mark('arc'); s.keys('da'); pts(s,(x,y),(x+a[0],y+a[1])); c=at(x+a[0]+3,y+2); s.move(*c); time.sleep(.2); pts(s,(x+b[0],y+b[1])); time.sleep(.3); done(s)
# ---- the lines
def a3(s): pass
def prep(s):
    """off camera, once, on a clean installation: round things round on this screen, and no other change"""
    s.esc(2); s.keys('fcd'); field(s,'a',1); ok(s); s.esc(2); s.keys('fcs'); time.sleep(.6); s.esc(2)
def b1(s):
    s.keys('fn'); time.sleep(.9); s.key('1'); time.sleep(.5); field(s,'f',1); time.sleep(.6); mark('cancel'); s.key('c'); time.sleep(.6); s.esc(1); mark('config'); s.keys('fcs'); time.sleep(.6); s.esc(2)
def b2(s):
    s.keys('og'); time.sleep(.5); field(s,'i',1); field(s,'j',1); field(s,'k',1); time.sleep(.3); ok(s); s.esc(1); mark('dots'); s.key('F6'); time.sleep(.6); mark('snap'); s.key('F9'); time.sleep(.4)
def b3(s): layer(s,1,'RED'); layer(s,2,'WHITE')
def b4(s): colour(s,255,None,255,(0,255,0)); layer(s,1); colour(s,175,None,None,(255,0,0)); layer(s,2)
def c1(s): base(); zoom(s,45,-3,125,61)
def c2(s): s.keys('do'); typed(s,'91,0,25')
def c3(s): pts(s,*[(75+a,b) for a,b in ROOK[1:]]); done(s)
def c4(s): mark('menu'); s.keys('sr'); box(s,73,-1,94,50); time.sleep(.3); field(s,'d',35); time.sleep(.5)
def c5(s): ok(s); time.sleep(.3); pts(s,(75,0),(75,44)); s.settle(.6,4); done(s)
def d1(s): view(s,'Shift_L+F3'); zoom(s,59,12,91,38,flat=('59,47,12','91,47,38')); s.keys('db'); typed(s,'83,47,22','87,47,28'); done(s)
def d2(s): s.keys('sx'); touch(s,(86.2,22)); field(s,'d',1); field(s,'t',0); ok(s); typed(s,'83,47,22','83,53,22'); s.settle(.5,2); done(s)
def d3(s): s.keys('ea'); touch(s,(86.2,22)); s.key('c'); time.sleep(.2); field(s,'t',5); time.sleep(.4)
def d4(s): ok(s); typed(s,'75,47,25','r0,0,0'); s.settle(.5,3); done(s); clean(s)
def d5(s): view(s,'Shift_L+F4'); s.keys('ia'); s.settle(); s.esc(1); base()      # after Image, All the next zoom sits like the first one
def d6(s): save(s,SAVED)
def e1(s): layer(s,1); view(s,'Shift_L+F1'); zoom(s,90,-3,160,53,flat=('90,-3,25','160,53,25'))
def e2(s): profile(s,PAWN,125,25)
def e3(s): arc(s,125,40,(0,10),(6,-8))
def e4(s): mark('join'); s.keys('soj'); box(s,115,-1,142,51); done(s)
def e5(s): revolve(s,125,0,50,lambda: box(s,115,-1,142,51))
def f1(s): view(s,'Shift_L+F2'); zoom(s,40,-3,137,76,flat=('125,-3,40','125,76,137'))
def f2(s): s.keys('do'); typed(s,'125,0,90'); pts(s,*[(75+a,b) for a,b in BISH[1:]]); done(s); arc(s,75,70,(0,5),(3,-4))
def f3(s): mark('join'); s.keys('soj'); box(s,70,-1,95,76); done(s); revolve(s,75,0,75,lambda: box(s,70,-1,95,76))
def g1(s): view(s,'Shift_L+F3'); zoom(s,-10,-15,160,123,flat=('-10,0,-15','160,0,123')); s.keys('ec'); touch(s,(125,11)); typed(s,'125,0,25','25,0,25'); s.settle(.5,3); done(s)
def g7(s): s.keys('el'); touch(s,(25,11)); mark('row'); s.click(212,105); s.settle(.5,4); done(s); clean(s); layer(s,2,'WHITE')      # the click finishes it, and the program cuts the layer's name to W
def g2(s): view(s,'Shift_L+F1'); zoom(s,-35,-3,95,103,flat=('-35,-3,75','95,103,75')); profile(s,KING,25,75)
def g3(s): save(s)
def g4(s): revolve(s,25,0,86,lambda: box(s,15,-1,46,88),30)
def g5(s): mark('menu'); s.keys('fl'); time.sleep(.5); field(s,'f',NAME); ok(s); s.settle(.6,4); s.esc(2)
def g6(s): revolve(s,25,0,86,lambda: touch(s,(36.3,72)))
def h1(s): zoom(s,5,79,35,103,flat=('5,79,75','35,103,75')); s.keys('do'); typed(s,'24,85,74'); pts(s,*CROSS); done(s)
def h2(s): s.keys('sx'); touch(s,(22,91)); field(s,'d',1); field(s,'t',0); ok(s); typed(s,'24,85,74','24,85,76'); s.settle(.5,2); done(s)
def colour(s,*rgb):
    mark('colour'); s.click(150,30); time.sleep(.5)
    for y,v,o in zip((123,150,178),rgb[:3],rgb[3]):
        if v is None: continue
        mark('drag'); s.drag(128.5+o/1.5955,y,128.5+v/1.5955,y); time.sleep(.2)
    time.sleep(.3); ok(s); s.esc(1)
def i1(s): layer(s,3,'DARK'); colour(s,110,60,30,(0,0,255))
def i2(s): layer(s,4,'LIGHT'); colour(s,225,190,130,(255,255,0))
def i3(s): layer(s,3); view(s,'Shift_L+F3'); zoom(s,-10,-15,160,123,flat=('-10,0,-15','160,0,123')); squares(s,(0,0),(100,0),(50,50))
def down(s,*q): s.keys('sx'); touch(s,*q); field(s,'d',1); field(s,'t',0); ok(s); typed(s,'0,0,0','0,-6,0'); s.settle(.5,2); done(s)
def squares(s,*q):
    s.keys('db')
    for i,(x,y) in enumerate(q):
        if i: time.sleep(.3); s.key('b'); time.sleep(.3)      # one box a time, then the menu comes back
        typed(s,f'{x},0,{y}','r50,0,50')
    done(s)
def i4(s): down(s,(25,0),(125,0),(75,100))
def i5(s): layer(s,4); squares(s,(50,0),(0,50),(100,50)); down(s,(75,0),(25,100),(125,100)); clean(s)
def i6(s):
    view(s,'Shift_L+F1'); zoom(s,40,-3,112,55,flat=('40,-3,25','112,55,25'))
    for x,y in ((59,0),(91,0),(87,47),(87,53)): mark('point'); s.move(*at(x,y)); time.sleep(1.1)
def j1(s): view(s,'Shift_L+F4'); mark('all'); s.keys('ia'); s.settle(); s.esc(1); save(s)
def j2(s): s.persp(); mark('y'); s.cam(Y=25); mark('r'); s.cam(R=20); mark('all'); s.keys('ia'); s.settle(); s.esc(1)
def j3(s): mark('facets'); s.keys('rf'); s.key('b'); time.sleep(.3); s.esc(3); mark('edges'); s.keys('re'); s.key('w'); time.sleep(.3); s.esc(3); mark('shade'); s.render('e',wait=3)
def j4(s): s.key('Return'); time.sleep(.8); s.esc(2); mark('facets'); s.keys('rf'); s.key('u'); time.sleep(.3); s.esc(3); mark('shade'); s.render('a',wait=4)
def j5(s): time.sleep(4)
def a2(s): time.sleep(8); mark('go'); s.key('Return'); time.sleep(1.8); s.esc(2)
CROSS=[(26,85),(26,91),(29,91),(29,94),(26,94),(26,98),(24,98),(24,94),(21,94),(21,91),(24,91),(24,85)]
LINES=[k for k in globals() if len(k)==2 and k[0] in 'abcdefghij' and k[1].isdigit()]
SAVED=False
def go(s,shot,*ids,pic=True):
    global SAVED; T=[]
    for i in ids:
        t=time.time(); LINE[0]=i; mark(); globals()[i](s); s.settle(.3,5); T.append((i,round(time.time()-t,1))); print(i,T[-1][1],flush=True); SAVED=SAVED or i=='d6'
        if pic: shot('f_'+i)
    print(T); print('sum',round(sum(b for _,b in T),1))
