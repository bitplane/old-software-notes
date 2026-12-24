"""scene.py - the film's work, one step for each line of the script, at a person's speed.   run(s,'b1',...) plays steps and prints their seconds; steps with a small x are off camera"""
import time
from studio import *
FULL=(4.4,444.6,17.64)
LAYERS=[(1,'SHEET',7),(2,'WOOD',6),(3,'CANVAS',15),(4,'BOWS',8),(5,'WHEELS',12),(6,'BARREL',14),(7,'GRASS',10),(8,'FLOWERS',13),(9,'SIZES',11),(10,'TEXT',15)]
W=t=time.sleep
def pts(s,*P):
    for p in P: s.pt(*p); t(.14)
def cmd(s,keys,*P,close=False,esc=True):
    s.keys(keys,.25); pts(s,*P)
    if close: s.type('c\n'); t(.25)
    if esc: s.key('Escape'); t(.15); s.home()
def icon(s,name,*P): s.click(622,SIDE[name]); t(.25); pts(s,*P); s.home()
def corners(s,a,b):
    "chooses by a window clicked with the mouse, then Esc"
    s.still()
    if not s.lit('Wn'): s.key('F4'); t(.2)
    pts(s,a,b); t(.25); s.key('Escape'); t(.35)
def zoom(s,a,b): s.keys('iw',.25); pts(s,a,b); s.still(.3); s.home(); k=605.1/(b[0]-a[0]); s.view=(1.4-a[0]*k,450+a[1]*k,k)
def out(s): s.keys('ia',.25); s.still(.3); s.home(); s.view=FULL
def kind(s,k): s.keys('dos',.2); s.key(k); t(.2); s.key('o'); t(.2); s.home()
def update(s): s.keys('iu',.25); s.still(.3); s.home()
def use(s,x,y,scale):
    s.keys('su',.25); t(.3); s.key('s'); s.type(f'{scale}\n'); t(.2); s.click(248,122); t(.3); s.pt(x,y); t(.3); s.home()
def ax(s): "off camera: nothing left of the last drawing"
def xstart(s): s.home(); s.aspect(); s.home()
def b1(s):
    s.menu('File','New'); t(.5); s.click(290,138); t(.5); s.key('f'); t(.5); s.key('o'); t(.5); s.key('w'); t(.3); s.type('3\n'); t(.4); s.key('p'); t(.3); s.type('1\n'); t(.5); s.key('o'); t(.8); s.home(); s.view=FULL
def b3(s):
    s.menu('Option','Grid'); t(.4)
    for key,v in(('x',1),('y',1),('h',.25),('v',.25)): s.key(key); t(.2); s.type(f'{v}\n'); t(.25)
    s.key('g'); t(.25); s.key('s'); t(.25); s.key('o'); t(.5); s.home()
def xlayers(s):
    for n,name,c in LAYERS: s.layer(n,name,c)
    s.file('fifs','NFONT.FOT'); t(.6); s.home(); s.layer(1); s.style('SOLID','s')
    s.keys('sr',.3); t(.4)
    if s.window(): s.key('y'); t(.4)
    s.home()
def b4(s): s.layer(2)
def c1h(s): s.hatch('Horiz')
def c1(s): kind(s,'l'); cmd(s,'dop',(7.5,11.5),(8,8.75),(18,8.75),(18.5,11.5),close=True)
def c3l(s): s.layer(3); s.fill('SOLID')
def c3(s): kind(s,'s'); cmd(s,'dop',(7.5,11.5),(6.25,16),(9.5,15.75),(13,15.5),(16.5,15.75),(19.75,16),(18.5,11.5))
def c4l(s): s.fill(None); s.layer(4)
def c4(s):
    for a,b in(('9.5,11.5','9.25,15.5'),('13,11.5','13,15.25'),('16.5,11.5','16.75,15.5')): s.keys('dl',.25); s.xy(a); t(.3); s.xy(b); t(.3); s.home()
def d1l(s): s.layer(5); s.style(thick='f')
def d1(s): zoom(s,(11.75,5.25),(20.25,11.25))
def d2(s): s.click(622,SIDE['circle']); t(.4); s.pt(16,8.25); t(.4); s.type('r2.25,0'); t(.3); s.key('Return'); t(.4); s.home()
def d3l(s): s.style(thick='t')
def d3(s): icon(s,'circle',(16,8.25),(16,8.75)); icon(s,'line',(16,8.75),(16,10.5))
def d4(s): s.keys('ea',.25); corners(s,(15.75,8.5),(16.25,9)); s.key('c'); t(.4); s.key('t'); t(.3); s.type('11\n'); t(.7); s.key('o'); t(.4); s.pt(16,8.25); t(.8); s.home()
def d5(s):
    out(s); s.keys('ec',.25); corners(s,(15.25,7.5),(16.75,9)); pts(s,(16,8.25),(9.5,7.75)); t(.5); s.home()
    s.keys('es',.25); corners(s,(8.75,7),(10.25,8.5)); t(.2)
    for key in 'xy': s.key(key); t(.2); s.type('.8\n'); t(.3)
    s.key('o'); t(.4); s.pt(9.5,7.75); t(.6); s.home()
def d6l(s): s.style(thick='s'); s.layer(2); s.fill('SOLID'); kind(s,'t')
def d6(s):
    for a,b in(((9.5,7.75),(1.25,7)),((9.5,7.75),(16,8.25))): s.keys('dop',.25); s.type('.25\n'); t(.3); pts(s,a,b); s.home()
def d7(s): update(s)
def e1l(s): s.layer(6); kind(s,'l')
def e1(s): cmd(s,'dop',(12.25,8.75),(12,9.75),(12.25,10.75),(13.5,10.75),(13.75,9.75),(13.5,8.75),close=True)
def e1m(s): s.fill(None); s.layer(2); s.style(thick='t')
def e1h(s): icon(s,'line',(12,9.25),(13.75,9.25)); icon(s,'line',(12,10.25),(13.75,10.25))
def f1l(s): s.style(thick='s'); s.layer(7)
def f1(s): s.hatch('Slash'); cmd(s,'dop',(1,5),(1,5.75),(8,6),(22,6),(29,5.75),(29,5),close=True)
def f1m(s): s.fill(None)
def f1p(s): cmd(s,'dop',(1,5.75),(8,6),(22,6),(29,5.75))
def f3l(s): s.layer(8); s.fill('SOLID')
def f3(s):
    zoom(s,(17,5),(23,9)); icon(s,'circle',(20,7.5),(20,7.75)); s.keys('ea',.25); corners(s,(19.5,7.25),(20.5,7.75)); s.key('c'); t(.3); s.key('t'); t(.3); s.type('4\n'); t(.4); s.key('o'); t(.4); s.pt(20,7.25); t(.7); s.home(); icon(s,'line',(20,6),(20,7))
def f3s(s): s.keys('sm',.25); corners(s,(19.25,5.75),(20.75,8)); s.type('FLOWER\n'); t(.4); s.pt(20,6); t(.6); s.home()
def f4(s):
    out(s)
    for x,y,k in((21.25,6,.7),(12.75,6,.5),(4,5.75,.5),(25,6,.7)): use(s,x,y,k)
def f2l(s): s.fill(None); s.layer(7)
def f2(s):
    cmd(s,'dop',(28.5,6.5),(29,5.75),(29,6.75),(29.25,5.75),(29.5,6.5)); s.keys('ea',.25); corners(s,(28.25,6.25),(28.75,6.75)); s.key('p'); t(.3); s.key('t'); t(.3); s.type('22\n'); t(.5); s.key('o'); t(.4); corners(s,(.75,5.5),(1.25,6)); s.pt(29,5.75); t(1.2); s.home()
def g1l(s): s.layer(2); s.hatch('Horiz'); kind(s,'l')
def g1(s): cmd(s,'dop',(23.25,8.75),(26.75,8.75),(27,11.5),(23,11.5),close=True)
def g1a(s): s.fill('SOLID'); icon(s,'box',(22.5,8),(27.5,8.5)); s.layer(3); kind(s,'s')
def g1c(s): cmd(s,'dop',(23,11.5),(22.5,13.5),(23,15.75),(25,16.75),(27,15.75),(27.5,13.5),(27,11.5))
def g1o(s): s.layer(4); s.fill('BW75%'); s.keys('dcseo',.25); s.home()
def g1e(s): cmd(s,'dcp',(25,14),(25.75,15))
def g1r(s): s.keys('dcsro',.25); s.home(); s.layer(5); s.fill('SOLID')
def g2(s): icon(s,'box',(22.25,6),(22.5,10.5)); s.keys('ec',.25); corners(s,(22,5.75),(22.25,6.25)); pts(s,(22.25,6),(27.5,6)); t(.4); s.home()
def g2l(s): s.fill(None); update(s)
def h1l(s): s.layer(9); s.text_setup(.6,.5,0,1.2,'l','1'); s.dim_setup('d','p')
def h1(s): cmd(s,'mdp',(7.5,4),(18.5,4))
def h2(s): cmd(s,'mdp',(22.25,4),(27.75,4)); icon(s,'dimension',(29.25,6),(29.25,16.5))
def h3(s): cmd(s,'lf',(17,15),(20.25,18.75))
def h3t(s): s.layer(10); s.say(20.5,18.6,'CANVAS'); s.say(11,2.5,'FROM THE SIDE'); s.say(22.75,2.5,'FROM BEHIND'); s.say(1,1,'3 FEET TO THE INCH')
def h4l(s): s.fill('SOLID'); s.text_setup(1.6,1.3,0,1.2,'l','2')
def h4(s): s.home(); s.click(622,SIDE['text']); t(.3); s.pt(1,19.5); t(.3); s.type('COVERED WAGON\n'); t(.4); s.key('Escape'); t(.2); s.home()
def i1(s):
    s.menu('Option','Toggle'); t(.4); s.key('m'); t(.4); s.key('o'); t(.4); s.home()
def i1x(s): s.fill(None); s.keys('og'); t(.3); s.key('g'); t(.2); s.key('s'); t(.2); s.key('o'); t(.4); s.home(); update(s)
def i1s(s):
    s.menu('File','Save'); t(.5); s.key('f'); t(.3); s.type('WAGON\n'); t(.4); s.key('o'); t(.8)
    if s.window(): s.key('y'); t(.8)
    s.home()
ALL='xstart b1 b3 xlayers b4 c1h c1 c3l c3 c4l c4 d1l d1 d2 d3l d3 d4 d5 d6l d6 d7 e1l e1 e1m e1h f1l f1 f1m f1p f3l f3 f3s f4 f2l f2 g1l g1 g1a g1c g1o g1e g1r g2 g2l h1l h1 h2 h3 h3t h4l h4 i1 i1x i1s'.split()
SHOWN='b1 b3 b4 c1h c1 c3l c3 c4 d1 d2 d3 d4 d5 d6 d7 a3 i2 g1e e1 e1h f1 f3 f3s f4 f2 g1 g1c g2 h1 h2 h3 h4 i1 i1s'.split()     # on camera; the rest are cut out
def run(s,*steps):
    s.home()
    if not steps: steps=ALL
    if steps[0]=='from': steps=ALL[ALL.index(steps[1]):(ALL.index(steps[2])+1 if len(steps)>2 else None)]
    s.view=FULL if ALL.index(steps[0])<ALL.index('d2') or ALL.index(steps[0])>ALL.index('d4') else (1.4-11.75*71.19,450+5.25*71.19,71.19)
    if steps[0]=='f3s': s.view=(1.4-17*100.85,450+5*100.85,100.85)
    for n in steps:
        s.speed=1 if n in SHOWN else 3; t0=time.time(); globals()[n](s); d=round(time.time()-t0,1); print(n,d,end='  ',flush=True); print(n,s.speed,d,file=open(D+'/times.txt','a')); s.shotn(n) if n in getattr(s,'keep',()) else None
def a3(s): "red letters and the buttons: opens Draw and Edit with keys, then runs the pointer down the side"; s.home(); s.key('d'); t(1.6); s.key('Escape'); t(.4); s.key('e'); t(1.2); s.key('Escape'); t(.4); s.home(); s.move(622,SIDE['line'],1.2); t(.4); s.move(622,SIDE['text'],2.2); t(.4); s.move(300,250,.8)
def i2(s): "the Style window, where outlines are made thick; left with Cancel"; s.menu('Option','Style'); t(.6); s.key('t'); t(1.4); s.key('Escape'); t(.4); s.home()
