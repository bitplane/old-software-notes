"""Recorder: does each step in the running program, keeps a still after it, and logs what the pointer did."""
import json, re, time, os
from PIL import ImageGrab, ImageChops, Image
from drv import *
N=os.environ.get('SHOP','.')+'/programs/anim8or/new/notes/'
TITLES={'object':dict(File=15,Edit=46,Mode=82,Object=126,Options=175,View=219,Build=256,Settings=303),
        'figure':dict(File=15,Edit=46,Mode=82,Figure=126,Options=175,View=219,Build=256,Settings=303),
        'sequence':dict(File=15,Edit=46,Mode=82,Sequence=133,Options=193,View=239,Settings=283),
        'scene':dict(File=15,Edit=46,Mode=82,Scene=124,Options=171,View=215,Build=255,Render=299,Settings=354)}
def holes(im):   # black patches where a menu or a dialog has just gone and the toolbar isn't painted yet
    return sum(sum(1 for p in im.crop(b).convert('L').resize((40,40)).get_flattened_data() if p<4)>160 for b in ((0,50,66,350),(0,350,66,700),(60,50,360,74),(360,50,1270,74)))>0
class Rec:
    def __init__(s,sec): s.sec=sec; s.ev=[]; s.n=0; s.last=None; s.kind='object'
    def grab(s): return ImageGrab.grab(xdisplay=':348').convert('RGB')
    def still(s,settle=True,quick=False):
        time.sleep(.12 if quick else .35); im=s.grab(); t=time.time()
        while settle and time.time()-t<6:
            time.sleep(.1 if quick else .3); b=s.grab(); d=ImageChops.difference(im,b).getbbox(); im=b
            if (not d or (d[2]-d[0])*(d[3]-d[1])<60) and not holes(im): break
        if s.last is not None and not ImageChops.difference(im,s.last).getbbox(): return
        f=f'{s.sec}-{s.n:04d}.png'; s.n+=1; im.save(f'{J}/take/{f}',compress_level=1); s.last=im; s.ev.append(dict(e='img',f=f))
    def cue(s,name): s.ev.append(dict(e='cue',id=name)); print(name,flush=True)
    def zoom(s,cx,cy,w): s.ev.append(dict(e='zoom',cx=cx,cy=cy,w=w))
    def full(s): s.zoom(640,360,1280)
    def wait(s,t): s.ev.append(dict(e='wait',s=t))
    def sync(s,word): s.ev.append(dict(e='sync',w=word))
    def move(s,x,y): x,y=round(x),round(y); s.ev.append(dict(e='move',x=x,y=y)); move(x,y)
    def click(s,x,y,b=1,quick=False):
        s.move(x,y); xd('mousedown',b); time.sleep(.12); s.ev.append(dict(e='down')); xd('mouseup',b); s.still(quick=quick); s.ev.append(dict(e='up'))
    def dbl(s,x,y):
        s.move(x,y); s.ev+= [dict(e='down'),dict(e='up'),dict(e='down')]; xd('click','--repeat',2,'--delay',110,1); time.sleep(.6); s.still(); s.ev.append(dict(e='up'))
    def drag(s,x1,y1,x2,y2,n=10,b=1):
        s.move(x1,y1); xd('mousedown',b); time.sleep(.25); s.ev.append(dict(e='down'))
        for i in range(1,n+1):
            x,y=round(x1+(x2-x1)*i/n),round(y1+(y2-y1)*i/n); xd('mousemove',x,y); time.sleep(.1); s.ev.append(dict(e='dragto',x=x,y=y)); s.still(quick=True)
        xd('mouseup',b); s.still(); s.ev.append(dict(e='up'))
    def type(s,t,end=False):   # end: the colour fields rewrite themselves at every letter and leave the cursor in front
        for c in t:
            xd('type','--',c)
            if end: time.sleep(.25); xd('key','End')
            s.ev.append(dict(e='key')); s.still(settle=False,quick=True)
    def key(s,*k):
        for q in k: xd('key',q); s.ev.append(dict(e='key'))
        s.still(quick=True)
    def dlg(s):
        for _ in range(20):      # a busy machine opens dialogs late
            d=dl()
            if 'DIALOG' in d: break
            time.sleep(.5)
        s.still(); s.c={int(a):(int(x),int(y)) for a,x,y in re.findall(r"\b[A-Z]+(\d+) '[^']*' @(-?\d+),(-?\d+)",d)}; s.txt=d; return s.c
    def sel(s,i,b=None):    # click into a field and select what is in it
        x,y=s.c[i]; s.move(x+12,y); xd('mousedown',1); time.sleep(.1); xd('mouseup',1); s.ev+=[dict(e='down'),dict(e='up')]; xd('key','End'); xd('key','shift+Home'); s.still(quick=True)
    def fields(s,i,*vals,end=False):  # first field by mouse, the next ones with Tab
        s.sel(i)
        for k,v in enumerate(vals):
            if k:
                s.key('Tab')
                if end: xd('key','End'); xd('key','shift+Home'); s.still(quick=True)
            s.type(v,end)
        if end: s.key('Tab'); s.still()    # a colour takes effect only when the field loses the cursor
    def press(s,i): s.click(*s.c[i])
    def menu(s,title,label,sub=None):
        x=TITLES[s.kind][title]; y=57; rows=[]; on=False
        for l in open(N+f'menu-{s.kind}.txt'):
            if not l.startswith(' '): on=l.replace('&','').split(' >')[0].strip()==title; continue
            if on and re.match(r'  \S',l): rows.append(l.strip().replace('&',''))
        for r in rows:
            if r.startswith('---'): y+=9; continue
            if r.startswith(label): break
            y+=17
        else: raise SystemExit('no menu item '+label)
        s.click(x,37); s.move(x+28,y); s.still(quick=True); xd('mousedown',1); time.sleep(.1); xd('mouseup',1); s.ev.append(dict(e='down')); time.sleep(.7); s.still(); s.ev.append(dict(e='up'))
    def save(s): json.dump(s.ev,open(f'{J}/take/{s.sec}.json','w')); print(s.sec,len(s.ev),'events',s.n,'stills',flush=True)
