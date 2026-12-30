"""Fuse on display 361: press keys, keep every distinct picture each press makes (in the box, python3 -I from outside the old program's sandbox)."""
import subprocess, time, os, json, re, signal
from PIL import Image, ImageGrab
W=os.path.dirname(os.path.abspath(__file__)); D=':361'
SHOP=os.environ.get('OLDCAD','/data/oldcad')   # the workshop, for tools/sandbox
os.environ['DISPLAY']=D
rom=open(W+'/48.rom','rb').read()
FONT={bytes(rom[0x3d00+8*i:0x3d08+8*i]):chr(32+i) for i in range(96)}
BOX=(161,140,481,380)
def grab(): return ImageGrab.grab(bbox=BOX,xdisplay=D).convert('RGB')
def text(im=None):
    px=(im or grab()).load(); rows=[]
    for r in range(24):
        line=''
        for c in range(32):
            cols=[px[32+8*c+x,24+8*r+y] for y in range(8) for x in range(8)]
            bg=max(set(cols),key=cols.count)
            b=bytes(sum((128>>x) for x in range(8) if cols[y*8+x]!=bg) for y in range(8))
            line+=FONT.get(b) or FONT.get(bytes(255-v for v in b)) or '~'
        rows.append(line)
    return rows
def screen(): return '\n'.join('%2d %s'%(i,x) for i,x in enumerate(text()) if x.strip(' ~'))
def xdo(*a): subprocess.run(['xdotool',*a],check=True,timeout=10)
PROCS=[]
def start():
    if subprocess.run(['xdotool','getmouselocation'],capture_output=True).returncode:
        PROCS.append(subprocess.Popen(['Xvfb',D,'-screen','0','640x480x24','-nolisten','tcp'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL,start_new_session=True)); time.sleep(1.5)
        PROCS.append(subprocess.Popen(['openbox'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL,start_new_session=True)); time.sleep(1.5)
    fuse()
FU=[None]
def fuse(tape=None):
    FU[0]=subprocess.Popen(['timeout','1500',SHOP+'/tools/sandbox','--display',D[1:],W,'--','env','SDL_VIDEODRIVER=x11','SDL_AUDIODRIVER=dummy',
        'fuse-sdl','--no-sound','--no-auto-load','--no-statusbar','--machine','48','--rom-48',W+'/48.rom','--tape',tape or W+'/prog.tzx'],
        stdout=open(W+'/fuse.log','w'),stderr=subprocess.STDOUT,start_new_session=True,cwd=W)
    time.sleep(5)
def quit_fuse():
    p=FU[0]
    if not p: return
    if p.poll() is None:
        key('F10',0.2,1.0); key('Return',0.2,2.0)
    if p.poll() is None: os.killpg(p.pid,signal.SIGTERM); time.sleep(1)
    FU[0]=None
def stop():
    quit_fuse()
    for p in reversed(PROCS): os.killpg(p.pid,signal.SIGTERM); p.wait()
def key(k,hold=0.1,after=0.15):
    ks=k.split('+')
    for x in ks: xdo('keydown',x); time.sleep(0.03)
    time.sleep(hold)
    for x in reversed(ks): xdo('keyup',x)
    time.sleep(after)
def load_program():
    key('j',0.15,0.5); key('Control_L+p',0.15,0.4); key('Control_L+p',0.15,0.4)
    if 'LOAD ""' not in screen(): raise SystemExit('no LOAD:\n'+screen())
    key('Return',0.2,13)
def clear_tape():
    for k in ('F1','e','t','c'): key(k,0.15,0.6)
    time.sleep(1)
def write_tape(name):
    key('F6',0.15,1.5); key('Tab',0.15,0.5)
    for ch in name: key({'.':'period','-':'minus'}.get(ch,ch),0.08,0.15)
    key('Return',0.15,2.5)
def open_tape(name):
    key('F7',0.15,1.5); key('Tab',0.15,0.5)
    for ch in name: key({'.':'period','-':'minus'}.get(ch,ch),0.08,0.15)
    key('Return',0.15,2.5)
# ---- recording
class Rec:
    def __init__(s,name):
        s.dir=W+'/takes/'+name; s.name=name; os.makedirs(s.dir,exist_ok=True); s.n=0; s.last=None; s.lines=[]; s.T=time.time()
    def put(s,im):
        b=im.tobytes()
        if b!=s.last: s.last=b; im.save('%s/%05d.png'%(s.dir,s.n),compress_level=1); s.n+=1
        return s.n-1
    def line(s,i):
        s.lines.append(dict(id=i,steps=[])); print('%5.1f %s'%(time.time()-s.T,i),flush=True)
    def step(s,label,keys=None,q=0.3,most=4.0,hold=0.1,pre=None):
        """press keys (or nothing), keep the pictures until the screen has been still for q seconds"""
        fr=[]; first=grab(); fr.append((0,s.put(first)))
        t0=time.time()
        if keys:
            ks=keys.split('+')
            for x in ks: xdo('keydown',x); time.sleep(0.02)
        down=True; last=t0
        while True:
            im=grab(); now=time.time()
            if down and now-t0>=hold:
                if keys:
                    for x in reversed(ks): xdo('keyup',x)
                down=False
            n=s.put(im)
            if n!=fr[-1][1]: fr.append((now-t0,n)); last=now
            if not down and now-last>=q: break
            if now-t0>most: break
            time.sleep(0.008)
        if down and keys:
            for x in reversed(ks): xdo('keyup',x)
        s.lines[-1]['steps'].append(dict(label=label,frames=fr,busy=round(fr[-1][0],3)))
        return len(fr)
    def save(s): json.dump(s.lines,open(s.dir+'/take.json','w'))
