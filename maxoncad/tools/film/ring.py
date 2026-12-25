"""ring.py - the film's drawing, one function for each line of the script. Used through ./p with: from ring import *; setup(h)"""
import time,math
from amiga import *
from icad import *
h=None; C=(100,-100); G=225; LOG=[]
def setup(H):
    global h; h=H
def polar(r,a): return (100+r*math.cos(math.radians(a)),-100+r*math.sin(math.radians(a)))
PROMPT={'k1':'Kreis: M','l1':'Linie: An','bv':'V/H-Bem','bw':'Winkelbem','bp':'Parallel-B','b3':'Kreisbogen d','md':'drehen + m'}; LOOSE=False
def cmd(k):
    "types a command, and looks if the program asks for the right thing"
    for _ in range(3):
        h.type(k)
        for _ in range(8 if k in PROMPT else 1):
            time.sleep(.15)
            if k not in PROMPT or PROMPT[k] in h.say(): return
        print('command',k,'but the program says',h.say(),'- again',flush=True); time.sleep(1.5)
    raise Problem(f'command {k}')
def d(k,*c):
    """a command, then: (x,y) a click on the grid; ('t',x,y) a typed point; a word to type; <Key>"""
    if not(25<(h.x or 0)<520 and 95<(h.y or 0)<480): h.goto(470,440)
    if k: cmd(k)
    time.sleep(.1)
    for p in c:
        if isinstance(p,str): h.key(p[1:-1]) if p[0]=='<' else h.type(p)
        elif p[0]=='t': h.pt(*p[1:])
        else: place(*p); h.click(h.x,h.y)
        time.sleep(.2)
GRID=True; TRACE=0
def place(x,y):
    "the pointer to a grid point: goes by what the position display says, and moves on until it's right"
    X,Y=h.at(x,y); h.goto(X,Y); time.sleep(.22)
    if not GRID: return
    best=(9,X,Y); coarse=2*abs(h.m[3])>.45
    for _ in range(6):
        g=h.xy()
        if len(g)>1: best=min(best,(max(abs(g[0]-x),abs(g[1]-y)),X,Y))
        if len(g)<2 or max(abs(g[0]-x),abs(g[1]-y))<.01: return
        if any(abs(v*2-round(v*2))>.015 for v in g) and max(abs(g[0]-x),abs(g[1]-y))<max(.45,1.6*abs(h.m[1])): return      # this command doesn't snap
        if TRACE: print("  at",g,"wanted",x,y,"pointer",round(X),round(Y),"real",pointer(),"scale",round(h.m[1],3),round(h.m[3],3))
        kx,ky=h.m[1],h.m[3]; mv=lambda e,k: 0 if abs(e)<.01 else max(1,min(4,abs(e/k)*.6))*(1 if e/k>0 else -1)
        X+=mv(x-g[0],kx); e=(y-g[1])/ky; Y+=0 if abs(y-g[1])<.01 else math.copysign(max(2,min(8,abs(e)*.7)),e); h.move(X,Y); time.sleep(.2)
    if LOOSE and coarse and best[0]<1.3: h.move(*best[1:]); time.sleep(.2); print('nearest to',x,y,'is off by',round(best[0],2)); return
    raise Problem(f'cannot reach {x},{y}: {g}')
def alt(k): h.send('keydown F9'); time.sleep(.06); h.send(f'key {k}'); time.sleep(.06); h.send('keyup F9'); time.sleep(.08)
def field(t,i=0):
    h.click(330+115*i,51); t=str(t)
    if '#' not in t: h.typed(t,(266+115*i if i else 262,40,532 if i else 420,60))
    else:
        for _ in range(4):
            h.key('Super_R+x')
            for c in t: alt('o') if c=='ø' else h.type(c)
            time.sleep(.2); w=''.join(p[0] for p in read(None,(262,40,532,60))).replace(' ','')
            if w=='T:'+t.replace(' ',''): break
            print('typed',t,'but the field says',w,'- again',flush=True)
        else: raise Problem(f'cannot type {t}')
    h.key('Return'); time.sleep(.3)
def clear(): h.menu('Bearbeiten','Selektion','Selektion löschen'); time.sleep(.2)
def zoom(x,y,x2,y2):
    h.look(); a,b=h.at(x,y),h.at(x2,y2); h.zoom(*a,*b); h.look()
def full(): h.type('v'); time.sleep(.8); h.look()
def grid(on):
    """switches the grid if it isn't as wanted: its tool is blue when it's on"""
    import numpy as np
    a=np.asarray(grab().crop((OX,OY,OX+640,OY+512)))[137:157,586:609].reshape(-1,3).astype(int); blue=((abs(a-[0x66,0x77,0x99])).sum(1)<60).mean()>.4
    global GRID; GRID=on
    if blue!=on:
        if not(25<(h.x or 0)<520 and 95<(h.y or 0)<480): h.goto(470,440)
        h.type('ra'); time.sleep(.3)
def circle(p,r): d('k1',('t',*p) if p==C else p); field(r)
def pen(c=None,w=None,m=None):
    for k in (f'c{c}' if c is not None else '',f'd{w}' if w else '',f'm{m}' if m else ''):
        if k: h.type(k); time.sleep(.2)
# ---- the settings, before the film
def ready():
    h.new('Ring'); h.goto(470,440); h.type('rg'); time.sleep(.6); h.click(240,170)
    for y in (170,198): h.click(395,y); h.key('Super_R+x'); h.type('0.5'); h.key('Return')
    h.click(*h.find('OK',exact=True)); time.sleep(.4); grid(True)
    h.menu('Bemaßung','Format der Maßzahl'); time.sleep(.8); h.click(*h.find('.1',exact=True)); q=h.find('keine 0en')
    import numpy as np
    if not (abs(np.asarray(grab().crop((OX,OY,OX+640,OY+512)))[int(q[1])-9:int(q[1])+9,218:420].reshape(-1,3).astype(int)-[0x66,0x77,0x99]).sum(1)<60).mean()>.4: h.click(*q)
    h.click(*h.find('OK',exact=True)); time.sleep(.5)
T0=time.time()
def b1():
    "outside, bore, rim, the two bolt circles, two center lines"
    h.type('-'); time.sleep(.6); h.look(); pen(1,2,1)
    for r in (82.5,40,47.5): circle(C,r)
    pen(1,1,5)
    for r in (57.5,65): circle(C,r)
    d('l1',(100,-12),(100,-188)); d('',(12,-100),(188,-100))
def b2():
    "zoom to the top. One gearbox hole, green, and one motor hole, yellow, both on the center line"
    zoom(76,-14,136,-62)
    pen(2,2,1); d('k1',(100,-42.5)); field(3.4); pen(None,1); d('b3',(100,-46.5)); d('',(96,-42.5),('t',102.83,-39.67))
    d('sm',(95,-37),(105,-48)); h.menu('Bearbeiten','Gruppe','Gruppieren'); time.sleep(.4); clear()
    pen(4,2); d('k1',(100,-35)); field(4.5); d('k1',(100,-35)); field(7.5)
    pen(1,1,5); d('l1',(100,-26),(100,-44)); d('sm',(90,-25),(110,-45)); h.menu('Bearbeiten','Gruppe','Gruppieren'); time.sleep(.4); clear()
def measure():
    "from the center of the gearbox hole to the center of the motor hole, both picked on their circles"
    a=MH
    d('ms'); d('pz'); h.click(*h.at(100-3.4,-42.5)); time.sleep(.3)
    d('pz'); u=polar(65,a); h.click(*h.at(u[0]+7.5*math.cos(math.radians(20)),u[1]+7.5*math.sin(math.radians(20)))); time.sleep(.5); print('measured',h.status())
MH=90
def turn(a):
    "turns the motor hole, a group, by a degrees clockwise about the middle of the ring"
    global MH
    h.menu('Bearbeiten','Element ändern','Drehen'); time.sleep(.3); u=polar(65,MH); w=math.radians(MH+45)
    grid(False); h.click(*h.at(u[0]+7.5*math.cos(w),u[1]+7.5*math.sin(w))); time.sleep(.4); print(h.say()); grid(True)
    h.pt(*C); field(0); field(-a); MH-=a; time.sleep(.4); print(h.say())
def wide(): full(); h.type('-'); time.sleep(.8); h.look()
def c4():
    "both holes three more times round the middle"
    wide(); d('sm',(94,-24),(133,-49)); d('md',('t',*C)); time.sleep(.3)
    for n in (0,90,3): field(n); time.sleep(.5)
    time.sleep(.6); clear()
def poly(P):
    "a closed line through points, all on the grid"
    d('py',*P,P[0])
A=[(222,-60),(222,-52.5),(225,-52.5),(225,-46),(238,-46),(240,-42.5),(238,-39),(225,-39),(225,-17.5),(245,-17.5),(245,-45),(241,-45),(241,-60)]
B1=[(222,-140),(222,-147.5),(225,-147.5),(225,-157.5),(234,-157.5),(234,-160.5),(245,-160.5),(245,-155),(241,-155),(241,-140)]
B2=[(225,-172.5),(234,-172.5),(234,-169.5),(245,-169.5),(245,-182.5),(225,-182.5)]
def lines(L): 
    h.goto(470,440); h.type('l1'); time.sleep(.25)
    for a,b in L: d('',a,b)
def d1():
    "where the cut goes: marks A at the top and the lower left. Centre line of the section"
    pen(1,3,1); u,v=polar(84,250),polar(91,250); lines([((100,-5),(100,-14))]); d('',('t',round(u[0],1),round(u[1],1)),('t',round(v[0],1),round(v[1],1)))
def d2():
    "upper half: zoom, one closed line, then the thread and what shows behind"
    wide(); zoom(196,-12,270,-66); pen(1,2,1); poly(A); 
    lines([((225,-39),(225,-46)),((236,-38.5),(236,-46.5))]); pen(2,1); d('',(225,-38.5),(236,-38.5)); d('',(225,-46.5),(236,-46.5)); pen(1,1,5); d('',(218,-42.5),(249,-42.5))
def d3():
    "lower half"
    wide(); zoom(196,-134,270,-188); pen(1,2,1); poly(B1); poly(B2)
    lines([((225,-157.5),(225,-172.5)),((234,-160.5),(234,-169.5)),((245,-160.5),(245,-169.5))]); pen(1,1,5); d('',(218,-165),(249,-165))
def d3b():
    "the edges behind the cut, and the center line"
    wide(); pen(1,2,1); lines([(('t',222,-60),('t',222,-140)),(('t',241,-60),('t',241,-140)),(('t',245,-45),('t',245,-155))]); pen(1,1,5); d('',('t',218,-100),('t',250,-100))
def d4():
    "hatching: three closed lines, one after the other"
    pen(1,1,1); grid(False)
    for e,q in (((235,-17.5),(235,-28)),((235,-182.5),(235,-178)),((230,-140),(238,-150))):
        d('sb',e); d('ss',q); time.sleep(.5); clear()
    grid(True); h.type('x'); time.sleep(.8)
def dim(k,t,a,b,at):
    "a dimension: both ends, then the text field, where # is the measured number, then the place"
    h.goto(470,440) if (h.y or 0)<95 or (h.x or 0)>520 else None
    h.type(k); time.sleep(.7)
    for p in (a,b):
        d('',p)
    if t!=dim.t: field(t); dim.t=t
    d('',at); print(t,h.say())
dim.t=None
def e1():
    "widths over the section, the recess in the bore"
    zoom(205,-1,265,-80); pen(1,1,1); T=lambda x,y:('t',x,y)
    dim('bv','#',T(222,-52.5),T(225,-17.5),(223.5,-10)); dim('bv','#',T(225,-17.5),T(245,-17.5),(235,-10)); dim('bv','#',T(245,-72),T(241,-72),(243,-80))
def e2():
    "the diameters: both ends typed"
    wide(); T=lambda x,y:('t',x,y)
    dim('bv','ø#',T(222,-60),T(222,-140),(216,-90)); dim('bv','ø# j6',T(222,-52.5),T(222,-147.5),(206,-90))
    dim('bv','ø# H7',T(245,-45),T(245,-155),(258,-90)); dim('bv','ø#',T(245,-17.5),T(245,-182.5),(268,-90))
def on(p,r,a): return (p[0]+r*math.cos(math.radians(a)),p[1]+r*math.sin(math.radians(a)))
MOT=(122.23,-38.92); GB=(100,-42.5)
def pick(*p): h.click(*h.at(*p)); time.sleep(.3)
def e3():
    "zoom to the pair. A line from center to center, and the wall between the two crossings"
    wide(); zoom(80,-20,150,-75); grid(False); pen(1,1,5); d('l1','pz'); pick(*on(GB,3.4,60)); d('','pz'); pick(*on(MOT,7.5,300))
    pen(1,1,1); h.type('bp'); time.sleep(.3); field('#')
    for c in ((107.5,-41.29),on(GB,4,45)),((107.5,-41.29),on(MOT,7.5,225)): d('','ps'); pick(*c[0]); pick(*c[1]); print(h.say(),h.status())
    d('',(108,-29)); print(h.say())
def e4():
    "the angle, from the middle of the ring"
    wide(); zoom(60,-30,140,-104); h.type('bw'); time.sleep(.3); d('',('t',100,-100)); d('','pz'); pick(*on(GB,3.4,120)); d('','pz'); pick(*on(MOT,7.5,300)); print(h.say()); d('',(105,-72)); print(h.say())
def f1():
    "two pointers"
    wide(); grid(True); h.goto(470,440); h.type('pf'); time.sleep(.3); d('',(102,-161),(125,-182)); d('',(36,-70.5),(24,-17))
def size():
    h.menu('Zeichnen','Text','Textgröße'); time.sleep(.7); h.click(389,150); h.click(*h.find('OK',exact=True)); time.sleep(.4)
def f2():
    "letters five high; the notes, the cut marks, the name"
    size(); h.menu('Zeichnen','Text','Linksbündig'); time.sleep(.3)
    text((127,-184.5),'4 x M8, 11 deep','on ø115'); text((9,-9.5),'4 x ø9, ø15 x 9','on ø130')
def text(at,*L):
    d('',at)
    for l in L:
        for c in l: alt('o') if c=='ø' else h.type(c)
        h.key('Return'); time.sleep(.2)
def f3(): text((103,-10),'A'); text((73,-191),'A'); text((228,-191),'A-A'); text((136,-9.5),'Adapter ring','steel')
def f4():
    h.menu('Zeichnen','Rechteck','2 Eckpunkte'); time.sleep(.3); d('',(6,-3),(271,-194)); h.goto(500,470); h.type('v'); time.sleep(.8)
def tm(f):
    t=time.time(); print('at',round(t-T0,1),end=' '); globals()[f](); print(f,round(time.time()-t,1),h.say(),flush=True); h.shot and h.shot('s-'+f)

def turn1(): measure(); turn(15); measure()
def turn2(): turn(5); measure()
def go(names='b1 b2 turn1 turn2 c4 d1 d2 d3 d3b d4 e1 e2 e3 e4 f1 f2 f3 f4'):
    for f in names.split(): tm(f)
def paper():
    "the print window"
    h.menu('Zeichnung','Zeichnung ausgeben','Drucker'); time.sleep(1); h.click(323,136); h.click(357,226); h.click(504,74); time.sleep(.6)
def out():
    "prints; the paper comes out of the serial port"
    h.click(144,402)
