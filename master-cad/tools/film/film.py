"""The bandstand, scene by scene.  film.py [-r] SCENE...   -r records an AVI in the Atari's own time and a JSON with the marks."""
import sys,wave
sys.path.insert(0,str(__import__('pathlib').Path(__file__).parent))
import m
from m import *
REC='-r' in sys.argv; LEN={}
for f in (W/'v2').glob('*.wav'):
    w=wave.open(str(f)); LEN[f.stem]=w.getnframes()/w.getframerate()
v0=0; log=[]; lost=0.; free=0.          # log: [vbl, kind, ...]
def fc(): return (vbl()-v0)/HZ-lost
def cam(x=320,y=180,w=640,t=.8): log.append([vbl(),'cam',x,y,w,t])
def top(t=.8): cam(320,180,640,t)
def bottom(t=.8): cam(320,220,640,t)
def say(c,gap=.35):
    """wait until the last line has been said, then start this one"""
    global free
    if REC:
        d=free+gap-fc()
        if d>0: wait(d)
    log.append([vbl(),'say',c]); free=fc()+LEN.get(c,3)
    print(c,round(fc(),1),flush=True)
def at(s,c=None):
    """wait until s seconds into the current line"""
    if REC:
        l=[e for e in log if e[1]=='say'][-1]; d=l[0]/HZ+s-vbl()/HZ
        if d>0: wait(d)
def drop(a,b,out=0.):
    """the stretch from vbl a to vbl b lasts only `out` seconds in the film"""
    global lost
    if b-a>.3*HZ: log.append([a,'skip',b,out]); lost+=(b-a)/HZ-out
_ready=m.ready
def ready(s=240,title=0,keep=.45):
    a=vbl(); _ready(s,title); b=vbl()
    if (b-a)/HZ>keep+.5: drop(a+int(keep*HZ),b-int(.2*HZ))
m.ready=ready
def begin():
    global v0
    ctl('hatari-shortcut recanim'); v0=vbl(); log.append([v0,'start'])
def end(name):
    if REC:
        d=free+.3-fc()
        if d>0: wait(d)
        log.append([vbl(),'end']); ctl('hatari-shortcut recanim'); time.sleep(1.5)
        (W/'takes').mkdir(exist_ok=True); os.replace(W/'take.avi',W/f'takes/{name}.avi')
        json.dump(log,open(W/f'takes/{name}.json','w'))
    shot('end_'+name)
def mode(cut,hi,low):
    """Planes Mode Selection: press only what has to change, then OK"""
    wait(.7)
    for want,y in ((cut,163),(hi,210),(low,257)):
        lit=black((320,y-5,411,y+5))>.5; print("lit",y,lit)
        if lit!=bool(want): click(362,y); wait(.25)
def ok(): click(275,311); wait(.6); ready()
def heights(z1,z2,pre=.35):
    ready(title=1); bottom(); click(320,340-round(40*z1)); wait(pre); click(320,340-round(40*z2)); wait(.8)
def press(b,x,y): click(x,y); wait(.25)

def A():
    say('a3'); bottom(.1); move(430,230,1.6); wait(1); move(250,170,1.6); at(LEN.get('a3',5)-.6); top()
    say('b1'); menu('Control',31); wait(.4); cam(320,190,480); at(3.2); click(362,146); wait(.3); click(276,305); wait(.7); ready(title=1); top()
    click(320,200); wait(.5); ready()
    say('b2'); menu('Control',47); wait(.5); cam(322,210,384); key('Escape'); typ('0.1'); key('Tab'); key('Escape'); typ('0.1'); wait(.2)
    click(375,176); wait(.3); click(280,176); wait(.4); click(256,272); wait(.4); top(); ready()
    say('b3'); menu('Control',127); wait(.6); cam(320,200,480); at(4.2); click(378,301); wait(.5); click(360,129); wait(.3); key('Escape'); typ('8'); wait(.6); click(250,333); wait(.4); top(); ready()
def C():
    say('c1'); bottom(); move(200,240,1.2); wait(.4); cam(400,310,320); at(5.5); top(); at(6.2); menu('Planes',31); wait(.6)
    say('c2'); ready(title=1); bottom(); click(320,340,1.2); at(5); click(320,304); wait(1)
    say('c3'); cam(320,200,480); mode(1,1,0); at(LEN.get('c3',5)-.5); ok(); top()
    say('c4'); menu('Tools',63); bottom(); click(*P(0,0)); at(3.4); move(*P(4,4),1.8); at(LEN.get('c4',7)-1.7); btn(); wait(.8); ready()
def Dd():
    say('d1'); menu('Planes',31); wait(.6); heights(.9,3.5); mode(1,0,0); ok()
    say('d2'); menu('Tools',47); cam(420,220,320); click(*P(3.4,.1)); wait(.7); click(*P(3.6,-.1)); wait(.5); ready(); wait(.5); top()
    say('d3'); menu('Select',63); until(msg,20); wait(.3); cam(420,190,320); click(*P(3.5,.1)); wait(.9); done(); top()
    say('d4'); turn(45,7); say('d5',.1); move(430,280,1.2); wait(.8)
def turn(deg,n):
    menu('Process',191); until(msg); click(*P(0,0)); wait(1); until(lambda: black((228,120,232,360))>.05,20); cam(324,200,480)
    click(300,209); wait(.2); number(deg); click(255,289); wait(1.3); number(n); wait(.3); click(261,265); wait(.6); top(); ready()
def E():
    say('e1'); menu('Planes',31); wait(.6); heights(1.1,1.8); mode(1,0,0); ok()
    say('e2'); menu('Tools',31); click(*P(2.5,-2.5)); wait(.4); click(*P(3.5,0)); wait(.7); ready(); btn(3,.5); wait(.3); ready()
    menu('Select',159); wait(.4); ready()
    menu('Select',63); until(msg,20); wait(.3); click(*P(3,-1.2)); wait(.8); done()
    say('e3'); turn(45,6); move(400,340,1); wait(.5)
def F():
    say('f1'); menu('Mode',47); wait(.7); cam(320,200,480); mclick360(); wait(.6); top(); until(msg,20); click(*P(0,0)); wait(1.2); ready(title=1)
    say('f2'); menu('Tools',95); bottom()
    for a,b in ((4.4,3.4),(4.4,3.6),(.6,5.2),(.6,5.8),(0,6.5)): click(*Fr(a,b),.7); wait(.35); ready(title=1)
    say('f3'); btn(3,.6); wait(1.2); ready(); wait(1)
def mclick360(): click(320,163); wait(.6); click(263,297)
def G():
    say('g1'); menu('View',31); wait(.6); ready(); at(3); move(*P(2,-4),1.2)
    menu('Mode',31); mode(1,1,0); ok()
    say('g2'); menu('Select',79); wait(.6); ready(); menu('Process',111); until(msg); click(*P(0,0)); wait(1.2); cam(324,200,480); click(324,257); wait(.8); bottom()
    click(*P(4.1,1.7)); wait(.8); shot('g'); click(*P(4.1,0)); wait(1); ready()
def H():
    say('h1'); menu('Select',159); wait(.4); ready()
    menu('Planes',31); wait(.6); heights(0,.3); mode(1,1,0); ok(); menu('Tools',47); bottom(); click(*P(-1,-3.7)); wait(.4); click(*P(1,-4.2)); wait(.7); ready()
    menu('Planes',31); wait(.6); heights(0,.6); mode(1,1,0); ok(); bottom(); click(*P(-1,-3.7)); wait(.4); click(*P(1,-4)); wait(.7); ready()
    say('h2'); menu('Planes',31); wait(.6); heights(0,.7); mode(1,1,0); ok(); menu('Tools',47); cam(170,300,320); click(*P(-4.8,-3)); wait(.4); click(*P(-4.6,-3.2)); wait(.7); ready(); top()
    menu('View',47); wait(.6); ready()
    say('h3'); cam(220,318,256); move(150,320,1.2); wait(1.4); move(150,292,.8)
MAN=[(0,.7),(.1,0),(.3,0),(.2,.8),(.3,.9),(.3,1.3),(.1,1.4),(.2,1.5),(.2,1.6),(.3,1.6),(.3,1.7),(.2,1.7),(.2,1.8)]
MAN=MAN+[(-x,z) for x,z in MAN[:0:-1]]
def S(x,z): return round(320+20*x),round(340-20*z)      # 1:100, front (x) or right (y)
def I():
    say('i1'); menu('Control',31); wait(.5); click(362,178); click(276,305); wait(.7); ready(title=1)
    if msg(): click(320,200); wait(.5); ready()
    menu('Planes',31); wait(.6); ready(title=1); click(320,340); wait(.4); click(320,338); wait(.8)
    mode(0,0,1); ok(); menu('Tools',111); cam(320,310,192)
    for x,z in MAN+MAN[:1]: click(*S(x,z),.25)
    wait(.3); btn(3,.6); wait(1); ready(); top(); shot('i1')
def I2():
    say('i2'); menu('View',95); ready(); menu('Select',159); wait(.3); ready(); cam(240,290,320); select(*S(-7,1))
    menu('Process',95); until(msg); click(*S(-7,0)); wait(.4); click(*S(-1,.9)); wait(1.2); ready(); wait(.6); top(); shot('i2')
def I3():
    say('i3'); menu('View',47); wait(.4); ready(); menu('Select',159); wait(.3); ready(); select(*S(.25,.4)); shot('i3a'); copyn()
def copyn():
    menu("Process",175); until(msg); click(*S(0,0)); wait(.8); click(*S(1.7,0)); wait(1.5); number(2); click(262,265); wait(1.2); ready(); wait(.6); shot("cn")
def J():
    say('j1'); menu('File',111); wait(1.5); cam(322,200,384); key('Escape'); typ('C:\\FERRY.OBJ'); wait(.8); click(263,241); wait(1); top(); ready()
def K():
    say('k1'); cam(320,200,712); menu('3-D',46); wait(2); still(3); shot('k1')
    say('k2'); menu3(147,63,160); wait(1.5); shot('k2a'); click(330,330); wait(.5); click(320,200); wait(2); still(1.5); shot('k2b')
    click(100,324); wait(.6); click(240,324); wait(2); still(3); shot('k2c')
    say('k3'); at(1.5); fill(9.)
    say('k4'); move(520,120,1.5); shot('k3')
def fill(out):
    menu3(250,31); a=vbl(); wait(4); still(25,900); b=vbl(); drop(a+int(5*HZ),b-int(26.5*HZ),out); drop(b-int(23*HZ),b-int(.2*HZ))
def L():
    say('l1'); cam(320,200,712); menu3(147,63,160); wait(1.5); click(440,340); wait(.5); click(320,200); wait(2); still(1.5); shot('l0')
    click(100,290); wait(.6); click(240,328); wait(2); still(3); shot('l1')
    fill(6.); say('l2'); move(560,100,1.5); wait(1); shot('l2')
if __name__=='__main__':
    names=[a for a in sys.argv[1:] if a!='-r']
    for n in names:
        log=[]; lost=free=0.
        if REC: begin()
        else: v0=vbl()
        globals()[n](); end(n)
