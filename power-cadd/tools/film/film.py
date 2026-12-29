#!/usr/bin/env python3
# Inside the box, with CAD freshly started (procad dwgini) on :293. Draws the wheel, one cue per line of
# narration, and takes a still for every film frame of pointer travel, so host load can't make it stutter.
# Writes ../take/frames/*.png and ../take/take.json for edit.py.
import subprocess, time, os, json, hashlib, shutil, math
from PIL import ImageGrab
W='~/work/power-cadd'; T=W+'/take'; os.environ['DISPLAY']=':293'
shutil.rmtree('~/work/power-cadd/take',ignore_errors=True); os.makedirs(T+'/frames')
def x(*a): return subprocess.run(['xdotool',*map(str,a)],capture_output=True,text=True,timeout=20,check=True).stdout
win=x('search','--onlyvisible','--name','DOSBox').split()[-1]
g=dict(l.split('=') for l in x('getwindowgeometry','--shell',win).split())
OX,OY=int(g['X']),int(g['Y']); assert int(g['WIDTH'])==640 and int(g['HEIGHT'])==480, g

FULL=(0,0,640,480)
frames=[]; cues=[]; seen={}; mx,my=600,420
def grab():
    im=ImageGrab.grab(bbox=(OX,OY,OX+640,OY+480),xdisplay=':293')
    h=hashlib.md5(im.tobytes()).hexdigest()
    if h not in seen:
        seen[h]=len(seen); im.save(f'{T}/frames/{seen[h]}.png')
    return seen[h]
def add(n=1,click=0,img=None):
    i=grab() if img is None else img
    for k in range(n): frames.append([i,round(mx,1),round(my,1),click if k==0 else 0])
def watch(sec):                      # what the program does by itself, in real time
    t0=time.time(); n=0
    while time.time()-t0<sec:
        add(); n+=1
        time.sleep(max(0,t0+n/30-time.time()))
def beat(): cues[-1]['beats'].append(len(frames))
def move(px,py):
    global mx,my
    d=math.hypot(px-mx,py-my)
    if d<1: return
    beat()
    n=max(8,int(30*(0.22+d/650))); ax,ay=mx,my
    for k in range(1,n+1):
        s=k/n; s=s*s*(3-2*s)
        mx,my=ax+(px-ax)*s, ay+(py-ay)*s
        x('mousemove',OX+round(mx),OY+round(my)); time.sleep(.022); add()
def click(px,py,after=.45):
    move(px,py); add(5)
    x('mousedown',1); add(1,click=1); time.sleep(.12); add(2); x('mouseup',1)
    watch(after)
def key(k,after=.35):
    x('key',k); watch(after)
def typ(text,per=.13,enter=True):
    beat(); add(4)
    for ch in text:
        x('type','--delay','0','--',ch); time.sleep(per); add(4)
    add(8)
    if enter: key('Return',.4)
def point(*pts):                     # enter coordinates the way the program takes them
    for p in pts: typ(p)
def view(r): cues[-1]['views'].append([len(frames),list(r)])
def cue(name,v=FULL):
    cues.append(dict(id=name,start=len(frames),beats=[],views=[]))
    view(v); add(15)
HEAD=(545,7)
def back(): click(*HEAD)

x('mousemove',OX+mx,OY+my); time.sleep(.5)
TOP=(102,44,336,189); HUB=(128,128,288,162); VAL=(160,108,480,270); RIGHT=(160,0,480,270)

cue('screen'); 
for p in ((542,11),(548,81),(550,150),(553,311)): move(*p); add(12)
cue('size',RIGHT)
click(545,46); click(545,15); typ('18'); watch(.5); back()
cue('circ',RIGHT)
click(548,34); click(630,163)
cue('rim',VAL)
point('0x0y','4.75x0y'); watch(.8)
cue('hub',VAL)
point('0x0y','1.75x0y'); watch(.5)
cue('colour',RIGHT)
click(533,163)
for i in range(4): click(533,154,.2)
cue('line1')
back(); click(542,11); point('.625x1y','.625x5.5y')
cue('line2')
point('-.625x1y','-.625x5.5y')
cue('trim')
click(545,56); view(TOP); click(193,117); add(20); click(244,85); add(10); click(281,85)
cue('trim2',TOP)
view(FULL); click(545,56); view(HUB); click(237,192); click(244,204); click(281,204)
cue('six')
move(262,120); add(10); move(330,190)
cue('rot')
back(); click(545,81); click(545,20); click(244,140); add(15); click(545,86); point('0x0y'); typ('-60'); watch(1)
cue('hole',TOP)
move(283,130); move(284,188); move(296,198); move(368,155); move(283,102); move(320,150)
cue('clean')
back(); click(545,161); click(124,236); add(8); click(262,287); add(8); click(244,140)
cue('arc1',VAL)
back(); click(548,34); click(545,20); click(545,95); typ('4.75'); point('3.765x2.896y','.625x4.709y'); view(TOP); watch(1.2)
cue('arc2',VAL)
typ('1.75'); point('1.103x1.359y','.625x1.635y'); view(TOP); watch(1)
cue('comb')
back(); click(548,104); click(545,86); view(TOP); click(281,130); add(6); click(333,175); add(6); click(332,117); add(6); click(288,193)
cue('comb2')
click(545,11,1.2); view(TOP); watch(.8)
cue('crot')
back(); click(545,81); click(545,20); click(281,130); click(545,86); point('0x0y'); typ('60'); watch(1)
cue('count')
click(545,95); typ('4'); watch(1.5)
cue('wow')
move(470,440); watch(1)
cue('desel',RIGHT)
back(); view((262,120,384,216)); move(390,215); add(25); view(RIGHT); click(545,92); click(545,95,.8); view((160,100,480,270)); watch(1.2)
cue('outer')
back(); click(548,34); click(545,11); click(545,86)
for i in range(4): click(630,154,.2)
point('0x0y','6x0y'); watch(.6)
cue('knob',TOP)
point('0x5.375y','.25x5.375y'); watch(.8)
cue('stem')
back(); click(548,23); click(545,20); view(VAL); point('0x0y','.375x.375y'); view(HUB); watch(1)
cue('sect',RIGHT)
back(); click(548,150)
for i in range(6): click(533,154,.2)
cue('picks')
for p in ((93,200),(372,153),(152,153),(134,184),(152,319),(372,319),(390,184),(262,225),(255,80)): click(*p,after=.3)
cue('fill',RIGHT)
click(545,84); typ('45'); click(545,92); typ('.2'); view(FULL); click(545,70,.1); watch(4)
cue('keep')
move(262,150); add(15); move(332,150); add(20); move(190,236); add(20); move(262,390); add(10)
cue('real',RIGHT)
back(); click(545,138); click(545,45,.8); click(630,154)
cue('dim')
back(); click(548,127); click(545,19); point('-6x0y','6x0y'); view(RIGHT); click(545,111); typ('.5'); click(545,119); typ('.3'); click(545,86); view(FULL); click(262,448); click(545,157,.8); view((102,300,320,180)); watch(1.6)
cue('radial')
click(545,43); click(401,236); add(10); click(545,99); click(357,236); click(545,157,.8); view((230,150,288,162)); watch(1.4)
cue('sq')
click(545,51); click(251,226); typ('3/4 SQ.',.15); click(545,99); click(60,75); click(545,157,.6)
cue('half')
click(255,80); typ('1/2 HOLE',.15); click(545,99); click(430,70); click(545,157,.6)
cue('spoke')
click(187,281); typ('SPOKES 1 1/4',.15); click(545,99); click(95,420); click(545,157,.6)
cue('reload')
back(); click(545,46); click(545,77,.1); watch(3.5)
cue('title')
back(); click(545,138); click(545,86); typ('.5'); 
for i in range(4): click(630,154,.2)
view((0,0,528,297)); click(82,33); typ('HEADGATE WHEEL  1/2 IN. PLATE',.22); watch(.6); key('Escape',1.5)
cue('save')
view(FULL); click(545,311); click(545,53,1.5); view((0,0,400,225)); click(45,26); typ('HGWHEEL.DWG'); typ('1'); typ('A'); typ('Headgate wheel',.12); add(10); view(FULL); click(320,413,2)
cue('new')
click(545,11,1.5)
cue('get')
key('Escape',.6); click(545,311); click(545,28,1.5); view((0,0,400,225)); click(43,144); add(15); view(FULL); click(320,413,.2); watch(2.5)
cue('back')
key('Escape',1); move(600,450); watch(1.5)
cue('end')
watch(2)
json.dump(dict(frames=frames,cues=cues),open(T+'/take.json','w'))
print(len(frames),'frames',len(seen),'stills', round(len(frames)/30,1),'s')
