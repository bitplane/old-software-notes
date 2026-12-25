"""drive.py - the film's work at the program, line by line, with marks for the cut. Used by rec.py on brett. Positions are mm on the A4 sheet at 1:100"""
import time,contextlib
from jwlib import *
LOG=[]; LINE=['']; N=[0]
def mark(n): LOG.append((f'{LINE[0]}.{n}',time.time()))
@contextlib.contextmanager
def off(s):
    """work that is left out of the film"""
    v=s.speed; s.speed=2; mark('cut'); yield
    s.move(*REST[0]) if REST[0] else None
    time.sleep(.35); s.speed=v; N[0]+=1; mark(f'on{N[0]}')
REST=[None]
def keys(s,t,first=1,wait=.42):
    """single keys, each with a mark k1, k2 ..."""
    for i,c in enumerate(t.split()): mark(f'k{first+i}'); s.key('Shift_L+'+c.lower() if len(c)==1 and c.isupper() else c); time.sleep(wait)
def on(s,n,name=None,pen=None):
    s.lay(n)
    if name: s.name(name)
    if pen: s.pen(pen,1)
def number(): return ''.join(w[0] for w in words(None,(0,16,62,32),True)).strip()
def count(s,n):
    """the number of lines in the drawing, as the program shows it"""
    t=number()
    if t!=str(n): raise Problem(f'{t!r} lines, not {n}')
def zoomed(s):
    for i in range(3):
        s.win(70,60,232,200)
        if '1.05' in ' '.join(lines(None,(0,460,640,480))): return
        print('zoom again')
    raise Problem('no zoom')
def hold(t): time.sleep(t)
def need(s,t,limit=60):
    t0=time.time()
    while t not in s.top():
        if time.time()-t0>limit: raise Problem(f'{t} does not come: '+s.top())
        time.sleep(.05)
def settle(s):
    time.sleep(.4); t0=time.time()
    while 'お待ち' in s.top() and time.time()-t0<60: time.sleep(.1)
    time.sleep(.3)
def season(s,want):
    for i in range(4):
        if want in ''.join(w[0] for w in words(None,(124,16,640,48))).replace(' ',''): return
        s.k('4',.5)
    raise Problem('season '+want)
def a3(s): s.move(400,250); hold(3)
def b1(s):
    mark('left'); s.move(30,80); s.move(30,290,.6); mark('right'); s.move(95,80); s.move(95,290,.6); mark('small'); s.move(30,72); hold(.8); mark('big'); s.move(95,72); hold(1)
def b2(s):
    with off(s): s.k('X'); s.move(230,150)
    mark('free'); s.click(253,183); s.click(337,227); hold(.8); mark('snap'); s.click(284,299,3); s.click(376,341,3); hold(1.5)
    with off(s):
        s.fresh(); s.move(300,260); time.sleep(.3); count(s,0)
def b3(s):
    mark('sheet'); s.click(20,328); time.sleep(.3); s.num('4',.8); mark('scale'); s.click(98,328); time.sleep(.4); s.num('100',.8); s.move(300,300); hold(.8)
    with off(s): s.move(60,32); time.sleep(.3); s.click(76,24); time.sleep(.5); s.move(400,300); time.sleep(.3); s.k('X'); zoomed(s); count(s,0)
def b4(s):
    s.move(200,370); mark('draw'); s.click(30,362,3); s.move(70,410); hold(.8); mark('hide'); s.click(44,362); s.move(120,410); hold(1.2)
    with off(s): s.lay(2,1); s.lay(2,1); s.name('Bed'); s.pen(3,1)
def c1(s): keys(s,'B 1'); mark('size'); s.type('6000,2000'); hold(.4); s.key('Return'); time.sleep(.4); s.Rz(150,160); hold(.4)
def row(s,d): s.k('C'); s.Lz(121,152); s.Lz(179,158); s.k('12'); s.num(d)
def c2(s):
    s.k('E1'); s.num('200'); s.Rz(125,155); mark('copy'); keys(s,'C'); s.Lz(122,152); s.Lz(128,158); s.k('12'); s.num('500,0'); mark('three')
    for i in range(9): s.k('3',.4)
    mark('row'); hold(.5)
    with off(s): row(s,'0,500')
def c3(s):
    mark('third'); row(s,'0,1000'); hold(.6); mark('esc'); s.key('Escape'); hold(1.6); mark('again'); row(s,'0,1000'); hold(.3); mark('next'); s.k('X'); hold(.8); count(s,4)
def c4(s):
    with off(s): on(s,0,'Yard',2)
    mark('fence'); s.k('B'); s.Rz(100,65); s.Rz(200,175); mark('line'); s.k('X'); s.Rz(90,70); s.Rz(90,85); hold(.3); keys(s,'s 5 1 4'); mark('click'); s.Lz(90,85); hold(.8)
def d1(s):
    with off(s): s.k('X'); on(s,2,'Shed 1',4)
    mark('box'); s.k('B1'); s.num('3000,1000'); mark('one'); s.Rz(150,125); mark('two'); s.Rz(150,135); hold(.6)
def d2(s):
    with off(s): s.k('X'); s.move(280,270)
    mark('flat'); hold(.8); keys(s,'s 5 1 1'); mark('corner'); s.Lz(135,120); hold(.3); mark('wall'); s.type('2.2'); hold(.3); s.key('Return'); time.sleep(.4); mark('same')
    for x,y in ((165,120),(165,140),(135,140)): s.Lz(x,y); s.rclick(); time.sleep(.2)
    mark('ridge'); s.Lz(135,130); s.num('3'); s.Lz(165,130); s.rclick(); hold(.5)
def d3(s):
    mark('k1'); s.key('BackSpace'); time.sleep(.5); mark('k2'); s.key('5'); time.sleep(1.2)
    for i in range(4): mark(f'turn{i}'); s.key('4'); time.sleep(.6)
    hold(1.2)
    with off(s): s.k('1'); s.k('X'); on(s,3,'Shade 1',5)
def e1(s): mark('still'); hold(1); keys(s,'s 5 2 2'); settle(s); s.move(560,440); hold(2)
def e2(s):
    mark('sun'); hold(1); mark('noon'); s.move(335,95); hold(.6); keys(s,'Q 1'); s.Rz(135,130); s.Rz(135,182); mark('read'); print(s.top()); hold(2)
def e3(s): mark('twelve'); s.move(326,128); hold(2)
def e4(s):
    with off(s): s.k('X'); s.k('s52'); s.move(560,440)
    mark('page'); hold(.6); keys(s,'4 3'); mark('type'); s.type('45'); hold(.5); s.key('Return'); time.sleep(.5); mark('given'); print(s.top()); hold(2.5)
    with off(s): s.k('3'); s.num('36'); print(s.top()); s.k('1'); s.k('X')
def f1(s):
    mark('lines'); hold(1.5)
    with off(s): on(s,4,'Hours 1',1); s.lay(3,1); s.move(560,440)
    keys(s,'s 5 3 2'); mark('day'); need(s,'日影時間指示'); hold(.6)
def f2(s):
    keys(s,'2',1,1.6); keys(s,'4',2,1.6); hold(2)
    with off(s): s.k('81'); s.k('X'); on(s,5,'Shed 2'); s.lay(4,1)
def g1(s):
    mark('still'); hold(1); mark('box'); s.k('C'); s.Rz(130,115); mark('box2'); s.Rz(170,142); hold(.4)
    if 'レイヤ' in ''.join(w[0] for w in words(None,(400,16,640,34))): raise Problem('the copies already go to the current layer')
    keys(s,'7 3 1'); hold(.4); keys(s,'6',4); s.Rz(135,120); s.type('90'); hold(.3); s.key('Return'); time.sleep(.4); mark('place'); s.Rz(160,80); hold(.6)
    with off(s): s.k('X'); s.lay(2,1); on(s,6,'Shade 2',5); s.move(560,440)
def g2(s):
    mark('away'); hold(.8); s.k('s522'); settle(s); mark('touch'); s.move(380,165); hold(2)
    with off(s): s.k('X'); on(s,7,'Hours 2',1); s.lay(6,1); s.move(560,440); s.k('s53')
    mark('calc'); s.k('2'); need(s,'日影時間指示'); mark('two'); s.k('2'); time.sleep(1); hold(1.8)
    with off(s): s.k('81'); s.k('X'); on(s,8,'Spring',5); s.lay(7,1); s.k('s52'); s.move(560,440)
def h1(s):
    mark('worst'); hold(1); mark('page'); s.key('4'); time.sleep(.8); keys(s,'4'); print(s.top()); season(s,'春秋分'); hold(1.5); mark('go'); s.k('1'); s.k('2'); settle(s); mark('spring'); hold(3)
    with off(s): s.k('X'); on(s,9,'Sizes',2); s.lay(8,1); s.lay(7,1); s.move(480,260)
def i1(s):
    keys(s,'S 2'); s.Rz(165,150); s.Rz(170,150); s.Rz(160,110); s.Rz(180,150); s.move(600,300); mark('put'); hold(3)
    with off(s): s.k('X'); on(s,0); s.pen(2,1); s.k('D'); s.Lz(130,65); s.Rz(145,65); s.Rz(155,65); s.k('X'); s.Rz(145,65); s.Rz(145,80); s.Rz(155,65); s.Rz(155,80); s.k('X'); s.lay(9); s.pen(2,1); s.move(480,420)
def i2(s):
    mark('door'); s.k('N'); s.Rz(155,80); s.Rz(145,80); s.Rz(155,70); hold(.6)
    with off(s): s.k('X'); s.k('A1'); s.key('F5'); s.Rz(165,75); s.num('Shed and bed'); s.key('F3'); s.Rz(165,70); s.num('1:100'); s.k('X'); s.move(560,440)
def j1(s):
    keys(s,'q 1 1',1,.6)
    with off(s):
        shot('save1'); s.k('X'); print(s.save('shedplan')); s.k('X'); s.move(560,440)
    keys(s,'q 1 6 1',4,.6)
    with off(s): shot('save2'); s.key('3'); time.sleep(.5); [(s.key('Delete'),time.sleep(.04)) for i in range(9)]; s.type('shedplan')
    s.key('Return'); time.sleep(.6)
    with off(s):
        for i in range(3):
            if any(t in s.top() for t in('上書','実 行')): s.key('1'); time.sleep(.15); break
            time.sleep(.3)
    mark('dxf'); settle(s); hold(.3); mark('after'); hold(.3)
    with off(s): s.k('X'); s.move(60,32); time.sleep(.3); s.click(44,24); s.move(618,440); time.sleep(.5); s.k('X'); grab().save(D+'/shots/final.png'); print(s.save('shedplan')); s.k('X'); print(s.dxf('shedplan')); settle(s); s.k('X'); grab().save(D+'/shots/final2.png')
    mark('still'); hold(1)
TAKES=['a3 b1 b2 b3 b4 c1 c2 c3 c4'.split(),'d1 d2 d3 e1 e2 e3 e4 f1 f2'.split(),'g1 g2 h1 i1 i2 j1'.split()]
def take(s,n):
    for l in TAKES[n]: LINE[0]=l; mark('start'); t=time.time(); globals()[l](s); mark('end'); print(f'= {l} {time.time()-t:.1f}',flush=True); shot(l)
def shot(n): im=grab(); im.save(f'{D}/shots/{n}.png'); print(n,file=open(D+'/shots/new.txt','a'))
