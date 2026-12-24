"""draws the practice drawing, a garden shed 1:20 (front and floor plan), at a person's speed: shed(s,'step',...). Sizes are real millimetres. The seconds of every step go to shed-times.txt"""
import time
from studio import *
V=2.0864/20
LAYERS=[(1,'SHEET',7),(2,'WALLS',6),(3,'ROOF',12),(4,'OPENINGS',11),(5,'GARDEN',10),(6,'SIZES',14),(7,'TEXT',15)]
class Shed:
    def __init__(k,s): k.s=s; s.view=(4.4,444.6,V)
    def draw(k,keys,*pts,close=False):
        "a drawing command by its letters, then the points clicked with the mouse (SNAP puts them right)"
        s=k.s; s.home(); s.keys(keys,.25)
        for p in pts: s.pt(*p); time.sleep(.15)
        if close: s.type('c\n'); time.sleep(.2)
        s.home()
def sheet(k): k.s.new(dwg='20',paper='1',decimals='0')
def layers(k):
    for n,name,c in LAYERS: k.s.layer(n,name,c)
def snap(k):
    s=k.s; s.home(); s.keys('og'); time.sleep(.2)
    for key,v in(('x',500),('y',500),('h',50),('v',50)): s.key(key); time.sleep(.2); s.type(f'{v}\n'); time.sleep(.2)
    s.key('g'); time.sleep(.2); s.key('s'); time.sleep(.2); s.key('o'); time.sleep(.4); s.home()
def walls(k): k.s.layer(2); k.s.hatch('Horiz'); k.draw('db',(400,800),(2400,2500))
def roof(k): k.s.layer(3); k.s.hatch('BRICK'); k.draw('dop',(300,2500),(2500,2500),(1400,3150),close=True)
def door(k):
    s=k.s; s.layer(4); s.fill('SOLID'); k.draw('db',(550,800),(1250,2400)); s.fill(None)
def door2(k): k.s.layer(2); k.draw('dl',(600,850),(1200,2350)); k.draw('db',(600,850),(1200,2350)); k.draw('dcp',(1150,1600),(1200,1600))
def window(k):
    s=k.s; s.layer(4); s.fill('SOLID'); k.draw('db',(1550,1550),(2150,2050)); s.fill(None); s.layer(2)
def panes(k):
    s=k.s; s.style(thick='t')           # lines, not a box: a Thick box hangs the PIC and HPGL exports
    k.draw('dl',(1550,1550),(2150,1550),(2150,2050),(1550,2050),(1550,1550)); k.draw('dl',(1850,1550),(1850,2050)); k.draw('dl',(1550,1800),(2150,1800)); s.style(thick='s')
def ground(k): k.s.layer(5); k.s.style(thick='f'); k.draw('dl',(100,800),(2900,800)); k.s.style(thick='s')
def flower(k):
    s=k.s; s.layer(5); k.draw('dl',(2700,800),(2700,1200)); s.layer(3); s.fill('SOLID'); k.draw('dcp',(2700,1350),(2750,1350)); s.fill(None)
def petals(k):
    s=k.s; s.home(); s.keys('ea'); s.win('2640,1290','2760,1410'); s.key('c'); time.sleep(.2); s.key('t'); time.sleep(.2); s.type('5\n'); time.sleep(.3); s.key('o'); time.sleep(.3); s.xy('2700,1250'); time.sleep(.5); s.home()
def symbol(k):
    s=k.s; s.home(); s.keys('sm'); s.win('2550,790','2850,1450'); s.type('FLOWER\n'); time.sleep(.4); s.xy('2700,800'); time.sleep(.5); s.home()
def flowers(k):
    s=k.s; s.layer(5)
    for x,sc,an in((1500,.8,0),(1750,1,10),(2000,.7,-8),(2250,.9,0)):
        s.home(); s.keys('su'); time.sleep(.4); s.key('s'); s.type(f'{sc}\n'); time.sleep(.2); s.key('a'); s.type(f'{an}\n'); time.sleep(.2); s.click(248,122); time.sleep(.4); s.pt(x,800); time.sleep(.3); s.home()
def plan(k):
    s=k.s; s.layer(2); s.hatch('Slash'); s.home(); s.keys('dosto'); s.home(); s.keys('dop'); time.sleep(.2); s.type('100\n'); time.sleep(.2)
    for p in((4000,1500),(5150,1500),(5150,3000),(3150,3000),(3150,1500),(3300,1500)): s.pt(*p); time.sleep(.15)
    s.home(); s.fill(None)
def plan2(k):
    s=k.s; s.layer(4); s.fill('SOLID'); k.draw('db',(4300,1500),(4900,1600)); s.fill(None); k.draw('dl',(3300,1500),(3300,800)); s.home(); s.keys('dac'); s.xy('3300,1500','4000,1500','3300,800'); time.sleep(.3); s.home()
def bench(k): k.s.layer(2); k.draw('db',(3300,2500),(5000,2900))
def sizes(k):
    s=k.s; s.layer(6); s.text_setup(100,80,0,1,'l','1'); s.dim_setup('d','p')
    for a,b in(((400,550),(2400,550)),((200,800),(200,2500)),((3150,3150),(5150,3150)),((3000,1500),(3000,3000))): k.draw('mdp',a,b)
def words_(k):
    s=k.s; s.layer(7); s.text_setup(100,80,0,1,'l','1'); s.say(1050,300,'FRONT VIEW'); s.say(3800,3400,'FLOOR PLAN'); s.say(3700,2650,'WORK BENCH')
    k.draw('lf',(1900,2800),(2500,3300)); s.say(2550,3270,'ROOF')
def title(k):
    s=k.s; s.layer(7); k.draw('db',(3100,100),(5300,650)); s.text_setup(220,180,0,1,'l','2'); s.say(3200,370,'GARDEN SHED'); s.text_setup(80,64,0,1,'l','1'); s.say(3200,180,'SCALE 1:20   SIZES IN MM')
def clean(k): k.s.home(); k.s.keys('iu'); k.s.still(.4); k.s.home()
def shed(s,*steps):
    k=Shed(s)
    for n in steps:
        t0=time.time(); globals()[n](k); t=round(time.time()-t0,1); print(n,t,'s',flush=True); print(n,t,file=open(D+'/shed-times.txt','a'))
def busy(s,limit=150):
    "waits until no status line or 'Scanning' message is up, and says how long it took"
    t0=time.time()
    while time.time()-t0<limit:
        L=' '.join(text())
        if not any(w in L for w in('STATUS','Scanning','Accessing')): return round(time.time()-t0,1)
        time.sleep(.4)
    raise Problem('still busy after '+str(limit)+' s: '+str(text()[:3]))
def exports(s,name,a,b,part,kinds='pwvsc',rest=True):
    "every format the program offers: name is up to 7 letters, a b two typed corners that hold it all, part two corners for the DCH export"
    for k in kinds:
        s.file('fx'+k,name); time.sleep(.8)
        if s.window(): print(k,'window',text()[:5]); s.key('n' if k=='c' else 'o'); time.sleep(.8)
        w=busy(s); s.still(.6); print(k,w,'s',text()[:1],flush=True); s.home()
    if not rest: return
    s.file('fxb',name); time.sleep(.5); print('b',text()[:1]); s.xy(a,b); time.sleep(1); print(busy(s),'s'); s.still(.6); s.home()
    s.file('fxd',name+'D'); time.sleep(.5); print('d',text()[:2]); s.win(*part); print('d',text()[:2]); s.xy(part[0]); time.sleep(.8); busy(s); s.home(); s.keys('iu'); s.still(.8); s.home()
    for d,e in(('HP7470','PLT'),('Postscript','PS')): s.plot(d,f'{name}.{e}'); print(d,flush=True)
def begin(s,name):
    "cold start: past the reminder window, then loads a drawing"
    time.sleep(1); s.key('c'); time.sleep(1.5); s.home(); s.file('fl',name); time.sleep(1.5); s.still(.8); s.home()
def styletest(s,names,x=111.6,x2=133.6,y0=170):
    "one line of each style on an empty sheet, PIC export after each: the last name printed without a time is the one that hangs"
    from testsheet import STYLES
    s.new()
    for n in names:
        s.style(n); s.home(); s.keys('dl'); y=y0-10*STYLES.index(n); s.xy(f'{x},{y}',f'{x2},{y}'); s.home(); print(n,end=' ',flush=True)
        s.file('fxp','STY'+str(STYLES.index(n))); time.sleep(.6); print(busy(s,25),'s',flush=True); s.home()
def linetest(s,rows):
    s.new()
    for i,(n,a,b) in enumerate(rows):
        s.style(n); s.home(); s.keys('dl'); s.xy(a,b); s.home(); print(n,a,b,end=' ',flush=True)
        s.file('fxp',f'LIN{i}'); time.sleep(.6); print(busy(s,25),'s',flush=True); s.home()
def without(s,name,*areas,out='WITHOUT',limit=25):
    "loads a drawing, erases what is in the given windows (nothing is saved) and tries the PIC export"
    s.home(); s.file('fl',name); time.sleep(2); s.still(.8); s.home(); n=[]
    for a in areas:
        s.keys('ee'); s.win(*a); time.sleep(.4); n.append(tt_(s)); s.key('y'); time.sleep(.8); s.home()
    print(areas,n,end=' ',flush=True); s.file('fxp',out); time.sleep(.6); print(busy(s,limit),'s',flush=True); s.home()
def tt_(s): return text()[0]
def cold(s): time.sleep(1); s.key('c'); time.sleep(1.5); s.home(); s.new()
def save(k):
    s=k.s
    if not getattr(s,'saved',0): s.file('fs','SHED')
    else: s.home(); s.keys('fs'); time.sleep(.5); s.key('o')
    time.sleep(.6)
    if s.window(): s.key('y'); time.sleep(.8)
    s.home(); s.saved=1
def redflowers(k):
    s=k.s; s.home(); s.keys('al'); s.win('1450,750','2300,850'); time.sleep(.4); s.choose('ROOF',(200,105,380,240),(394,(118,232)),0); time.sleep(.2); s.key('o'); time.sleep(.6); s.home()
def font2(k,name='NFONT.FOT'):
    "Import, FONTS, Secondary: text in font 2 is not shown until this is done, in every session"
    k.s.file('fifs',name); time.sleep(.6); k.s.home()
def exportall(s,name,a,b,part,kinds='pwvsc'):
    "font 2 first, then exports over the old files"
    k=Shed(s); font2(k); clean(k)
    for x in kinds:
        s.file('fx'+x,name); time.sleep(.8)
        if any('Replace' in l or 'REPLACE' in l or 'CONFIRM' in l for l in text()): s.key('y'); time.sleep(.8)
        if s.window(): s.key('n' if x=='c' else 'o'); time.sleep(.8)
        print(x,busy(s),'s',flush=True); s.still(.6); s.home()
    s.file('fxb',name); time.sleep(.5)
    if s.window(): s.key('y'); time.sleep(.5)
    print(text()[:1]); s.xy(a,b); time.sleep(1); busy(s); s.still(.6); s.home(); s.keys('iu'); s.still(.8); s.home()
    for d,e in(('HP7470','PLT'),('Postscript','PS')): s.plot(d,f'{name}.{e}'); print(d,flush=True)
