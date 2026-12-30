#!/usr/bin/env python3
"""rig.py - Hatari as a stop-motion stage for Athena II. Everything goes through Hatari's command fifo: the pointer is put one film
picture (1/30 s) further, the rig waits until the Atari has passed some screen refreshes, and then takes the picture straight out
of the Atari's screen memory. A busy computer can't make the film stutter, because only the Atari's own time counts.
rig.py start | stop [all] | CMD...   CMD: m:X,Y  c:X,Y  r:  l:  k:KEY  t:TEXT  w:SEC  s:NAME"""
import json,math,os,signal,struct,subprocess,sys,time
import numpy as np
from PIL import Image
D=os.path.abspath(__file__+'/../../../../../..'); W=os.path.expanduser(os.environ.get('WORK','~/work/athena-ii')); N='346'
R=W+'/run'; FPS=30; FIFO=R+'/cmd.fifo'; MOUSE=0x21f0; VBL=0x462; LOG=0x44e
def start():
    os.makedirs(R,exist_ok=True)
    env=dict(os.environ,ATHENA_DISPLAY=N,ATHENA_WORK=W)
    t=open(D+'/programs/athena-ii/new/notes/tools/start.sh').read().replace('--sound off','--sound off --fast-forward on').replace('$(dirname "$(readlink -f "$0")")/../../../../..',D)
    open(R+'/start.sh','w').write(t); subprocess.run(['bash',R+'/start.sh'],env=env,check=True)
def stop(all_):
    env=dict(os.environ,ATHENA_DISPLAY=N,ATHENA_WORK=W)
    subprocess.run(['bash',D+'/programs/athena-ii/new/notes/tools/stop.sh']+(['all'] if all_ else []),env=env)
SCAN={'Escape':1,'minus':12,'equal':13,'BackSpace':14,'Tab':15,'Return':28,'semicolon':39,'apostrophe':40,'grave':41,'Shift_L':42,
      'backslash':43,'comma':51,'period':52,'slash':53,'Alt_L':56,'space':57,'Home':71,'Up':72,'Left':75,'Right':77,'Down':80,
      'Insert':82,'Delete':83,'bracketleft':26,'bracketright':27,'Undo':97,'Help':98}
for _r,_b in (('1234567890',2),('qwertyuiop',16),('asdfghjkl',30),('zxcvbnm',44)): SCAN.update({c:_b+i for i,c in enumerate(_r)})
SH=dict(zip('~!@#$%^&*()_+{}|:"<>?',"`1234567890-=[]\\;',./"))
NM={' ':'space','-':'minus','=':'equal','.':'period',',':'comma','/':'slash','\\':'backslash',';':'semicolon',"'":'apostrophe'}
class Rig:
    def __init__(s):
        s.n=0; s.imgs=[]; s.seq=[]; s.rec=False; s.presses=[]; s.last=None
        s.base=None; s.mods(0); s.sample()
        s.x,s.y=s.pos
    def send(s,*lines):   # opened afresh each time: Hatari fills its log with complaints while an idle writer holds it
        f=os.open(FIFO,os.O_WRONLY|os.O_NONBLOCK); os.write(f,('\n'.join(lines)+'\n').encode()); os.close(f)
    def dump(s,*parts):
        s.n+=1; fs=[f'{R}/d{s.n%4}{i}.bin' for i in range(len(parts))]
        for f in fs:
            if os.path.exists(f): os.remove(f)
        s.send(*[f'hatari-debug savebin {f} ${a:x} {n}' for f,(a,n) in zip(fs,parts)])
        t=time.time()
        while time.time()-t<30:
            try:
                if all(os.path.getsize(f)==n for f,(a,n) in zip(fs,parts)): return [open(f,'rb').read() for f in fs]
            except OSError: pass
            time.sleep(.001)
        raise RuntimeError('Hatari does not answer')
    def sample(s):
        "low memory (screen address, clock), the mouse and the screen"
        if s.base is None: s.base=struct.unpack('>I',s.dump((0x44e,4))[0])[0]
        lo,m,scr=s.dump((0x44e,24),(MOUSE,4),(s.base,32000)); s.base=struct.unpack('>I',lo[:4])[0]; s.vbl=struct.unpack('>I',lo[20:24])[0]
        s.pos=struct.unpack('>HH',m); s.last=np.frombuffer(scr,np.uint8).reshape(400,80); return s.last
    def add(s,a,n=1):
        if not s.rec: return
        if not s.imgs or not (s.imgs[-1]==a).all(): s.imgs.append(a.copy())
        s.seq+=[len(s.imgs)-1]*n
    def ticks(s,n):
        "let the Atari pass n screen refreshes, then look"
        v=s.vbl
        while s.sample() is not None and s.vbl-v<n: pass
        return s.last
    def hold(s,sec): s.add(s.sample(),max(0,round(sec*FPS)))
    def put(s,x,y):
        s.send(f'hatari-debug w w ${MOUSE:x} #{x-1} #{y}','hatari-event keypress 0x4d'); s.x,s.y=x,y
    def mods(s,on): s.send(*[f"hatari-event key{'down' if on else 'up'} 0x{c:02x}" for c in (0x38,0x2a)])
    def move(s,x,y,t=None):
        x0,y0=s.x,s.y; L=math.hypot(x-x0,y-y0)
        if L<1: return
        t=t or .25+.14*math.log2(1+L/12); n=max(2,round(t*FPS*(1 if s.rec else .2))); bow=min(12,L*.05)
        px,py=(y-y0)/L*bow,-(x-x0)/L*bow; s.mods(1); s.ticks(2)
        for i in range(1,n+1):
            u=i/n; e=u*u*u*(10-15*u+6*u*u); b=math.sin(math.pi*e)
            nx=min(638,max(1,round(x0+(x-x0)*e+px*b))); ny=min(398,max(0,round(y0+(y-y0)*e+py*b)))
            if (nx,ny)!=(s.x,s.y): s.put(nx,ny); s.add(s.ticks(2))
            else: s.add(s.last)
        for k in range(5):
            s.ticks(3)
            if s.pos==(x,y): break
            s.put(x,y)
        s.mods(0); s.ticks(2)
        if s.pos!=(x,y): print('pointer wanted',(x,y),'is',s.pos)
    def button(s,sc):
        s.send('hatari-event keydown 0x38'); s.ticks(3); s.send(f'hatari-event keydown 0x{sc:02x}')
        s.add(s.ticks(6),2); s.add(s.ticks(6),2); s.send(f'hatari-event keyup 0x{sc:02x}'); s.ticks(3); s.send('hatari-event keyup 0x38')
    def click(s,x=None,y=None,right=False,wait=40,t=None):
        if x is not None: s.move(x,y,t); s.hold(.1)
        s.presses.append((len(s.seq),s.x,s.y,int(right)))
        s.button(71 if right else 82); s.settle(wait)
    def settle(s,wait=40,maxt=1500):
        "record what happens until the screen has been still for `wait` refreshes (71 a second)"
        s.ticks(1); last=s.last; v0=still=vp=s.vbl
        while s.vbl-still<wait and s.vbl-v0<maxt:
            a=s.ticks(2)
            if not (a==last).all(): still=s.vbl; last=a; s.add(a,max(1,min(6,round((s.vbl-vp)*FPS/71))))
            vp=s.vbl
        s.add(last,2)
    def raw(s,k,on): s.send(f"hatari-event key{'down' if on else 'up'} 0x{SCAN[NM.get(k,k)]:02x}")
    def key(s,c,wait=40): s.raw(c,1); s.ticks(4); s.raw(c,0); s.ticks(3); s.settle(wait)
    def type(s,t,per=.14):
        for c in t:
            up=c in SH or c.isupper(); c=SH.get(c,c.lower())
            if up: s.raw('Shift_L',1); s.ticks(3)
            s.raw(c,1); s.ticks(4); s.raw(c,0); s.ticks(3)
            if up: s.raw('Shift_L',0)
            s.add(s.ticks(4),round(per*FPS))
    def shot(s,n):
        os.makedirs(W+'/shots',exist_ok=True); Image.fromarray(255-np.unpackbits(s.sample(),axis=1)*255).save(f'{W}/shots/{n}.png')
if __name__=='__main__':
    a=sys.argv[1:]
    if a[0]=='start': start()
    elif a[0]=='stop': stop('all' in a)
    else:
        r=Rig()
        for c in a:
            k,_,v=c.partition(':'); q=[int(i) for i in v.split(',')] if k in 'mc' and v else []
            if k=='m': r.move(*q)
            elif k=='c': r.click(*q)
            elif k=='l': r.click()
            elif k=='r': r.click(right=True)
            elif k=='k': r.key(v)
            elif k=='t': r.type(v)
            elif k=='w': r.ticks(int(float(v)*71))
            elif k=='s': r.shot(v)
