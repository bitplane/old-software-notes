"""rec.py ID... [-t] [-s SPEED] - on the emulator machine: does the lines' steps and records each as rec/ID.mkv (the program's screen, 1280x800, 30 a second) with the times of its marks in rec/ID.json.
Starts from the saved memory of the line before. -t is a trial without recording. The marks CUT and GO enclose what is left out of the film."""
import json,shutil,signal,sys
from film import *
ST=f'{D}/states/Default/Saved State 3.uss'; ORDER=['b1','b2','c1','c2','c3','d1','d2','d3','d4','e1','e2','e3','e4','f1','g1','g2','g3','h1','h2','i1','i2','i3','i4']
class Rec(Film):
    ff=None; marks=[]; t0=0
    def start(s,k):
        out=f'{D}/rec/{k}'; s.marks=[]; s.t0=time.time()
        if TRIAL: return
        log=open(out+'.log','w'); s.ff=subprocess.Popen(['ffmpeg','-y','-hide_banner','-loglevel','info','-thread_queue_size','1024','-f','x11grab','-draw_mouse','0','-framerate','30','-video_size','1280x800','-i',f':361+{W[0]+2*OX},{W[1]+2*OY}','-c:v','libx264rgb','-preset','ultrafast','-crf','0','-g','30',out+'.mkv'],stdout=log,stderr=log,stdin=subprocess.DEVNULL)
        t=time.time()
        while time.time()-t<15 and 'Output #0' not in open(out+'.log').read(): time.sleep(.03)
        s.t0=float(open(out+'.log').read().split('start: ')[1].split(',')[0]); time.sleep(.6)
    def m(s,n): s.marks.append((n,round(time.time()-s.t0,3)))
    def stop(s,k):
        s.m('end'); time.sleep(.7)
        if s.ff: s.ff.send_signal(signal.SIGINT); s.ff.wait(); s.ff=None
        json.dump(s.marks,open(f'{D}/rec/{k}.json','w'))
    def slow(s,x,y,sec):
        """moves the pointer in a straight line in so many seconds"""
        X,Y=s.px(x,y); x0,y0=s.x,s.y; n=max(2,int(sec/.03)); t=time.time()
        for i in range(1,n+1):
            s.step(x0+(X-x0)*i/n,y0+(Y-y0)*i/n); w=t+sec*i/n-time.time()
            if w>0: time.sleep(w)
        s.x,s.y=X,Y
    def fileok(s,name,where='DH1',wait=1.6):
        """the file window. Clearing the old name and most of the typing is left out"""
        time.sleep(.3)
        if where: s.click(430,178); time.sleep(.5)
        s.click(150,167); s.m('CUT')
        for k in 'Delete','BackSpace':
            for _ in range(22): s.send('key '+k); time.sleep(.045)
        time.sleep(.3); s.m('GO'); s.type(name); time.sleep(.3); s.m('ok'); s.click(125,190); time.sleep(wait)
    def file(s,name):
        time.sleep(1.2); path=[t for t,x,y,c in read(None,(0,100,340,175)) if 'DH1' in t or 'IntroCAD:' in t]; s.home2()
        s.fileok(name,None if any('DH1' in t for t in path) else 'DH1')
    def home2(s): s.goto(200,120)
    def a2(s):
        s.goto(320,200); s.m('empty'); time.sleep(.8); X=[s.M[n][0] for n in ('project','part','options','draw','edit','colors','linetype')]; s.goto(X[0],5); time.sleep(.2); s.m('seven'); s.down(3); time.sleep(.55)
        for x in X[1:]: s.move(x,5,1.2,curve=0); time.sleep(.38)
        s.m('mouse'); s.move(560,150); time.sleep(.2); s.up(3); time.sleep(.3); s.goto(320,200); time.sleep(.8)
    def title(s): s.m('title'); time.sleep(3)
    def b1(s):
        s.m('rulers'); s.view(); s.goto(83,372); s.move(200,372,.5); s.move(320,372,.6); time.sleep(.2); s.m('two'); s.move(79,372); time.sleep(.3); s.move(139,372,.5); time.sleep(.6)
        s.m('zoom'); s.menu('options',1); s.click(*s.px(.35,.2)); s.click(*s.px(8.3,5.9)); time.sleep(.9); s.m('mesh')
        for _ in range(3):
            if s.bar().endswith(':0.25'): break
            s.menu('options',8,0); time.sleep(1)
        s.need('0.25'); s.view(); s.m('floor'); s.goto(575,372); time.sleep(.6)
    def b2(s): s.m('snap'); s.menu('options',7,0); s.m('xy'); s.menu('options',9); s.at(2,3,False); time.sleep(.3); s.at(3.5,2,False); time.sleep(.4); s.m('rulers'); s.menu('options',4); time.sleep(.7); s.at(2,2); s.at(1,1.5)
    def c1(s):
        s.m('thick'); s.ltype(7); s.tool('line'); s.m('click'); s.line((2,1),(1.5,1),(1.5,5.5),(2,5.5),(2,5.25),(1.75,5.25),(1.75,1.25),(2,1.25),(2,1)); time.sleep(.3)
        s.m('gaps'); s.at(2,1.12,False); time.sleep(.5); s.slow(3.25,1.12,1.0); time.sleep(.4); s.m('window'); s.at(2,5.37,False); time.sleep(.2); s.slow(3.5,5.37,1.0); time.sleep(.5)
    def c2(s):
        s.m('miss'); s.c(3.25,1); s.c(7.5,1); s.c(7.25,5.5); time.sleep(.3); s.m('drop'); s.click_(3); time.sleep(.5)
        s.m('over'); s.line((3.25,1),(7.5,1),(7.5,5.5),(3.5,5.5),(3.5,5.25),(7.25,5.25),(7.25,1.25),(3.25,1.25),(3.25,1)); s.m('done'); time.sleep(.5)
    def c3(s):
        s.m('window'); s.ltype(7); s.color(12); s.tool('box'); s.two((2,5.25),(3.5,5.5)); s.m('door'); s.color(6); s.tool('line'); s.line((2,1.25),(2,2.5)); s.m('arc'); s.ltype(2); s.tool('arc'); s.m('hinge'); s.c(2,1.25); s.m('latch'); s.c(3.25,1.25); s.m('bring'); s.c(2,2.5); time.sleep(.5)
    def d1(s):
        s.m('bed'); s.ltype(0); s.color(12); s.tool('box'); s.two((5.5,2),(7.25,5.25)); s.m('pillow'); s.two((5.75,4.5),(7,5)); s.tool('line'); s.line((5.5,4.25),(7.25,4.25)); s.m('group'); s.group((5.25,1.75),(7.5,5.5)); s.m('one'); time.sleep(.5)
    def d2(s):
        s.m('desk'); s.color(8); s.tool('box'); s.two((1.75,4.25),(3.75,5.25)); s.m('lamp'); s.tool('circle'); s.two((3.25,4.75),(3.5,4.75)); s.m('chair'); s.tool('box'); s.two((2.25,3.5),(3,4.25)); s.tool('line'); s.line((2.25,3.75),(3,3.75))
        s.m('group'); s.group((2,3.25),(3.25,4.5)); s.m('part'); s.menu('part',2); s.choose(2.25,3.5,C1); s.m('disk'); s.file('CHAIR.prt'); time.sleep(.4)
    def d3(s):
        s.m('wardrobe'); s.color(5); s.tool('box'); s.two((3.25,1.5),(4.25,3.5)); s.m('dashed'); s.ltype(2); s.tool('box'); s.two((4.25,1.5),(5.25,3.5)); s.ltype(0); s.m('group'); s.group((3,1.25),(5.5,3.75)); time.sleep(.4)
    def d4(s):
        s.m('move'); s.edit('move'); s.c(4.25,2.5,1,False); s.m('wall'); time.sleep(.6); s.lit_is((3.25,1,7.5,5.5)); time.sleep(4.2); s.m('no'); s.click_(3); s.m('wardrobe'); time.sleep(.6); s.lit_is(W1); time.sleep(1.6); s.m('yes'); s.click_()
        s.m('put'); s.drop(2.75,3.25); time.sleep(.7); s.m('gaps'); time.sleep(1.2); s.m('redraw'); s.redraw(); time.sleep(.3)
    def e1(s):
        s.m('hits'); s.at(2.75,2.25,False); time.sleep(.5); s.m('chair'); s.at(3,3.6,False); time.sleep(.4)
        s.m('desk'); s.at(1.62,5.25,False); s.m('desk2'); s.slow(1.62,4.25,.8); s.m('four'); s.slow(1.62,2.25,1.1); s.m('door'); s.at(2.12,2.5,False); s.slow(2.12,1.25,.9); s.m('sum'); time.sleep(.6)
    def e2(s): s.m('save'); s.menu('project',3); s.file('TRY.cad'); time.sleep(.3)
    def e3(s): s.m('rotate'); s.edit('rotate',1); s.m('click'); s.choose(2.75,3,W2,hold=.7); s.m('turned'); time.sleep(.8); s.at(2.75,3.75,False); time.sleep(.5)
    def e4(s):
        s.m('move'); s.edit('move'); s.choose(2.75,3.25,W2); s.drop(4.5,2.25); time.sleep(.4); s.redraw(); y=1.4; s.m('add'); s.at(1.75,y,False); time.sleep(.4)
        for n,x in (('six',2),('door',3.25),('more',3.5),('four',5.5),('bed',7.25)): s.m(n); s.slow(x,y,{'six':.35,'door':.8,'more':.35,'four':1.1,'bed':1.0}[n]); time.sleep(.25)
        s.m('eleven'); time.sleep(.5)
    def f1(s):
        s.m('room'); s.at(4.4,4.7,False); time.sleep(.2); s.m('open'); s.menu('part',0); time.sleep(1.2); s.home2(); w=[x[0] for x in read(None,(0,155,340,178))]
        if not any('CHAIR.prt' in x for x in w): raise Problem(f'the name field has {w}')
        time.sleep(.5); s.m('ok'); s.click(125,190); time.sleep(1.6); s.m('hangs'); s.drop(4.75,4.5); time.sleep(.3); s.m('snap'); s.edit('snap',1); s.choose(4.75,4.75,C2); s.m('turn'); s.edit('rotate',1); s.choose(4.75,4.75,C2); s.choose(4.75,4.75,C2); s.redraw(); time.sleep(.3)
    def g1(s): s.m('layers'); s.m('save'); s.menu('project',3); s.file('PLAN.cad'); time.sleep(.3)
    def g2(s): s.m('none'); s.m('line'); s.color(6); s.tool('line'); s.line((1,1.25),(1,5.25)); s.line((.75,1.25),(1.25,1.25)); s.line((.75,5.25),(1.25,5.25)); s.m('group'); s.group((.5,1),(1.5,5.5)); time.sleep(.3)
    def g3(s):
        s.m('clone'); s.tool('clone'); s.choose(1,3.25,(.75,1.25,1.25,5.25)); s.drop(3.75,.25); s.m('turn'); s.edit('rotate',1); s.choose(3.75,.25,(3.5,-1.75,4,2.25)); time.sleep(.3); s.m('size'); s.edit('size',0); s.choose(4.75,.25,(1.75,0,5.75,.5)); s.c(5.75,.5); s.m('pull'); s.drop(7.25,.5); time.sleep(.4); s.m('ticks'); s.redraw(); time.sleep(.3)
    def words(s,x,y,t):
        s.tool('cursor'); s.c(x,y); a,*b=t.split('|'); s.type(a)
        for z in b: s.key('Return'); s.type(z)
    def h1(s):
        s.m('cursor'); s.color(4); s.words(5.75,3.5,'BED'); s.m('return'); s.key('Return'); s.type('3.5 X 6.5'); s.m('back'); s.words(2,4.75,'DESK|4 X 2'); s.words(3.75,1.75,'WARDROBE|4 X 2'); s.words(.25,3.25,'8 FT'); s.words(4.25,.5,'11 FT'); time.sleep(.3)
    def h2(s):
        s.m('CUT'); s.words(4.25,5.75,'1 IN = 2 FT'); s.m('GO'); s.m('size'); s.tool('textsize'); s.two((8,5),(8.25,5.5)); s.m('title'); s.words(1.5,5.75,'BEDROOM'); s.m('off'); s.menu('options',5,0); s.redraw(); time.sleep(.5)
    def i1(s): s.m('save'); s.menu('project',3); s.file('BEDROOM.cad'); time.sleep(.3)
    def i2(s): 
        s.m('arrow'); s.menu('project',4); time.sleep(1.2); s.goto(200,120); s.m('careful'); s.goto(150,185,.6); time.sleep(.3); s.m('offers'); s.slow2(60,185,.8); s.slow2(150,185,.6); s.m('change'); s.fileok('BEDROOM.adraw',None)
    def slow2(s,x,y,sec): s.vx_,s.vy_=s.vx,s.vy; s.vx=s.vy=[1,0]; s.slow(x,y,sec); s.vx,s.vy=s.vx_,s.vy_
    def i3(s):
        s.m('print'); s.menu('project',6,1); time.sleep(1.2); s.click(260,82); s.click(125,190); time.sleep(1.2); s.m('one'); s.click(315,160); s.click(255,105); s.click(415,105); s.m('file'); s.click(415,180); s.m('CUT'); s.field(330,204,'DH1:BEDROOM.pr',20); s.m('GO'); s.type('n'); s.key('Return'); time.sleep(.3); s.m('ok'); s.click(205,225); time.sleep(.6); s.m('CUT')
        f=D+'/work/BEDROOM.prn'; t=time.time()
        while time.time()-t<60 and not (time.time()-t>6 and os.path.exists(f) and os.path.getmtime(f)>t-1 and open(f,'rb').read()[-3:].count(12)): time.sleep(.5)
        time.sleep(1.5); s.m('GO')
    def i4(s): s.goto(639,399); s.m('still'); time.sleep(2.5)
    def lit_is(s,box):
        l=s.lit()
        if not l or max(abs(p-q) for p,q in zip(l,box))>.13: raise Problem(f'lit is {l}, not {box}')
if __name__=='__main__':
    a=sys.argv[1:]; TRIAL='-t' in a; sp=float(a[a.index('-s')+1]) if '-s' in a else 1.5; ids=[x for x in a if x in ORDER+['a2','title']]
    if '..' in a: ids=ORDER[ORDER.index(ids[0]):ORDER.index(ids[1])+1]
    os.makedirs(D+'/rec',exist_ok=True); awake(1); h=Rec(speed=sp); prev=None
    try:
        for k in ids:
            if k=='a2': h.restore(2); h.goto(300,200); h.start(k); h.a2(); h.stop(k); continue
            i=ORDER.index(k)
            if prev!=i-1 or i==0:
                if i==0: h.restore(2)
                else: shutil.copy(f'{D}/states/film-{ORDER[i-1]}.uss',ST); h.restore(3); h.vx,h.vy=json.load(open('view.json'))
                h.goto(300,200); time.sleep(.5)
            h.start(k); getattr(h,k)(); h.stop(k); h.shoot(k); print(k,h.marks[-1][1],flush=True)
            json.dump([list(h.vx),list(h.vy)],open('view.json','w')); h.keep(3); shutil.copy(ST,f'{D}/states/film-{k}.uss'); prev=i
        print('all done')
    except (Problem,AssertionError) as e: print('PROBLEM',k,repr(e)); h.shoot('problem')
    finally:
        if h.ff: h.ff.send_signal(signal.SIGINT); h.ff.wait()
        h.close(); awake(0)
