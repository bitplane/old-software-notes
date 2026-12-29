"""Drive VU-3D in Fuse on display 304: keys, screen reading (ROM font), continuous grabbing."""
import subprocess, time, os, threading, sys, re, json
from PIL import Image, ImageGrab
W='~/work/zx-vu-3d'; D=':304'
os.environ['DISPLAY']=D
BOX=(161,140,481,380)
rom=open(W+'/48.rom','rb').read()
FONT={bytes(rom[0x3d00+8*i:0x3d08+8*i]):chr(32+i) for i in range(96)}
def grab(): return ImageGrab.grab(bbox=BOX,xdisplay=D).convert('RGB')
def text(im=None):
    im=im or grab()
    px=im.load(); rows=[]
    for r in range(24):
        line=''
        for c in range(32):
            x0,y0=32+8*c,24+8*r
            cols=[px[x0+x,y0+y] for y in range(8) for x in range(8)]
            bg=max(set(cols),key=cols.count)
            b=bytes(sum((128>>x) for x in range(8) if cols[y*8+x]!=bg) for y in range(8))
            ch=FONT.get(b) or FONT.get(bytes(255-v for v in b)) or '~'
            line+=ch
        rows.append(line)
    return rows
def bottom(): t=text(); return ' | '.join(x.strip() for x in t[19:] if x.strip())
def screen(): return '\n'.join('%2d %s'%(i,x) for i,x in enumerate(text()) if x.strip(' ~'))
def xdo(*a): subprocess.run(['xdotool',*a],check=True,timeout=10)
def key(k,hold=0.12,after=0.15): xdo('keydown',k); time.sleep(hold); xdo('keyup',k); time.sleep(after)
def shot(n): grab().resize((640,480),0).save(W+'/shots/'+n+'.png')
def quit_fuse():
    if os.path.exists(W+'/fuse.pid'):
        subprocess.run('xdotool keydown F10; sleep 0.2; xdotool keyup F10; sleep 1; xdotool keydown Return; sleep 0.2; xdotool keyup Return; sleep 2',shell=True)
        p=int(open(W+'/fuse.pid').read())
        try: os.killpg(p,15)
        except ProcessLookupError: pass
        time.sleep(1)
def waitfor(s,n=60):
    for i in range(n*5):
        if s in screen(): return
        time.sleep(0.2)
    raise SystemExit('waited for %r, screen:\n%s'%(s,screen()))
def start():
    quit_fuse()
    subprocess.run(['bash',W+'/start.sh'],check=True,stdout=subprocess.DEVNULL,timeout=60)
    time.sleep(5)
    for attempt in range(3):
        for i in range(4):
            xdo('keydown','Shift_L'); time.sleep(.1); key('0'); xdo('keyup','Shift_L'); time.sleep(.2)
        key('j',0.2,0.4)
        for k in (1,2):
            xdo('keydown','Control_L'); time.sleep(.12); key('p',.15,.1); xdo('keyup','Control_L'); time.sleep(.3)
        if 'LOAD ""' in screen(): break
    key('Return',0.2); waitfor('Create a new',90)
# ---- recording and drawing
EV=[]; FR=[]; REC=[False]; PAUSE=[False]; T0=time.time()
def now(): return time.time()-T0
def log(kind,val): EV.append((now(),kind,val))
def recorder(dirn):
    os.makedirs(dirn,exist_ok=True); last=None; n=0
    while REC[0]:
        t=now()
        if PAUSE[0]: time.sleep(0.05); continue
        b=grab().tobytes()
        if PAUSE[0]: continue
        if b!=last:
            Image.frombytes('RGB',(320,240),b).save('%s/%05d.png'%(dirn,n),compress_level=1); FR.append((t,n)); n+=1; last=b
        time.sleep(max(0,0.02-(now()-t)))
def rec(name):
    FR.clear(); EV.clear(); REC[0]=True; d=W+'/takes/'+name
    th=threading.Thread(target=recorder,args=(d,),daemon=True); th.start(); return th
def stop(name,th):
    REC[0]=False; th.join(); json.dump(dict(frames=FR,events=EV),open(W+'/takes/%s.json'%name,'w'))
NAMES={'Return':'ENTER','space':'SPACE'}
def press(k,hold=0.12,after=0.25,label=None):
    log('down',label or NAMES.get(k,k.upper())); xdo('keydown',k); time.sleep(hold); xdo('keyup',k); log('up',label or NAMES.get(k,k.upper())); time.sleep(after)
def row23(px):
    line=''
    for c in range(32):
        cols=[px[32+8*c+x,208+y] for y in range(8) for x in range(8)]
        bg=max(set(cols),key=cols.count)
        bb=bytes(sum((128>>x) for x in range(8) if cols[y*8+x]!=bg) for y in range(8))
        line+=FONT.get(bb,'~')
    return line
def pos(wait=True):
    for i in range(100):
        m=re.search(r'X=(\d+) +Y=(\d+)',row23(grab().load()))
        if m: return (int(m[1]),int(m[2]))
        time.sleep(0.02)
    raise SystemExit('no cursor:\n'+screen())
def settle():
    a=pos()
    while True:
        time.sleep(0.2); b=pos()
        if a==b: return b
        a=b
def move(x,y):
    for axis,tgt,neg,posk in ((0,x,'5','8'),(1,y,'6','7')):
        for tries in range(60):
            cur=settle()[axis]; d=tgt-cur
            if d==0: break
            k=posk if d>0 else neg
            if abs(d)>7:
                log('down',k); xdo('keydown',k); t=time.time()
                while time.time()-t<4 and abs(tgt-pos()[axis])>6 and (tgt-pos()[axis])*d>0: time.sleep(0.005)
                xdo('keyup',k); log('up',k)
            else:
                log('down','SHIFT+'+k); xdo('keydown','Shift_L'); time.sleep(.02); xdo('keydown',k); t=time.time()
                while time.time()-t<1.2 and pos()[axis]==cur: time.sleep(0.005)
                xdo('keyup',k); xdo('keyup','Shift_L'); log('up','SHIFT+'+k)
    assert settle()==(x,y),(settle(),x,y)
def poly(pts):
    move(*pts[0]); press('s',after=0.6)
    for p in pts[1:]:
        move(*p); press('l',after=0.6)
    press('e',after=3)
import math
def ngon(r,n=12,cx=120,cy=72): return [(cx+round(r*math.cos(2*math.pi*i/n)),cy+round(r*math.sin(2*math.pi*i/n))) for i in range(n)]
def bar():
    return row23(grab().load())
def tapw(k,label=None,after=0.12,timeout=4.0):
    """hold key until the bottom line changes, then let go: exactly one step"""
    v=bar(); log('down',label or NAMES.get(k,k.upper())); xdo('keydown',k); t=time.time()
    while time.time()-t<timeout and bar()==v: time.sleep(0.004)
    xdo('keyup',k); log('up',label or NAMES.get(k,k.upper())); time.sleep(after)
    if bar()==v: raise SystemExit('key %s did nothing: %r'%(k,v))
def mark(n): log('mark',n); print('%.1f %s | %s'%(now(),n,bar()),flush=True)
def zed(): return int(re.search(r'Z=(\d+)',bar())[1])
def plane(z):
    while zed()<z: tapw('n')
    assert zed()==z,(zed(),z)
def mags(n,expect=None):
    for i in range(n): tapw('m',after=0.35)
    if expect: assert ('MAG= %s0'%expect) in bar(),(bar(),expect)
def magval(): return float(re.search(r'MAG= *([0-9]*\.[0-9]+)',bar())[1])
def magto(m,r0=12):
    """press M (or R) one step at a time until the MAG shown is m"""
    for i in range(60):
        cur=magval()
        if abs(cur-m)<0.05: return
        v=bar(); press('m' if cur<m else 'r',0.05,0.05)
        t=time.time()
        while time.time()-t<3 and bar()==v: time.sleep(0.01)
        time.sleep(0.35)
    raise SystemExit('magto %s: at %s'%(m,cur))
def rot():
    m=re.search(r'ROT (\d+),(\d+)',bar()); return (int(m[1]),int(m[2]))
def wait_still(q=1.5,n=90):
    a=grab().tobytes(); t=time.time(); last=time.time()
    while time.time()-t<n:
        time.sleep(0.05); b=grab().tobytes()
        if b!=a: a=b; last=time.time()
        elif time.time()-last>q: return
def turn(tgt,k,tol=3,label=None):
    for i in range(80):
        if abs(rot()[1]-tgt)<=tol: return
        tapw(k,timeout=20); wait_still(0.6)
    raise SystemExit('turn %s: %s'%(tgt,rot()))
def dmag():
    return float(re.search(r'MAG=(\d+\.\d+)',bar())[1])
def until(k,want,label=None,timeout=25,after=0.5):
    """hold key until the screen shows the wanted text"""
    log('down',label or NAMES.get(k,k.upper())); xdo('keydown',k); t=time.time(); ok=False
    while time.time()-t<timeout:
        if want in screen(): ok=True; break
        time.sleep(0.02)
    xdo('keyup',k); log('up',label or NAMES.get(k,k.upper())); time.sleep(after)
    if not ok: raise SystemExit('key %s: no %r on screen:\n%s'%(k,want,screen()))
