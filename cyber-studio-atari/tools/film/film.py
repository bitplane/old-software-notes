#!/usr/bin/env python3
"""film.py rehearse|record [FROM [TO]]   - drives CAD-3D through the stool film; logs AVI frame numbers per script line."""
import os,sys,time,subprocess,json,struct,wave
H=os.path.dirname(os.path.abspath(__file__)); W=os.path.dirname(H)
os.environ.setdefault('SPEED','1.15' if sys.argv[1]=='record' else '2.2')
sys.path.insert(0,H)
import drive as d
os.environ['DISPLAY']=':305'
rec=sys.argv[1]=='record'
def m(x,y,w=0): d.move(x,y); time.sleep(w)
def c(x,y,w=.35): d.move(x,y); time.sleep(.12); d.press(); time.sleep(w)
def grab(x,y,w,h):
    d.shot(f'chk,{x},{y},{w},{h}'); from PIL import Image; return Image.open(W+'/shots/chk.png').convert('RGB').tobytes()
def menu(x,ix,iy,w=1.2):
    for t in range(4):
        m(x,44,.3); before=grab(x-20,22,50,24); m(x,8,1.1)
        if grab(x-20,22,50,24)!=before: break
        print('menu retry',x,flush=True)
    c(ix,iy,w)
def k(n,w=.3): d.key(n); time.sleep(w)
def typ(t):
    for ch in t: d.typ(ch); time.sleep(.13)
    time.sleep(.3)
def drag(a,b,w=2.5):
    m(*a,.2); d.btn(1,1); time.sleep(.7); d.move(*b); time.sleep(.6); d.btn(1,0); time.sleep(w)
def shiftdrag(a,b):
    for t in range(3):
        m(*a,.2); before=grab(215,180,150,60); d.raw('Shift_L',1); time.sleep(.3); d.btn(1,1); time.sleep(.8); d.move(*b); time.sleep(.8); d.btn(1,0); time.sleep(.8); d.raw('Shift_L',0); time.sleep(1.5)
        if grab(215,180,150,60)!=before: return
        print('copy retry',flush=True)
    sys.exit('no copy')
def select(*names):
    menu(269,264,30,1.6); c(359,298,.6)
    for n in names: c({'SEAT':48,'LEG':135,'LEG2':207,'LEG3':279}[n],122,.45)
    c(280,330,3)
def selectall(): menu(269,264,30,1.6); c(280,298,.6); c(280,330,3)
def spin(points,name,shadey,pause=0):
    for p in points: c(*p,.3)
    time.sleep(pause)
    menu(147,147,93,2.0); c(323,shadey,.5); typ(name); c(275,369,5)
def knob():
    """screen x of the rotation slider knob's left edge: 0 deg 302, 20 deg 310, 120 deg 349"""
    from PIL import Image
    d.shot('knob,250,249,140,1'); im=Image.open(W+'/shots/knob.png').convert('RGB')
    for i in range(140):
        if sum(im.getpixel((i,0)))<300: return 250+i
    return 0
def turn(deg,target=None):
    """clicks the slider until the box reads deg (20 or 120); clicks can repeat, so it looks after each one"""
    target=target or {20:310,120:349}[deg]
    c(128,175,1.8)
    for t in range(30):
        x=knob()
        if abs(x-target)<=1: break
        m(380 if x<target else 258,249); time.sleep(.1); d.press(t=.04); time.sleep(.3)
    else: sys.exit('turn did not reach %d'%deg)
    time.sleep(.9); turn.n+=1; d.shot('turn%d'%turn.n); c(275,313,4)
turn.n=0

# ---- the lines ----
def s_open(): m(300,200,.5); m(330,180)
def s_name(): m(120,160,.6); m(300,120)
def s_windows():
    c(303,35,1.2); c(518,35,1.8); c(303,222,1.8); c(520,222,1.8)
def s_yellow():
    menu(143,168,30,2); c(127,210,1); c(320,273,4)
def s_seat1():
    c(85,230,2.5); spin_pts=[(306,100),(438,100),(450,110),(450,136),(306,136)]
    for p in spin_pts: c(*p,.55)
def s_seat2(): menu(147,147,93,2.2); c(323,112,.8); typ('SEAT'); c(275,369,6)
def s_leg1():
    c(85,230,2); menu(210,220,30,1.5)
    for p in [(306,128),(324,128),(318,360),(306,360)]: c(*p,.55)
def s_leg2(): menu(147,147,93,2.0); c(323,128,.6); typ('LEG'); c(275,369,6)
def s_unsel():
    c(518,35,2.5); c(520,222,2.5); select('LEG')
def s_tilt1():
    c(128,125,.7); c(128,125,1.4); c(553,302,1.5)
def s_tilt2(): turn(20)
def s_slide():
    c(128,125,1); c(28,125,1.2); drag((552,322),(528,322),3)
def s_copy():
    c(518,35,2); shiftdrag((529,131),(569,131)); typ('LEG2'); c(272,225,3.5); drag((569,131),(529,131),3)
def s_turn(): select('LEG2'); turn(120)
def s_third():
    shiftdrag((565,112),(605,112)); typ('LEG3'); c(272,225,3.5); drag((605,112),(565,112),3); select('LEG3'); turn(120)
def s_all(): selectall(); c(303,35,1.5); c(520,222,2.5); c(518,35,2.5)

def rbutton(w=3): d.btn(3,1); time.sleep(.9); d.btn(3,0); time.sleep(w)
def tape(a,b):
    c(180,328,2.5); m(*a,.5); d.btn(1,1); time.sleep(1.2); d.move(*b); time.sleep(1.2); d.btn(1,0); time.sleep(1.5)
def s_scale(): c(74,328,2.5); c(321,273,1.2); c(276,305,5)
def s_full(): c(518,35,2.5); k('BackSpace',5)
def s_tape1(): tape(*TAPE1)
def s_tape2(): rbutton(2.5); tape(*TAPE2)
def s_verdict():
    rbutton(2.5)
    for p in VERDICT: m(*p,.8)
# the camera, fill and Super View takes (lines v, w, y) are in finale.py
def s_lamp(): c(27,328,3); d.shot('lamp')
def s_save():
    m(87,44,.3); m(87,8,1); d.shot('filemenu'); c(*SAVEALL,3); typ('STOOL.3D2'); d.shot('filebox'); k('Return',6)
def s_hold(): time.sleep(2)
TAPE1=((383,228),(476,280)); TAPE2=((445,228),(429,254)); VERDICT=[(388,228),(430,254),(383,228),(445,228)]; SAVEALL=(115,62)

def frames():
    """count video frames written to the AVI so far"""
    st=frames.st
    try:
        with open(W+'/run/take.avi','rb') as f:
            if st['off'] is None:
                head=f.read(1<<16); i=head.find(b'movi')
                if i<0: return 0
                st['off']=i+4
            f.seek(0,2); size=f.tell()
            while st['off']+8<=size:
                f.seek(st['off']); h=f.read(8); n=struct.unpack('<I',h[4:])[0]
                if h[:4]==b'LIST': st['off']+=12; continue
                if h[:4]==b'RIFF': st['off']+=12; continue
                if n==0 or st['off']+8+n>size or h[:4] not in (b'00dc',b'00db',b'01wb'): break
                if h[:4][2:] in (b'dc',b'db'): st['n']+=1
                st['off']+=8+n
    except FileNotFoundError: pass
    return st['n']
frames.st={'off':None,'n':0}
