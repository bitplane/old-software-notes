import time
T0=time.time(); LOG=[]
def step(n):
    global T0; LOG.append((n,round(time.time()-T0,1))); T0=time.time(); print(*LOG[-1],flush=True)
_typ=h.typ
def slow(t):
    for c in t: _typ(c); w(.09)
h.typ=slow; _click=click
def click(x,y,b=1): h.move(x,y); w(.1); h.press(b,.08); w(.25)
cy.click=click
clear(); step('new sheet')
wallset(.3,0,2.4); step('wall box')
do('wall','axis'); wall(-4,-2.5,4,-2.5); wall(4,2.5,-4,2.5); esc(); step('two long walls')
do('unit','gable'); val(0); val(2.4); val(1.6); bar(); shot('g1'); at(4,-2.5); at(4,2.5); ret(); bar(); shot('g2'); esc(); step('gable wall')
do('unit','gable'); val(0); val(2.4); val(1.6); at(-4,2.5); at(-4,-2.5); ret(); esc(); step('second gable wall'); shot('a')
wallset(.12,0,2.4); do('wall','axis'); wall(1,-2.35,1,2.35); esc(); step('inner wall'); shot('b'); save('practice-1')
for _ in range(3):
    if win('Error'): shut('Error')
esc(); clear(); step('new sheet')
wallset(.3,0,2.4); step('wall box')
do('wall','axis'); wall(-3.85,-2.5,3.85,-2.5); wall(3.85,2.5,-3.85,2.5); esc(); step('two long walls')
do('unit','gable'); val(0); val(2.4); val(1.6); at(3.85,-2.65); at(4.15,2.65); ret(); bar(); shot('g2'); 
at(-4.15,-2.65); at(-3.85,2.65); ret(); esc(); step('two gable walls'); shot('a')
wallset(.12,0,2.4); do('wall','axis'); wall(1,-2.35,1,2.35); esc(); step('inner wall')
do('wall','connall'); w(.3); step('connect'); shot('b'); save('practice-1')
opening('d',-3.5,-2.35,-2.8,-2.65,-1.5,-1,-2.3,-6,-2.6,-1.5); esc(); step('front door'); shot('c')
opening('d',1.06,-1.5,1.06,-.5,3,.6,4,0,3,-.3); esc(); step('inner door')
opening('w',3,-2.35,1.9,-2.65,3.5,-1,2.5,-6); esc(); step('window'); opening('w',-3.5,2.35,-2.5,2.65,-1,1,-2,6); esc(); step('second window'); shot('d')
save('practice-2'); shot('e')
def sw(k): dialog('room','box','Room'); click(dict(d=55,n=142,a=205,v=268)[k],264); w(.2); shut('Room')
sw('d'); T0=time.time()
do('room','area'); at(-3.85,-2.35); at(.94,2.35); ret(); at(-2.5,.4); ret(); val('Workshop'); esc(); step('room 1'); 
do('room','area'); at(1.06,-2.35); at(3.85,2.35); ret(); at(1.9,1.6); ret(); val('Store'); esc(); step('room 2'); shot('a'); sw('d')
T0=time.time(); do('dim','d0'); at(-4,-4); ret()
for x in (-4.15,-2.8,-1.79,1.9,2.91,4.15): at(x,-2.65); ret()
esc(); step('chain of five'); do('dim','d0'); at(-4,-5); ret(); at(-4.15,-2.65); ret(); at(4.15,-2.65); ret(); esc(); step('whole length')
do('dim','d90'); at(-5.5,0); ret(); at(-4.15,-2.65); ret(); at(-4.15,2.65); ret(); esc(); step('depth'); shot('b')
do('d3'); combo(1266,716,3); T0=time.time()
do('d3','polygon'); 
for p in ((-4.5,-3.05,2.16),(4.5,-3.05,2.16),(4.5,0,4),(-4.5,0,4),(-4.5,-3.05,2.16)): at(*p); ret()
bar(); shot('c')
h.move(80,304); h.btn(1,1); w(.5); h.move(205,16); w(.2); h.btn(1,0); w(.3); shut('Dim')
do('dim','style'); bar(); shot('a0'); sel('all'); sel('ok'); esc(); step('figures in metres'); shot('a')
do('d3'); combo(1266,716,16); w(.3); shot('a1'); do('d3','malter'); elems((4.15,1),(-4.15,1)); esc(); step('gable material')
do('d3','camera'); at(9,-9); rel('z',2.2); ret(); at(0,0); rel('z',1.6); ret(); esc(); step('camera'); view(100); shot('b'); save('300-workshop')
do('d3','persp'); w(.6); shot('c'); do('d3','hidden'); w(2); shot('d'); step('hidden lines'); print(win('.'))
click(661-0+0,0+0) if 0 else None
shot('z'); 
for t in ('Option',):
    if win(t): click(690,527) if 0 else shut(t)
esc(); do('d3','plan'); view(100); shot('a0')
do('d3','delete'); elems((-4.5,-2),(-4.5,2)); esc(); shot('a')
combo(1266,716,17); w(.3); do('d3','malter'); elems((4.15,1),(-4.15,1)); esc()
combo(1266,716,15); w(.3); shot('a1')
T0=time.time(); do('d3','polygon')
def pz(x,y,z): at(x,y); rel('z',z); ret()
for p in ((-4.5,-3.05,2.16),(4.5,-3.05,2.16),(4.5,0,4),(-4.5,0,4)): pz(*p)
bar(); at(-4.5,-3.05); shot('b'); bar(); ret(); bar(); shot('c')
def pz(x,y,z): at(x,y); rel('z',z); ret()
for p in ((-4.5,3.05,2.16),(4.5,3.05,2.16),(4.5,0,4),(-4.5,0,4)): pz(*p)
at(-4.5,3.05); ret(); esc(); step('one roof half')
do('d3','light'); at(3,-10); rel('z',9); ret(); esc(); step('light'); view(100); shot('a'); save('300-workshop')
do('d3','persp'); w(.6); shot('b'); do('d3','hidden'); w(1); step('hidden lines'); shot('c'); shut('Option')
do('d3','ne') ; w(.5); shot('d'); do('d3','plan'); view(100)
eps('300-workshop'); pov('300-workshop'); prn('300-workshop',-10,-14); step('three exports'); view(100); shot('e')
