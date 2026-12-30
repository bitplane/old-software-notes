"""atari.py - works the Atari on hidden display :323 and records each shot with Hatari's own AVI recorder.
All waits, pointer moves and key strokes are timed by the frames that arrive in the AVI, so by the Atari's clock, not ours:
a busy computer makes the take slower but not the film."""
import ctypes, json, math, os, struct, time
import importlib.util, sys
W = os.path.expanduser('~/work/cad-professional-atari')
_s = importlib.util.spec_from_file_location('drive', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'drive.py'))
D = importlib.util.module_from_spec(_s); _s.loader.exec_module(D)
FPS = 2342103/32768
def fifo(t):
    with open(W+'/run/cmd.fifo','w') as f: f.write(t+'\n')

class Clip:
    """follows a growing AVI: number of pictures and the size of each (same size = same picture, as PNG)"""
    def __init__(s, path): s.path=path; s.f=None; s.at=0; s.n=0; s.last=0; s.changed=0
    def again(s):
        """read a half-written header: count again from the start"""
        if s.f: s.f.close()
        s.f=None; s.at=0; s.n=0
    def poll(s):
        if s.f is None:
            try: s.f=open(s.path,'rb',buffering=0)
            except FileNotFoundError: return s.n
            s.at=0
        size=os.fstat(s.f.fileno()).st_size
        if not s.at:
            s.f.seek(0); h=s.f.read(32768); i=h.find(b'movi')
            if i<0: s.f.close(); s.f=None; return 0
            s.at=i+4
        while s.at+8<=size:
            s.f.seek(s.at); h=s.f.read(8)
            if len(h)<8: break
            c,l=h[:4],struct.unpack('<I',h[4:])[0]
            if c not in (b'LIST',b'RIFF',b'00dc',b'00db',b'01wb',b'ix00',b'ix01',b'idx1',b'JUNK',bytes(4)): s.again(); break
            if c not in (b"LIST",b"RIFF") and (l==0 or s.at+8+l>size): break
            if c==b'LIST' or c==b'RIFF': s.at+=12; continue
            if c in(b'00dc',b'00db'):
                s.n+=1
                if l!=s.last: s.changed=s.n; s.last=l
            s.at+=8+l
        return s.n
clip=None; log=[]; dead=[60]
def now():
    return clip.poll()/FPS
def until(t, limit=240):
    t0=time.time()
    while now()<t:
        if time.time()-t0>limit: raise SystemExit('the recording stands still')
        time.sleep(.004)
def wait(s): until(now()+s)
def settle(least=.3, quiet=.45, most=14):
    a=now(); wait(least)
    while now()-a<most and (clip.poll()-clip.changed)/FPS<quiet: time.sleep(.01)
def start(name):
    global clip, log
    p=f'{W}/take/{name}.avi'
    if os.path.exists(p): os.remove(p)
    fifo('hatari-option --avi-file '+p); time.sleep(.5); fifo('hatari-shortcut recanim')
    clip=Clip(p); log=[]; t0=time.time(); tries=0
    while clip.poll()<3:
        if time.time()-t0>60: raise SystemExit('no recording '+name)
        time.sleep(.02)
        if time.time()-t0>4*(1+tries): tries+=1; clip.again()
def stop(name):
    n=now(); fifo('hatari-shortcut recanim'); 
    a=-1
    while a!=os.path.getsize(clip.path): a=os.path.getsize(clip.path); time.sleep(1.2)
    json.dump(dict(length=n,log=log), open(f'{W}/take/{name}.json','w'))
def note(kind,*a): log.append([round(now(),3),kind,*a])
def move(x,y,t=None):
    x0,y0=D.pos(); L=math.hypot(x-x0,y-y0)
    if L<1: return
    t=t or .28+.17*math.log2(1+L/20); a=now(); note('move',x,y,round(t,2))
    while True:
        u=min(1,(now()-a)/t); e=u*u*(3-2*u); D.put(x0+(x-x0)*e,y0+(y-y0)*e)
        if u>=1: break
        time.sleep(.008)
    D.save(x,y); wait(.12)
def click(x,y,b=1,t=None):
    move(x,y,t); note('click',x,y,b); D.btn(b,1); wait(.11); D.btn(b,0); wait(.12)
def drag(x1,y1,x2,y2,t=1.3):
    move(x1,y1); note('drag',x1,y1,x2,y2); D.btn(1,1); wait(.35); move(x2,y2,t); wait(.25); D.btn(1,0); wait(.15)
def key(k): D.raw(k,1); wait(.05); D.raw(k,0); wait(.09)
def typ(t):
    note('type',t)
    for c in t:
        k=D.NAMES.get(c,c)
        up=c.isupper() or c in D.SHIFTED
        if c in D.SHIFTED: k=D.SHIFTED[c]; k=D.NAMES.get(k,k)
        k=k.lower() if len(c)==1 and c.isupper() else k
        if up: D.raw('Shift_L',1); wait(.04)
        key(k)
        if up: D.raw('Shift_L',0); wait(.03)
        wait(.06)
def fields(*v):
    """fill the fields of a window from the top, None leaves one"""
    for i,a in enumerate(v):
        if i: key('Down'); wait(.12)
        if a is not None: key('Escape'); wait(.05); typ(str(a)); wait(.2)
def shot(n): D.shot(n)
