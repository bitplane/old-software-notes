# The whole session. usage: take.py [--rec DIR] STEP...   (steps are the functions below, in order)
import sys, json, time
import g
MENU={'project':32,'edit':90,'draw':130}
def menu(m,item,sub=None,shots=None):
    g.mv(MENU[m],4); g.rdown(); g.mv(MENU[m]+20,item,.45)
    if sub: g.mv(100,item,.3); g.mv(sub[0],sub[1],.4)
    g.hold(.35); g.rup()
def poly(pts,dur=None):
    time.sleep(1.2)
    for x,y in pts+[pts[0]]: g.click(x,y,after=.15,dur=dur)
EARTH=(90,46); LAWN=(90,26); PATH=(90,36); PLANT=(90,56); BOUND=(90,16)
TYPE={'tree':(49,65),'non':(149,65),'flower':(249,65)}
SUB={'dwdec':(49,110),'smdec':(49,135),'meddec':(49,160),'dwfir':(149,110),'smfir':(149,135),'medfir':(149,160),
     'smplant':(49,110),'medplant':(49,135),'lgplant':(49,160),'smhedge':(149,110),'medhedge':(149,135),
     'smfl':(49,110),'medfl':(49,135),'rose':(49,160),'red':(149,110),'orange':(149,135),'yellow':(149,160),'blue':(249,110),'multi':(249,135)}
def lit(pos):
    for i in range(4):
        g.click(*pos)
        px=g.settle(hold=.6)[pos[1]-8,pos[0]-40]
        if px[0]>70 and px[1]<40: return
        print('click again',pos,flush=True)
    raise RuntimeError('gadget never lit')
def choose(t,s,col=None):
    menu('edit',56)
    lit(TYPE[t]); lit(SUB[s])
    if col: lit(SUB[col])
    g.hold(.5); g.click(271,184)
def put(pts,dur=None):
    for x,y in pts: g.click(x,y,after=.2,dur=dur)

def bound():
    g.cue('bound_menu'); menu('edit',16)
    g.cue('scale'); g.click(28,49)
    for i in range(4): g.key('BackSpace',.08)
    for i in range(3): g.key('Delete',.05)
    g.typ('1280',.18); g.key('Return',.8)
    g.cue('ok'); g.hold(1.0); g.click(171,132)
    g.cue('corners'); poly([(45,24),(595,24),(595,244),(45,244)])
    g.hold(.6)
def ground():
    g.cue('earth'); menu('edit',46); poly([(55,30),(585,30),(585,238),(55,238)])
    g.cue('lawn1'); menu('edit',26); poly([(90,74),(255,74),(255,194),(90,194)])
    g.cue('lawn2'); menu('edit',26); poly([(385,74),(550,74),(550,194),(385,194)])
def walk():
    g.cue('path'); menu('edit',36); poly([(295,26),(345,26),(345,242),(295,242)])
    g.hold(.5)
def ground2():
    ground(); walk()
ROSEY=[90,122,154,186]
def plants():
    g.cue('rose_pick'); choose('flower','rose','red')
    g.cue('rose_red'); put([(275,y) for y in ROSEY])
    g.cue('rose_yellow_pick'); choose('flower','rose','yellow')
    g.cue('rose_yellow'); put([(365,y) for y in ROSEY])
    g.cue('hedge_pick'); choose('non','smhedge')
    g.cue('hedge'); put([(x,220) for x in range(64,285,20)],.22); put([(x,220) for x in range(356,578,20)],.22)
    g.cue('tree_pick'); choose('tree','meddec')
    g.cue('tree'); put([(96,56)])
    g.cue('fir_pick'); choose('tree','smfir')
    g.cue('fir'); put([(520,56),(556,62)])
    g.cue('flower_pick'); choose('flower','medfl','multi')
    g.cue('flowers'); put([(x,52) for x in (150,178,206,234)]); put([(x,52) for x in (406,434,462)])
def intro():
    g.cue('why'); g.hold(1.0); g.cue('intro'); g.mv(400,150,1.0); g.hold(1.0)
def save_dialog(name):
    g.click(200,114); g.typ('Drawings:'); g.key('Return',.8); g.click(200,127); g.typ(name); g.hold(.4); g.click(67,142,after=.3); g.settle(hold=2); g.hold(1.0)
def save():
    g.cue('save'); menu('project',46,(122,56)); g.settle(hold=2); save_dialog('dooryard.dat')
def look(downs,lefts=0):
    g.cue('draw' if downs==6 else 'draw2'); menu('draw',16); g.settle(hold=1.5); g.hold(1.0); g.click(320,134,after=1.0)
    g.settle(hold=1.5)
    if downs==6: g.cue('eye')
    g.mv(50,23)
    for i in range(downs): g.click(after=.55)
    if lefts:
        g.mv(73,23)
        for i in range(lefts): g.click(after=.6)
    g.hold(.6)
def render(cue):
    g.click(165,23,after=.1); g.cue(cue); g.mv(600,235,.6)
    last=g.grab(); t0=time.time(); tc=t0
    while time.time()-tc<45 and time.time()-t0<900:
        time.sleep(.1); cur=g.grab()
        if not (cur==last).all():
            g.emit(cur,time.time()-tc,'render'); last=cur; tc=time.time()
    print('render took',round(tc-t0),'s',flush=True)
    g.hold(.5)
def draw1():
    look(6); render('render')
def reveal():
    g.cue('reveal'); g.hold(.8); g.mv(322,170,.8); g.hold(.5); g.mv(170,160,.8); g.hold(.4); g.mv(276,110,.7); g.hold(.3); g.mv(362,110,.6); g.hold(.6)
    g.cue('problem'); g.mv(64,50,1.1); g.hold(1.0); g.mv(110,30,.8); g.hold(1.0)
def reopen():
    g.cue('reopen'); g.hold(.6); menu('project',36); g.settle(hold=2.5); g.hold(.5)
    g.click(200,114); g.typ('Drawings:'); g.key('Return',.8); g.settle(hold=2.5); g.hold(.8)
    g.click(60,38,after=.6); g.click(67,142,after=.3); g.settle(hold=3,limit=15); g.hold(1.0)
def select():
    g.cue('select'); menu('project',66); g.settle(hold=1.5); g.click(96,56,after=.8)
def whatis():
    g.cue('whatis'); menu('project',56); g.settle(hold=1.5); g.hold(1.2)
def whatis_ok(x,y):
    g.click(x,y,after=.4)
def delete():
    g.cue('delete'); menu('project',76); g.settle(hold=1.5); g.hold(.8)
def small():
    g.cue('small'); choose('tree','smdec'); put([(96,56)]); g.hold(.6)
def resave():
    g.cue('resave'); menu('project',46,(122,56)); g.settle(hold=2); g.hold(1.0); g.click(67,142,after=.3); g.settle(hold=2); g.hold(.6)
def draw2():
    look(5,2); render('render2')
def reveal2():
    g.cue('reveal2'); g.mv(285,140,.9); g.hold(.4); g.mv(343,115,.6); g.hold(.4); g.mv(150,95,.9); g.hold(.8)
    g.cue('hero'); g.mv(639,255,1.0); g.hold(2.0)
def press(x,y):
    g.click(x,y,after=.5); g.settle(hold=1.5); g.hold(.5)
def iffask():
    g.cue('iff'); menu('project',16); g.settle(hold=1.5); g.hold(.6); g.click(200,127)
    for i in range(3): g.key('BackSpace',.15)
    g.typ('iff',.2); g.hold(1.0)
def iffok():
    g.click(67,142,after=.3); g.settle(hold=3,limit=20); g.hold(.8); g.mv(639,255,.9); g.hold(.5)
ALL={k:v for k,v in globals().items() if callable(v)}
if __name__=='__main__':
    a=sys.argv[1:]
    pf=g.W+'/pos.json'
    try: g.POS[:]=json.load(open(pf))
    except Exception: pass
    if a[0]=='--rec': g.rec(a[1]); a=a[2:]
    for s in a:
        t=time.time(); n=len(g.EV); name,_,arg=s.partition(':'); ALL[name](*[int(v) for v in arg.split(',') if v]); g.dump(); print(s,round(time.time()-t),'s',len(g.EV)-n,'frames',flush=True)
        g.view(name,g.settle(hold=.4)); json.dump(g.POS,open(pf,'w'))
