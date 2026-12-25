# practice.py - the flange, as five scripts for ./p, one after the other (SPEED=1.2). Split it at the lines of dashes
# ------------------------------ f1
d=lambda *a:h.do(*a,quiet=True)
h.new()
d('rg'); time.sleep(.4); h.click(240,170)
for y in (170,198): h.click(395,y); h.key('Super_R+x'); h.type('0.5'); h.key('Return')
time.sleep(.2); shot('g'); p=h.find('OK',exact=True); h.click(*p); time.sleep(.4); d('ra'); h.look(); t1=time.time()
def c(x,y,r): d('k1'); h.pt(x,y); h.ex(r)
d('d2'); c(58,-75,45); c(58,-75,15); c(58,-42,4.5)
d('d1'); d('m5'); c(58,-75,33); d('l1',(58,-26),(58,-124)); d('l1',(9,-75),(107,-75)); d('l1',(120,-75),(180,-75)); d('m1'); d('d2')
d('md',(61,-39),(58,-75)); h.ex(0); h.ex(60); h.ex(5); h.menu('Bearbeiten','Selektion','Selektion löschen'); time.sleep(.3); print('front',time.time()-t1,h.status()); shot('a')
# ------------------------------ f2
d=lambda *a:h.do(*a,quiet=True); h.look(); t1=time.time()
a=h.at(124,-26); b=h.at(178,-80); h.zoom(*a,*b); h.look(); print(h.m); 
d('re',(130,-30),(142,-37.5))
B=[(130,-46.5),(142,-46.5),(142,-55),(172,-55),(172,-60),(130,-60),(130,-46.5)]; d('l1'); 
for p,q in zip(B,B[1:]): d('',p,q)
for x in (130,142): d('',(x,-37.5),(x,-46.5))
for x in (130,172): d('',(x,-60),(x,-75))
d('d1'); d('m5'); d('',(126,-42),(146,-42)); d('m1'); d('d2')
d('r2',(142,-49),(152,-55)); h.ex(4); h.click(*h.at(146,-51)); time.sleep(.4); d('f2',(165,-55),(172,-58))
print(time.time()-t1); shot('a'); d('v'); time.sleep(.8); shot('b')
# ------------------------------ f3
d=lambda *a:h.do(*a,quiet=True); h.look(); t1=time.time()
def cl(): h.menu('Bearbeiten','Selektion','Selektion löschen'); time.sleep(.3)
d('sm',(125,-28),(174.5,-76.5)); d('kf',(135,-75),(165,-75)); cl(); shot('a'); print(time.time()-t1)
d('d1')
d('sb',(136,-30)); d('ss',(133,-32)); time.sleep(1); print(h.say()); shot('b')
h.goto(500,470); print(h.do('sk',(160,-55),quiet=True)); time.sleep(.5); shot('c'); print(h.do('ss',(133,-52),quiet=True)); time.sleep(1); shot('d'); print(time.time()-t1)
# ------------------------------ f7
d=lambda *a:h.do(*a,quiet=True); h.look(); t1=time.time()
def cl(): h.menu('Bearbeiten','Selektion','Selektion löschen'); time.sleep(.3)
def flt(*n):
    h.menu('Bearbeiten','Selektion','Selektionsfilter'); time.sleep(.6); h.click(190,316 if n else 288)
    for i in n: h.click(*{'Bem':(244,198),'Schr':(244,226)}[i])
    h.click(118,354); time.sleep(.4)
d('ra')
E1=[(136,-46.5),(142,-49),(143.2,-53.8),(158,-55),(171,-56),(172,-58.6),(150,-60),(130,-53)]; m=lambda L:[(x,-150-y) for x,y in L]
for L,q in(([(136,-30)],(133,-32)),(E1,(133,-52)),([(136,-120)],(133,-118)),(m(E1),(133,-98))):
    d('sb',*L); 
    if q[1]==-52: shot('a')
    d('ss',q); time.sleep(.6); cl()
d('ra'); h.type('x'); time.sleep(.6); shot('b'); print(time.time()-t1)
# ------------------------------ f8
d=lambda *a:h.do(*a,quiet=True); h.type('-'); time.sleep(.8); h.look(); print(h.m); t1=time.time()
def dim(a,b,at,t=''):
    d('bv'); h.pt(*a); h.pt(*b); h.click(330,51); h.key('Super_R+x'); h.type(t); h.key('Return'); d('',at)
dim((130,-30),(142,-30),(150,-20)); dim((130,-120),(172,-95),(150,-134)); dim((130,-30),(130,-120),(119,-55),'/O'); dim((172,-60),(172,-90),(184,-70),'/O')
print(time.time()-t1); shot('a')
# ------------------------------ f9
d=lambda *a:h.do(*a,quiet=True); h.look(); t1=time.time(); d('ra')
d('bd',(35,-98),(63,-79)); d('ra'); shot('b')
h.menu('Zeichnen','Text','Textgröße'); time.sleep(.6); h.click(389,150); p=h.find('OK',exact=True); h.click(*p); time.sleep(.4)
d('tl',(12,-14),'Flansch','<Return>','Alu, 6 x 9 mm','<Return>'); h.menu('Zeichnen','Rechteck','2 Eckpunkte'); time.sleep(.3); d('',(4,-4),(196,-146)); h.type('x'); time.sleep(.6); shot('flansch'); print(time.time()-t1)
h.menu('Zeichnung','Statistik'); time.sleep(1); shot('c'); h.shut()
