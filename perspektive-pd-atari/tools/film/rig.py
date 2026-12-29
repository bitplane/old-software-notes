#!/usr/bin/env python3
"""rig.py - Hatari as a stop-motion stage. The pointer goes one film picture (1/30 s) at a time, the rig waits until the
emulated screen has caught up, and only then takes the picture. So a busy computer can't make the film stutter.
rig.py start [desk] | stop | CMD...  with CMD: home m:X,Y c:X,Y d:X,Y k:KEY t:TEXT w:SEC s:NAME"""
import ctypes,math,mmap,os,signal,struct,subprocess,sys,time
import numpy as np
from PIL import Image
D='~/oldcad-data'; W=os.path.expanduser(os.environ.get('WORK','~/work/perspektive-pd-atari')); N=os.environ.get('RIGDISPLAY','342')
R=f'{W}/run'; C=os.environ.get('CDRIVE',f'{W}/c'); FPS=30
def pid(n): return int(open(f'{R}/{n}.pid').read())
def start(desk=False):
    os.makedirs(R+'/fb',exist_ok=True); env=dict(os.environ,DISPLAY=':'+N)
    if not os.path.exists(f'/tmp/.X11-unix/X{N}'):
        p=subprocess.Popen(['Xvfb',':'+N,'-screen','0','1280x800x24','-nolisten','tcp','-fbdir',R+'/fb'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL,start_new_session=True)
        open(R+'/xvfb.pid','w').write(str(p.pid)); time.sleep(2)
    a=[] if desk else ['--auto','C:\\HIDDEN.PRG']
    p=subprocess.Popen([D+'/tools/sandbox','--display',N,W,'--','env','SDL_AUDIODRIVER=dummy','SDL_VIDEODRIVER=x11','/usr/bin/hatari','--confirm-quit','off',
      '--tos',D+'/programs/st-cad-kidron/setup/emutos/emutos-512k-1.4/etos512us.img','--machine','st','--memsize','4','--monitor','mono','--sound','off','--mousewarp','off',
      '--statusbar','off','--drive-led','off','--window','--zoom','1','--borders','off','--frameskips','0','--fastfdc','on','--cpuclock','32','--harddrive',C,*a],
      stdout=open(R+'/hatari.log','w'),stderr=subprocess.STDOUT,env=env,start_new_session=True)
    open(R+'/hatari.pid','w').write(str(p.pid))
    for i in range(60):
        time.sleep(.5); w=subprocess.run(['xdotool','search','--onlyvisible','--class','hatari'],env=env,capture_output=True,text=True).stdout.split()
        if w: break
    time.sleep(1); subprocess.run(['xdotool','windowmove',w[0],'0','0','windowfocus',w[0]],env=env); time.sleep(8)
def stop(all_=False):
    for n in ['hatari']+(['xvfb'] if all_ else []):
        try: os.killpg(pid(n),signal.SIGTERM)
        except Exception as e: print(n,e)
    time.sleep(1.5)
SH=dict(zip('~!@#$%^&*()_+{}|:"<>?',"`1234567890-=[]\\;',./"))
NM={' ':'space','-':'minus','=':'equal','.':'period',',':'comma','/':'slash','\\':'backslash',';':'semicolon',"'":'apostrophe'}
class Rig:
    def __init__(s):
        X=s.X=ctypes.CDLL('libX11.so.6'); T=s.T=ctypes.CDLL('libXtst.so.6'); P=ctypes.c_void_p; U=ctypes.c_ulong; I=ctypes.c_int
        X.XOpenDisplay.restype=P; X.XSync.argtypes=[P,I]; X.XStringToKeysym.restype=U; X.XKeysymToKeycode.argtypes=[P,U]; X.XKeysymToKeycode.restype=ctypes.c_ubyte
        T.XTestFakeMotionEvent.argtypes=[P,I,I,I,U]; T.XTestFakeButtonEvent.argtypes=[P,ctypes.c_uint,I,U]; T.XTestFakeKeyEvent.argtypes=[P,ctypes.c_uint,I,U]
        s.d=X.XOpenDisplay((':'+N).encode()); assert s.d
        f=open(R+'/fb/Xvfb_screen0','rb'); s.mm=mmap.mmap(f.fileno(),0,prot=mmap.PROT_READ)
        h=struct.unpack('>25I',s.mm[:100]); s.off=h[0]+h[19]*12; s.bpl=h[12]
        s.imgs=[]; s.seq=[]; s.log=[]; s.rec=False; s.presses=[]
        try: s.x,s.y=map(int,open(R+'/pos').read().split())
        except Exception: s.x=s.y=0
    def grab(s):
        a=np.frombuffer(s.mm,np.uint8,s.bpl*400,s.off).reshape(400,s.bpl)[:,1:640*4:4]
        return np.packbits(a>127,axis=1)
    def stable(s,gap=.045,need=2,timeout=6):
        a=s.grab(); n=0; t=time.time()
        while n<need and time.time()-t<timeout:
            time.sleep(gap); b=s.grab(); n=n+1 if (a==b).all() else 0; a=b
        return a
    def add(s,a,n=1):
        if not s.rec: return
        if not s.imgs or not (s.imgs[-1]==a).all(): s.imgs.append(a.copy())
        s.seq+= [len(s.imgs)-1]*n
    def hold(s,sec):
        if s.rec: s.add(s.stable(),max(0,round(sec*FPS)))
        else: time.sleep(min(sec,.3))
    def changed(s,old,timeout=.6):
        t=time.time()
        while time.time()-t<timeout:
            if not (s.grab()==old).all(): return True
            time.sleep(.004)
        return False
    def put(s,x,y): s.T.XTestFakeMotionEvent(s.d,-1,x,y,0); s.X.XSync(s.d,0)
    def home(s):
        s.put(1279,799); time.sleep(.2)
        for i in range(40): s.put(1279-1279*(i+1)//40,799-799*(i+1)//40); time.sleep(.04)
        time.sleep(.4); s.x=s.y=0; s.savepos()
    def near(s,a,b,x,y):
        "did the pictures a and b differ right at x,y, where the pointer should have arrived?"
        q=np.unpackbits(a^b,axis=1)[max(0,y-6):y+12,max(0,x-6):x+12]; return q.sum()>4
    def calibrate(s):
        s.stable(.3,8,60)
        for i in range(8):
            s.home(); time.sleep(.5+.3*i); a=s.grab(); ok=True
            for x,y in((420,250),(500,300),(330,270)):
                s.move(x,y,.8); time.sleep(.3); b=s.grab(); ok=ok and s.near(a,b,x,y); a=b
            print('pointer',ok,flush=True)
            if ok: return
        sys.exit('pointer lost')
    def savepos(s): open(R+'/pos','w').write(f'{s.x} {s.y}')
    def move(s,x,y,t=None):
        x0,y0=s.x,s.y; L=math.hypot(x-x0,y-y0)
        if L<1: return
        t=t or .22+.13*math.log2(1+L/12); n=max(2,round(t*FPS)); bow=min(14,L*.05)
        first=s.grab(); px,py=(y-y0)/L*bow,-(x-x0)/L*bow
        for i in range(1,n+1):
            u=i/n; e=u*u*u*(10-15*u+6*u*u); b=math.sin(math.pi*e)
            nx,ny=round(x0+(x-x0)*e+px*b),round(y0+(y-y0)*e+py*b); nx=min(639,max(0,nx)); ny=min(399,max(0,ny))
            if (nx,ny)!=(s.x,s.y):
                old=s.grab(); s.put(nx,ny); s.x,s.y=nx,ny; s.changed(old); s.add(s.stable(.022,1,.4))
            else: s.add(s.grab())
        s.savepos(); time.sleep(.06)
        if L>20 and not s.near(first,s.stable(.05,2,1),x,y): print('POINTER NOT SEEN AT',x,y,flush=True)
    def button(s,on): s.T.XTestFakeButtonEvent(s.d,1,on,0); s.X.XSync(s.d,0)
    def click(s,x=None,y=None,wait=.5,double=False):
        if x is not None: s.move(x,y); s.hold(.12)
        s.presses.append((len(s.seq),s.x,s.y))
        for k in range(2 if double else 1):
            s.button(1); time.sleep(.1); s.add(s.grab(),2); s.button(0); time.sleep(.09)
        s.settle(wait)
    def settle(s,wait=.5,maxt=25):
        "record what happens until the screen has been still for `wait` real seconds; long waits come out short"
        t=time.time(); last=s.grab(); still=t
        while time.time()-still<wait and time.time()-t<maxt:
            a=s.grab()
            if not (a==last).all(): still=time.time(); last=a; s.add(a)
            time.sleep(.033)
        s.add(last,2)
    def raw(s,k,on): s.T.XTestFakeKeyEvent(s.d,s.X.XKeysymToKeycode(s.d,s.X.XStringToKeysym(NM.get(k,k).encode())),on,0); s.X.XSync(s.d,0)
    def key(s,c,wait=.5):
        *m,k=c.split('+') if len(c)>1 else [c]
        for i in m: s.raw(i,1); time.sleep(.09)
        s.raw(k,1); time.sleep(.08); s.raw(k,0); time.sleep(.06)
        for i in reversed(m): s.raw(i,0); time.sleep(.06)
        s.settle(wait)
    def type(s,t,per=.13):
        for c in t:
            old=s.grab()
            if c in SH: s.raw('Shift_L',1); time.sleep(.08); c=SH[c]; up=1
            elif c.isupper(): s.raw('Shift_L',1); time.sleep(.08); c=c.lower(); up=1
            else: up=0
            for again in range(4):
                s.raw(c,1); time.sleep(.09); s.raw(c,0); time.sleep(.05)
                if s.changed(old,1.2): break     # a busy computer can lose a key: every key shows on the screen, so press it again
            if up: s.raw('Shift_L',0); time.sleep(.05)
            s.add(s.stable(.03,1),round(per*FPS))
    def shot(s,n): Image.fromarray(np.unpackbits(s.grab(),axis=1)*255).save(f'{W}/shots/{n}.png')
if __name__=='__main__':
    a=sys.argv[1:]
    if a[0]=='start': start('desk' in a)
    elif a[0]=='stop': stop('all' in a)
    else:
        r=Rig()
        for c in a:
            k,_,v=c.partition(':'); q=[int(i) for i in v.split(',')] if k in 'mcd' else 0
            if k=='home': r.home()
            elif k=='m': r.move(*q)
            elif k=='c': r.click(*q)
            elif k=='d': r.click(*q,double=True)
            elif k=='k': r.key(v)
            elif k=='t': r.type(v)
            elif k=='w': time.sleep(float(v))
            elif k=='s': r.shot(v)
