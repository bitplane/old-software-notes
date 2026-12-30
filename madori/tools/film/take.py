#!/usr/bin/env python3
"""Work the live program cue by cue, one still per pointer step, logged for the edit.
usage: take.py RUN [first [last]]   (frames go to takes/RUN)"""
import sys, os, json, time, math, hashlib, wave, subprocess
sys.path.insert(0, __file__.rsplit('/',1)[0])
from x import *
from PIL import Image
FPS=30
RUN=W+'/takes/'+sys.argv[1]; os.makedirs(RUN+'/img',exist_ok=True); os.makedirs(RUN+'/still',exist_ok=True)
POS=[400,330]; DOWN=False
cue=None; known={}
def grab():
    for k in range(3):
        try: im=ImageGrab.grab(xdisplay=D).crop((0,0,667,533)).convert('RGB'); break
        except OSError: time.sleep(1)
    h=hashlib.md5(im.tobytes()).hexdigest()
    if h not in known:
        known[h]=h[:16]; im.save(f'{RUN}/img/{h[:16]}.png',compress_level=1)
    return known[h]
def settle(first=.15,quiet=.25,limit=6):
    time.sleep(first); a=grab(); t0=last=time.time()
    while time.time()-t0<limit:
        time.sleep(.08); b=grab()
        if b!=a: a=b; last=time.time()
        elif time.time()-last>=quiet: break
    return a
def add(img,n=1):
    cue['frames'] += [[img,POS[0],POS[1],int(DOWN)]]*n
def now(): return len(cue['frames'])/FPS
def hold(s): add(settle(.05,.1,2), max(1,round(s*FPS)))
def at(s):
    n=round(s*FPS)-len(cue['frames'])
    if n>0: hold(n/FPS)
def move(x,y,dur=None,live=False):
    x0,y0=POS; d=math.hypot(x-x0,y-y0)
    if d<1: return
    if dur is None: dur=min(1.1,.35+d/420)
    n=max(4,round(dur*FPS)); step=1
    img=grab() if not cue['frames'] else cue['frames'][-1][0]
    for i in range(1,n+1):
        t=i/n; e=t*t*(3-2*t)
        POS[0]=round(x0+(x-x0)*e); POS[1]=round(y0+(y-y0)*e - math.sin(math.pi*e)*min(12,d*.03))
        xd('mousemove',POS[0],POS[1])
        if live:
            time.sleep(.07); img=settle(.02,.08,1.5)
        elif i%3==0 or i==n:
            time.sleep(.03); img=grab()
        add(img)
    add(settle(.1,.15,3),2)
def click(x=None,y=None,button=1,wait=None,gone=None,after=.35,dur=None,live=False):
    global DOWN
    if x is not None: move(x,y,dur,live)
    hold(.12)
    DOWN=True; xd('mousedown',button); add(settle(.12,.12,2),4)
    xd('mouseup',button); DOWN=False
    for i in range(120):
        if wait and not vis(wait): time.sleep(.5); continue
        if gone and vis(gone): time.sleep(.5); continue
        break
    else: print('TIMEOUT',cue['id'],wait,gone,flush=True); save(); sys.exit(2)
    img=settle(.6 if (wait or gone) else .25,.5 if (wait or gone) else .25,12)
    add(img,max(1,round(after*FPS)))
def zoom(name,t=0.7): cue['zoom'].append([len(cue['frames']),name,round(t*FPS)])
def key(*k):
    xd('key','--delay','150',*k)
def typ(s,cps=9):
    for ch in s:
        xd('type','--delay','30',ch); add(settle(.06,.08,1.5),round(FPS/cps))
def clearfield(x,y):
    click(x,y,after=.2); key('End'); key('shift+Home'); key('BackSpace'); add(settle(),6)
def notice():
    if vis('お知らせ'): click(129,250,after=.5); return True
    return False
GREEN=(216,61); NOTE=(266,409)
def opensel(v='sel'):
    zoom('work'); move(*GREEN); zoom(v,.6); click(wait='セレクタ',after=.5)
def choose(cat,i,rot=None,label=None,scroll=0):
    click(*CAT[cat],after=.45)
    for k in range(scroll): click(505,376,after=.05,dur=.25)
    click(*item(i-scroll),after=.6)
    if rot: click(*ROT[rot],after=.6)
    if label is not None:
        clearfield(*NOTE); typ(label); hold(.4)
def decide(): click(*OK,gone='セレクタ',after=.25)
def place(pos,v='work',dur=1.1):
    zoom(v); move(*pos,dur=dur,live=True); hold(.25); click(after=.6)
def part(cat,i,pos,rot=None,label=None,v='work'):
    opensel(); choose(cat,i,rot,label); decide(); place(pos,v)

def speech(i):
    with wave.open(f'{W}/voice/{i}.wav') as v: return v.getnframes()/v.getframerate()

# ---------------- the cues ----------------
def c_intro():
    zoom('full',0); move(380,250,1.0); at(3); move(300,200,1.5)
def c_purpose():
    zoom('full'); move(240,163,1.2); move(400,163,1.0); move(400,283,.9); move(240,283,1.0); move(240,170,.9)
def c_menus():
    zoom('top')
    for t,p in [(1.3,(38,41)),(2.6,(98,41)),(3.4,(162,41)),(5.0,(239,41)),(6.0,(305,41)),(6.8,(360,41))]:
        move(*p,dur=.45); at(t)
def c_toolbar():
    zoom('top')
    for t,p in [(1.3,24),(2.0,48),(2.7,73),(3.4,104),(4.0,128),(4.6,160),(5.3,192)]:
        move(p,61,.4); at(t)
    move(216,61,.5)
def c_catalog():
    zoom('sel'); click(216,61,wait='セレクタ',after=.6); zoom('cats')
    for t,n in [(2.0,'genkan'),(2.9,'wa'),(3.9,'yo'),(4.7,'roka'),(5.6,'kaidan'),(6.2,'mado'),(6.9,'shuno'),(7.7,'toire'),(8.3,'kitchin'),(9.0,'bath')]:
        move(*CAT[n],dur=.45); at(t)
def c_washitsu():
    zoom('cats'); click(*CAT['wa'],after=.8); zoom('low'); at(3.2); click(*item(2),after=1)
def c_rotate():
    zoom('low'); at(.5); click(*ROT['right'],after=1.2); click(*ROT['down'],after=.7); click(*ROT['right'],after=.6)
def c_label():
    zoom('low'); move(*NOTE,dur=.8); at(2.6); clearfield(*NOTE); at(4.6); typ('Ma',5)
def c_decide():
    zoom('low'); move(*OK); at(1.6); decide(); zoom('work'); move(300,200,1.0,True); move(340,240,1.0,True); move(290,215,.9,True)
def c_place():
    move(320,223,1.2,True); hold(.3); click(after=.9); zoom('count'); move(75,100,1.2)
def c_hall1():
    opensel(); choose('roka',2,'right',''); decide(); place((240,203))
    opensel(); click(*item(2),after=.4); click(*ROT['right'],after=.3); clearfield(*NOTE); decide(); place((320,203))
def c_hall2():
    zoom('house'); move(320,213,.8); move(320,223,.5); at(2.2); move(400,223,1.0); move(400,203,.5); move(240,203,1.3)
def c_toilet():
    part('toire',0,(240,163),None,'WC')
def c_movepick():
    zoom('house'); move(256,174,.8); at(2.6); click(after=.5); move(262,180,.6,True); move(250,168,.5,True)
def c_moveset():
    zoom('house'); move(360,163,1.6,True); hold(.3); click(after=.6); move(372,213,.8); at(3.2); move(372,190,.7)
def c_bath():
    part('bath',5,(300,163),None,'Tub')
def c_kitchen():
    part('kitchin',4,(240,163),'down','')
def c_closet():
    part('shuno',0,(360,183),None,'')
def c_sitting():
    part('yo',1,(260,223),None,'Den')
def c_entry():
    part('genkan',0,(240,243),'down','')
def c_shoes():
    part('shuno',1,(240,223),None,'')
def c_door():
    zoom('work'); move(352,262,.8); click(after=.5); move(470,250,1.0,True); click(after=.6)
    part('mado',4,(380,223),'down')
    zoom('work'); move(500,275,.7); click(after=.5); move(320,223,1.3,True); hold(.3); click(after=.6)
def c_bay():
    part('mado',2,(400,243),'right')
def c_windows():
    part('mado',0,(280,283),'down'); part('mado',0,(260,143),'up')
def c_terrace():
    part('sonota',1,(340,283),'right','Porch')
def c_photo():
    opensel(); click(*CAT['photo'],after=.5); click(505,376,after=.6); click(*item(2),after=1.2); decide(); zoom('photo'); move(450,183,1.3,True); hold(.3); click(after=1.0); move(585,330,.9)
def c_unphoto():
    zoom('photo'); at(1.4); click(470,210,after=.6); move(480,220,.6,True); click(button=3,after=1.0); zoom('house',1.0)
def c_hide():
    zoom('set'); click(239,41,wait='各種設定',after=1.0); click(237,125,after=.8); click(230,253,gone='各種設定',after=.6); zoom('house',.9); move(420,300,1.0)
def c_units():
    zoom('set'); click(239,41,wait='各種設定',after=.6); at(2.6); click(239,198,after=1.2); at(5.2); click(271,216,after=.8); click(230,253,gone='各種設定',after=.6); zoom('count'); move(80,100,1.0)
def c_ken():
    zoom('set'); click(239,41,wait='各種設定',after=.6); move(175,178,.8); at(4.5); move(230,253,.8); at(6.6); click(gone='各種設定',after=.5); zoom('count')
def c_show():
    zoom('set'); click(239,41,wait='各種設定',after=.5); click(157,125,after=.6); click(230,253,gone='各種設定',after=.6); zoom('planc',1.0); move(430,290,1.0)
def c_save():
    zoom('full'); move(73,61,.9); zoom('save'); click(after=2.0)
    notice()
    clearfield(213,131); typ('C:\\MA.MDW',10); at(6.0); click(250,292,after=.3); typ("Ma's house out back",12); hold(.5); click(262,320,after=1.5)
def c_notice():
    zoom('notice'); move(200,235,.8); at(5.6)
    if not notice(): print('NO NOTICE after save',flush=True)
    zoom('full',1.0)
def c_new():
    zoom('top'); move(24,61); at(1.0); click(wait='間取り図破棄',after=1.2); zoom('mid'); click(146,159,gone='間取り図破棄',after=1.0); zoom('full',.8); move(300,250,.8)
def c_open():
    zoom('save'); move(48,61,.9); click(wait='お知らせ',after=1.2); zoom('notice'); click(129,250,after=1.0); zoom('save'); move(150,132,.9); at(3.0); click(after=1.5)
    click(262,312,after=.5)
    for i in range(150):
        if ImageGrab.grab(xdisplay=D).getpixel((390,275))[1]>150 or vis('お知らせ'): break
        time.sleep(1)
    add(settle(.5,1.0,30),20); notice(); add(settle(.5,1.0,30),10); zoom('full',1.0); move(330,330,1.0)
def c_end():
    zoom('planc',1.5); move(330,320,1.0); at(2); move(270,183,1.2); at(3.5); move(360,253,1.4); at(6); move(372,183,1.0); at(8); move(450,300,1.2)
def c_hook():
    zoom('planc',0); move(420,310,1.0); move(360,250,1.6); at(5); move(300,260,1.5)
NEWYES=None
ORDER='intro purpose menus toolbar catalog washitsu rotate label decide place hall1 hall2 toilet movepick moveset bath kitchen closet sitting entry shoes door bay windows terrace photo unphoto hide units ken show save notice new open end hook'.split()
logf=RUN+'/log.json'
log=json.load(open(logf)) if os.path.exists(logf) else {}
def save():
    log[cue['id']]=cue; json.dump(log,open(logf,'w'))
if __name__=='__main__':
    a=ORDER.index(sys.argv[2]) if len(sys.argv)>2 else 0
    b=ORDER.index(sys.argv[3]) if len(sys.argv)>3 else len(ORDER)-1
    if os.path.exists(RUN+'/pos.json'): POS[:]=json.load(open(RUN+'/pos.json'))
    xd('mousemove',*POS)
    for name in ORDER[a:b+1]:
        cue={'id':name,'frames':[],'zoom':[]}
        globals()['c_'+name]()
        acted=now(); sp=speech(name) if os.path.exists(f'{W}/voice/{name}.wav') else acted
        at(sp+1.0); hold(.1)
        save(); json.dump(POS,open(RUN+'/pos.json','w'))
        shot('_s'); Image.open(W+'/shots/_s.png').crop((0,0,667,533)).save(f'{RUN}/still/{ORDER.index(name):02d}_{name}.png')
        print(f'{name} speech {sp:.1f} acted {acted:.1f} total {now():.1f}',flush=True)
