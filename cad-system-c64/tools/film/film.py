"""the whole film, line by line (plan/script.txt). Every part is a function, so that a part can be rehearsed alone."""
from cad import *
def wait(f,word,n=8):
    for i in range(1500):
        f.c.frame(4)
        if word in ' '.join(f.text()): f.c.frame(n); return
    raise SystemExit('no '+word)
def quick(f):
    c=f.c; f.skip(); wait(f,'WHICH',40); c.fastdisk(); c.frame(30); c.key(b'\r'); wait(f,'ERASE',20); c.key(b'Y'); f.ready(b'MENU'); c.frame(60); f.load(b'L')
def job(f):
    c=f.c; f.skip(); wait(f,'WHICH',40); c.fastdisk(); c.frame(30)
    f.rec(); f.say('job',0.6); f.cam(160,62,1.55,9); f.over()
    f.say('intro'); f.over()
    f.say('drives'); f.cam(130,90,1.35,1.5); f.till(3.0); c.key(b'\r'); c.frame(60); f.cam(160,100,1,1.5); wait(f,'ERASE',20); f.till(5.6); c.key(b'Y'); c.frame(20)
    f.skip(); f.ready(b'MENU'); c.frame(60); f.rec(); c.frame(4); f.over()
    f.say('menu'); f.cam(125,55,1.6,2); f.till(4); f.cam(125,135,1.6,4); f.till(9); f.cam(160,100,1,1.5); f.over()
def colors(f):
    c=f.c; f.say('colors'); f.till(1.6); f.load(b'\xbc',see=4); f.skip(); wait(f,'CROSSHAIR',10); f.rec(); c.frame(10); f.cam(100,40,1.8,1); f.till(3.4)
    c.key(b'\x86'); c.frame(50); f.cam(100,100,1.5,1)
    for i in range(17):
        if c.raw()[100,200]==6: break
        f.key(b'\x86',30)
    f.till(6.6)
    for i in range(7): f.key(b'\x88',14)
    f.over(); f.skip(); f.load(b'\r',b'MENU',see=0); f.rec()
def outline(f):
    f.say('outline'); f.load(b'\xcc'); f.cam(130,110,1.25,2); f.till(3.2); f.at(30,176); f.at(30,92); f.over()
    f.say('roof'); f.cam(160,85,1.15,2); f.at(66,44); f.at(160,12); f.at(254,44); f.at(290,92); f.over()
    f.say('close'); f.cam(160,100,1,2); f.at(290,176); f.at(30,176,30); f.over()
def doors(f):
    f.say('doors'); f.load(b'\xc2'); f.cam(100,130,1.6,1.5); f.till(2); f.at(31,132); f.at(36,175,30); f.part(.62); f.cam(220,130,1.6,2.2); f.at(284,132); f.at(289,175,30); f.over()
    f.say('ground'); f.load(b'X'); f.cam(120,30,1.9,.8); f.till(3.4); f.key(b'V',30); f.till(4.6); f.key(b'5',4); f.skip(); f.c.frame(60); f.rec(); f.c.frame(4); f.cam(160,140,1.2,1)
    f.at(6,178); f.at(316,188); f.rec(4); f.still(20); f.rec(); f.over(.3)
def light(f):
    f.say('rays'); f.load(b'\xd2'); f.cam(160,62,2.3,2); f.till(3); f.at(160,64)
    for x,y in ((160,38),(182,44),(190,64),(182,84),(138,84),(130,64),(138,44)): f.at(x,y,10)
    f.over()
    f.say('erase'); f.load(b'\xc4'); f.cam(160,62,3,2); f.at(142,64); f.at(178,64,4); f.rec(6); f.still(30); f.rec(); f.over()
    f.say('bulb'); f.load(b'\xc3'); f.at(160,64); f.at(172,64,4); f.rec(4); f.still(20); f.rec(); f.over()
def switches(f):
    f.say('term'); f.load(b'\xc2'); f.cam(84,130,3,2); f.at(65,128); f.at(68,131,20); f.at(84,121); f.at(87,124,20); f.at(84,136); f.at(87,139,20); f.over()
    f.say('blade'); f.load(b'L'); f.at(68,130); f.at(84,123,24); f.over()
    f.say('pick'); f.load(b'\xcf'); f.cam(110,115,2,1.2); f.till(3.4); x,y=f.pos(); print('stamp starts',x,y)
    f.step(LEFT,(x+12-88)//8); f.step(DOWN,(170-40-y)//8); f.part(.86); f.cam(84,130,3,1); f.key(b'P',30); f.over()
    f.say('mirror'); f.till(.3); f.key(b'H',30); f.till(2.0); f.key(b'O',20); f.part(.55); f.cam(236,130,2.4,2.4); f.step(RIGHT,21); f.fire(20); f.over()
    f.skip(); f.key(b'\r',10); wait(f,'PRESS'); f.rec()
def wires(f):
    c=f.c; f.say('hot'); f.skip(); f.load(b'R',see=0); f.rec(); f.cam(90,130,2.3,1.6); f.till(3.4); f.at(65,130); f.at(60,150,24); f.over()
    f.say('run'); f.cam(230,110,2,1.6); f.at(254,130); f.at(274,104,20); f.cam(215,95,1.9,1.5); f.at(274,104); f.at(166,73,20); f.part(.6); f.cam(105,110,1.9,2); f.at(52,104); f.at(154,73,20); f.at(52,104); f.at(52,150,20); f.over()
    f.say('fuse'); f.load(b'B'); f.cam(80,140,2.4,1); f.at(46,150); f.at(66,170,20); f.over()
    f.say('upper'); f.load(b'S'); f.cam(160,128,1.5,1.5); f.at(87,122); f.till(3); f.at(232,125,24); f.over()
    f.say('lower'); f.load(b'\xc1'); f.cam(160,50,1.4,.8); f.till(4.4); wait(f,'SEGMENT'); f.key(b'5\r',40); f.till(7.2); f.key(b'3\r',6); f.skip(); c.frame(80); f.rec(); c.frame(4); f.cam(160,130,1.5,1)
    f.at(87,138); f.at(232,138,4); f.still(16); f.over()
def typ(f,s,n=16):
    for ch in s:
        p=f.pos(); f.key(ch.encode(),4); f.skip()
        for i in range(400):
            if f.pos()!=p: break
            f.c.frame(4)
        else: raise SystemExit('no letter '+ch)
        f.rec(); f.c.frame(n)
def tgo(f,X,Y):
    x,y=f.pos()
    if x!=X: f.step(RIGHT if X>x else LEFT,abs(X-x))
    if y!=Y: f.step(DOWN if Y>y else UP,abs(Y-y))
def names(f):
    c=f.c; f.go(66,108); f.say('text'); f.load(b'T'); f.cam(160,50,1.4,.8); c.frame(20); f.key(b'9',10); f.skip(); c.frame(40); f.rec(); c.frame(6); f.key(b'2\r',30); f.key(b'44\r',6); f.skip(); c.frame(100); c.fastdisk(0); f.rec(); c.frame(4)
    f.cam(100,115,2.6,1.2); f.part(.88); typ(f,'WEST'); f.over()
    f.say('east'); f.cam(190,115,1.8,2.5)
    x,y=f.pos(); n=round((218-x)/9); typ(f,' '*n); print('east at',f.pos(),n); f.part(.8); typ(f,'EAST'); f.over()
    f.say('title'); f.cam(140,140,1.5,2); f.key(b'\x11',20); f.rec(8); tgo(f,72,156); f.rec(); f.cam(120,150,2,1.2); typ(f,'FUSE'); f.cam(180,150,1.9,1.5); typ(f,'   '); typ(f,'BARN LIGHT'); f.over()
FIL=[(155,72),(155,71),(155,70),(155,69),(155,68),(156,67),(157,66),(158,65),(159,66),(160,67),(161,66),(162,65),(163,66),(164,67),(165,68),(165,69),(165,70),(165,71),(165,72)]
def zoomed(f):
    """the zoomed view is built slowly in BASIC: its cursor appears when it is complete"""
    for i in range(900):
        f.c.frame(8)
        if f.c.mem(0xd018,1)[0]&0xf0==0x10 and any(b&127==91 for b in f.c.mem(0x400,1000)): break
    f.c.frame(20)
def unzoomed(f):
    """writing the dots back takes a while before the drawing screen returns"""
    for i in range(900):
        f.c.frame(8)
        if f.c.mem(0xd018,1)[0]&0xf0!=0x10: break
    else: raise SystemExit('still zoomed')
    f.c.frame(60); f.still(30)
def filament(f):
    c=f.c; f.say('zoom'); f.skip(); f.key(b'\r',20); wait(f,'PRESS'); f.load(b'O',see=0); f.rec(); f.cam(160,90,1.8,1.5); f.till(3.6)
    x,y=f.pos(); print('zoom box',x,y); f.step(UP,(y+40-106)//8); f.part(.62); f.fire(4); f.skip(); zoomed(f); f.rec(); f.c.frame(4); f.cam(160,100,1,.6); f.over()
    f.say('filament'); c.frame(4)
    for i,(x,y) in enumerate(FIL): f.rec(2 if i<5 else 3); f.dot(x-144,y-56)
    f.rec(); f.over()
    f.say('back'); f.till(.8); f.key(b'_',4); f.skip(); unzoomed(f); f.rec(); f.c.frame(4); f.cam(160,66,3,.3); f.over(); f.cam(160,100,1,2)
def keep(f):
    c=f.c; f.say('save'); f.till(.6); f.load(b'\xb3'); f.cam(130,60,1.6,.8); typk(f,'BARN LIGHT'); f.key(b'\r',6); f.skip(); wait(f,'PRESS'); f.rec(); c.frame(20); f.over(.3)
    f.say('load'); f.skip(); f.load(b'L',see=0); f.cam(160,100,1,.1); f.rec(); f.till(3.0); f.key(b'\x93',30); f.till(5.2)
    f.load(b'\xb2'); f.cam(130,60,1.6,.6); typk(f,'BARN LIGHT'); f.key(b'\r',6); f.skip(); wait(f,'PRESS'); f.load(b'L',see=0); f.cam(160,100,1,.1); f.rec(); c.frame(6); f.over(.4)
def typk(f,s):
    f.c.frame(10)
    for ch in s: f.key(ch.encode(),9)
    f.c.frame(16)
def finish(f):
    f.at(312,20,2) if 0 else f.go(312,20); f.say('check'); f.cam(78,130,2.8,1.5); f.till(3.4); f.cam(160,122,2.2,1.5); f.till(5.4); f.cam(246,125,2.6,1.6); f.till(7.2); f.cam(170,70,2.6,1.8); f.over()
    f.say('flip'); f.cam(84,130,3.4,1.8); f.till(4.6); f.cam(238,130,3,2.2); f.till(7.2); f.cam(160,130,1.7,2); f.over()
    f.say('end'); f.cam(160,100,1,2.2); f.over(3)
PARTS=[job,colors,outline,doors,light,switches,wires,names,filament,keep,finish]
