"""film.py [SPEED] [FIRST [LAST]] - does the film's steps in IntroCAD, one function for each line of plan/script.txt, and prints how long each took.
Saved memory 2 is the empty program with its colours set. After each step the memory is kept in slot 3, so FIRST continues from there"""
import sys
from icad import *
W1=(3.25,1.5,5.25,3.5); W2=(1.75,2.25,3.75,4.25); C1=(2.25,3.5,3,4.25); C2=(4,4.5,4.75,5.25)      # where things are: wardrobe, chairs (left, bottom, right, top)
class Film(Icad):
    def b1(s):
        s.menu('options',1); s.view(); s.click(*s.px(.35,.2)); s.click(*s.px(8.3,5.9)); time.sleep(1.2)
        for _ in range(3):
            if s.bar().endswith(':0.25'): break
            s.menu('options',8,0); time.sleep(1.2)
        s.need('0.25')
        s.view()
    def b2(s): s.menu('options',7,0); s.menu('options',9); s.at(1,1,False); time.sleep(.4); s.at(2,3,False); s.menu('options',4); time.sleep(.8); s.at(2,2); s.at(1,1)
    def c1(s): s.ltype(7); s.tool('line'); s.line((2,1),(1.5,1),(1.5,5.5),(2,5.5),(2,5.25),(1.75,5.25),(1.75,1.25),(2,1.25),(2,1))
    def c2(s):
        s.c(3.25,1); s.c(7.5,1); s.c(7.25,5.5); time.sleep(.5); s.click_(3); time.sleep(.6)
        s.line((3.25,1),(7.5,1),(7.5,5.5),(3.5,5.5),(3.5,5.25),(7.25,5.25),(7.25,1.25),(3.25,1.25),(3.25,1))
    def c3(s):
        s.ltype(7); s.color(12); s.tool('box'); s.two((2,5.25),(3.5,5.5)); s.color(6); s.tool('line'); s.line((2,1.25),(2,2.5)); s.ltype(2); s.tool('arc'); s.c(2,1.25); s.c(3.25,1.25); s.c(2,2.5)
    def d1(s):
        s.ltype(0); s.color(12); s.tool('box'); s.two((5.5,2),(7.25,5.25)); s.two((5.75,4.5),(7,5)); s.tool('line'); s.line((5.5,4.25),(7.25,4.25)); s.group((5.25,1.75),(7.5,5.5))
    def d2(s):
        s.color(8); s.tool('box'); s.two((1.75,4.25),(3.75,5.25)); s.two((2.25,3.5),(3,4.25)); s.tool('line'); s.line((2.25,3.75),(3,3.75)); s.tool('circle'); s.two((3.25,4.75),(3.5,4.75))
        s.group((2,3.25),(3.25,4.5)); s.menu('part',2); s.choose(2.25,3.5,C1); s.file('CHAIR.prt')
    def d3(s): s.color(5); s.tool('box'); s.two((3.25,1.5),(4.25,3.5)); s.ltype(2); s.tool('box'); s.two((4.25,1.5),(5.25,3.5)); s.ltype(0); s.group((3,1.25),(5.5,3.75))
    def d4(s): s.edit('move'); s.choose(4.25,2.5,W1,hold=1.2); s.drop(2.75,3.25); time.sleep(.6); s.redraw()
    def e1(s): s.at(2.25,2.5,False); time.sleep(1); s.at(1.75,4.75,False); s.at(1.75,3.25,False); s.at(1.75,1.75,False)
    def e2(s): s.saveas2('TRY.cad')
    def e3(s): s.edit('rotate',1); s.choose(2.75,3,W2); time.sleep(.6)
    def e4(s): s.edit('move'); s.choose(2.75,3.25,W2); s.drop(4.5,2.25); time.sleep(.5); s.redraw(); [s.at(x,1.5,False) for x in (1.75,2,3.25,3.5,5.5,7.25)]
    def f1(s):
        s.menu('part',0); s.file('CHAIR.prt'); s.drop(4.75,4.5); time.sleep(.5); s.edit('snap',1); s.choose(4.75,4.75,C2); s.edit('rotate',1); s.choose(4.75,4.75,C2); s.choose(4.75,4.75,C2); s.redraw()
    def g1(s): s.saveas2('PLAN.cad')
    def g2(s): s.color(6); s.tool('line'); s.line((1,1.25),(1,5.25)); s.line((.75,1.25),(1.25,1.25)); s.line((.75,5.25),(1.25,5.25)); s.group((.5,1),(1.5,5.5))
    def g3(s):
        s.tool('clone'); s.choose(1,3.25,(.75,1.25,1.25,5.25)); s.drop(3.75,.25); s.edit('rotate',1); s.choose(3.75,.25,(3.5,-1.75,4,2.25))
        time.sleep(.5); s.edit('size',0); s.choose(4.75,.25,(1.75,0,5.75,.5)); time.sleep(.3); s.shoot('g3b'); s.c(5.75,.5); s.drop(7.25,.5); time.sleep(.4); s.redraw()
    def h1(s):
        s.color(4)
        for x,y,t in ((5.75,3.5,'BED|3.5 X 6.5'),(2,4.75,'DESK|4 X 2'),(3.75,1.75,'WARDROBE|4 X 2'),(.25,3.25,'8 FT'),(4.25,.5,'11 FT')):
            s.tool('cursor'); s.c(x,y); a,*b=t.split('|'); s.type(a)
            for z in b: s.key('Return'); s.type(z)
        time.sleep(.3)
    def h2(s):
        s.tool('cursor'); s.c(4.25,5.75); s.type('1 IN = 2 FT'); s.tool('textsize'); s.two((8,5),(8.25,5.5)); s.tool('cursor'); s.c(1.5,5.75); s.type('BEDROOM'); s.menu('options',5,0); time.sleep(.5); s.menu('options',0,0); time.sleep(.5)
    def i1(s): s.saveas2('BEDROOM.cad')
    def i2(s): s.menu('project',4); time.sleep(1.5); s.shoot('i2a'); s.file('BEDROOM.adraw')
    def i3(s): s.last=s.prnt('BEDROOM.prn'); s.last.save(D+'/shots/i3a.png')
    def i4(s): s.at(8.5,3,False); time.sleep(1)
    def redraw(s): s.menu('options',0,0); time.sleep(.6)
    def drop(s,x,y):
        """carries what hangs on the pointer to a place and clicks. It goes by the position display, because the red outline looks like the pointer"""
        s.move(*s.px(x,y)); g=None
        for _ in range(4):
            time.sleep(.35); g=s.xy()
            if g and abs(g[0]-x)<.01 and abs(g[1]-y)<.01: s.click_(); return
            if g: s.move(s.x+(x-g[0])*s.vx[0],s.y+(y-g[1])*s.vy[0])
        raise Problem(f'cannot drop at {x},{y}: {g}')
    def lit(s):
        """the box, in inches, round the object that's lit up in white"""
        lo=[1e9,1e9]; hi=[-1e9,-1e9]
        t=time.time(); n=0
        while n<4 and time.time()-t<1.6:
            a=np.asarray(grab().crop((OX,OY+12,OX+640,OY+388)).convert('RGB')).astype(int); m=(a.min(2)>250); h=np.argwhere(m)
            n+=len(h)>0
            if len(h): lo=[min(lo[0],h[:,1].min()),min(lo[1],h[:,0].min())]; hi=[max(hi[0],h[:,1].max()),max(hi[1],h[:,0].max())]
            time.sleep(.05)
        if hi[0]<0: return None
        f=lambda x,y: ((x-s.vx[1])/s.vx[0],(y+12-s.vy[1])/s.vy[0]); a=f(lo[0],hi[1]); b=f(hi[0],lo[1]); return tuple(round(float(v),2) for v in a+b)
    def choose(s,x,y,box,hold=.25):
        """points at an object, and answers no until the wanted one is lit"""
        s.c(x,y,1,False); seen=[]
        for _ in range(8):
            time.sleep(hold); l=s.lit(); seen.append(l)
            if l and all(abs(max(min(p,8.9 if i%2==0 else 6),-.07 if i%2 else -.1)-max(q,-.07 if i%2 else -.1))<.13 for i,(p,q) in enumerate(zip(box,l))): s.click_(); time.sleep(.25); print('  picked after',seen,flush=True); return
            if l is None: break
            s.click_(3)
        raise Problem(f'not found: {box} in {seen}')
    def need(s,t):
        if not s.bar().endswith(':'+t): raise Problem(f'the bar should say {t}: {s.bar()}')
    def file(s,name):
        """the file window: our own disk, if it isn't there already, then the name"""
        time.sleep(1.2); path=[t for t,x,y,c in read(None,(0,100,340,175)) if 'DH1' in t or 'IntroCAD:' in t]
        s.fileok(name,None if any('DH1' in t for t in path) else 'DH1')
    def saveas2(s,name): s.menu('project',3); s.file(name)
    def shoot(s,n): grab().crop((OX,OY,OX+640,OY+400)).save(f'{D}/shots/film-{n}.png')
if __name__=='__main__':
    ids=[k for k in Film.__dict__ if len(k)==2 and k[1].isdigit()]; a=sys.argv[1:]; sp=float(a[0]) if a else 1.2; first=a[1] if len(a)>1 else 'b1'; last=a[2] if len(a)>2 else 'i4'; ids=ids[ids.index(first):ids.index(last)+1]
    awake(1); h=Film(speed=sp); tot=0
    import json,shutil; ST=f'{D}/states/Default/Saved State 3.uss'
    try:
        if first=='b1': h.restore(2)
        else:
            allids=[k for k in Film.__dict__ if len(k)==2 and k[1].isdigit()]; shutil.copy(f'{D}/states/after-{allids[allids.index(first)-1]}.uss',ST); h.restore(3); h.vx,h.vy=json.load(open('view.json'))
        for k in ids:
            t=time.time(); getattr(h,k)(); d=time.time()-t; tot+=d; time.sleep(.3); h.shoot(k); print(f'{k} {d:5.1f}',flush=True)
            json.dump([list(h.vx),list(h.vy)],open('view.json','w')); h.keep(3); shutil.copy(ST,f'{D}/states/after-{k}.uss')
    except (Problem,AssertionError) as e: print('PROBLEM',k,repr(e)); h.shoot('problem')
    finally: print('total',round(tot)); h.close(); awake(0)
