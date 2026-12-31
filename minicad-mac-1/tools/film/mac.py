# Inside the box: drive the 640x480 Mac screen (Mac coordinates) and, if asked, record it.
import os, subprocess, time, math, threading, hashlib, json
from PIL import ImageGrab, Image
W=os.environ['WORK']; D=':397'; os.environ['DISPLAY']=D
def x(*a): return subprocess.run(['xdotool',*map(str,a)],capture_output=True,text=True,timeout=20).stdout
_tree=subprocess.run(['xwininfo','-root','-tree'],capture_output=True,text=True,timeout=20).stdout
_l=[l for l in _tree.splitlines() if '"Basilisk II"' in l][-1].split()
WIN=_l[0]; OX,OY=map(int,_l[-1].split('+')[1:3])
x('windowactivate',WIN)
pos=[320,240]; clicks=[]; cues=[]
def grab(): return ImageGrab.grab(bbox=(OX,OY,OX+640,OY+480),xdisplay=D).convert('RGB')
def shot(name): grab().save(f'{W}/shots/{name}.png')
def sleep(s): time.sleep(s)
def put(px,py): x('mousemove',OX+round(px),OY+round(py))
def move(px,py,dur=None):
    ax,ay=pos; d=math.hypot(px-ax,py-ay)
    if d<0.5: put(px,py); return
    dur=dur or 0.18+d/700
    n=max(4,int(dur*40)); t0=time.time()
    for k in range(1,n+1):
        s=k/n; s=s*s*(3-2*s); put(ax+(px-ax)*s, ay+(py-ay)*s)
        time.sleep(max(0,t0+dur*k/n-time.time()))
    pos[:]=[px,py]
def down(): clicks.append((time.time(),pos[0],pos[1])); x('mousedown',1); time.sleep(.22)
def up(): x('mouseup',1); time.sleep(.22)
def click(px,py,after=.3,dur=None): move(px,py,dur); time.sleep(.2); down(); up(); time.sleep(after)
def dbl(px,py,after=.5):
    move(px,py); time.sleep(.2); clicks.append((time.time(),px,py))
    for i in range(2): x('mousedown',1); time.sleep(.07); x('mouseup',1); time.sleep(.07)
    time.sleep(after)
def drag(a,b,dur=None,after=.4):
    move(*a); time.sleep(.25); down(); move(*b,dur=dur or 0.4+math.hypot(b[0]-a[0],b[1]-a[1])/400); time.sleep(.3); up(); time.sleep(after)
def menu(tx,ix,iy,hover=.6,after=.6):
    move(tx,13); time.sleep(.2); down(); move(tx,31,.2); move(ix,iy,.35); time.sleep(hover); up(); time.sleep(after)
def key(k,after=.3): x('key',k); time.sleep(after)
def cmd(k,after=.6): x('keydown','Alt_L'); time.sleep(.2); x('key',k); time.sleep(.15); x('keyup','Alt_L'); time.sleep(after)
def shift(px,py): x('keydown','Shift_L'); time.sleep(.2); click(px,py,.1); x('keyup','Shift_L'); time.sleep(.3)
def typ(t,per=.11):
    for c in t: x('type','--delay','0','--',c); time.sleep(per)
    time.sleep(.3)
class Rec:
    def __init__(self,name):
        self.dir=f'{W}/take/{name}'; os.makedirs(self.dir,exist_ok=True)
        self.frames=[]; self.seen={}; self.stop=False
        self.th=threading.Thread(target=self.run); self.th.start()
    def run(self):
        t=time.time()
        while not self.stop:
            im=grab(); h=hashlib.md5(im.tobytes()).hexdigest()
            if h not in self.seen:
                self.seen[h]=len(self.seen); im.save(f'{self.dir}/{self.seen[h]}.png',compress_level=1)
            self.frames.append((time.time(),self.seen[h]))
            t+=1/30; time.sleep(max(0,t-time.time()))
    def close(self):
        self.stop=True; self.th.join()
        json.dump(dict(frames=self.frames,cues=cues,clicks=clicks),open(f'{self.dir}/take.json','w'))
def cue(n): cues.append((n,time.time())); print(n,flush=True)
