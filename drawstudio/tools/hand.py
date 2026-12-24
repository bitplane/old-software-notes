"""hand.py - moves the Amiga's mouse like a person would. Positions are Amiga pixels (640x512).
CLI: hand.py DISPLAY action... : home click:x,y rclick:x,y move:x,y drag:x,y,x2,y2 menu:x,y,x2,y2[,x3,y3] ctrl:x,y type:text key:Name wait:s shot:file"""
import math,os,random,subprocess,sys,time
class Hand:
    U=float(os.environ.get('UNITS','1'))      # mouse units per Amiga pixel
    def __init__(s,display,speed=1.0,seed=5):
        s.env={k:v for k,v in os.environ.items() if not k.startswith('WAYLAND')}; s.env['DISPLAY']=':'+str(display); s.speed=speed; s.r=random.Random(seed)
        s.p=subprocess.Popen(['xte'],stdin=subprocess.PIPE,env=s.env,text=True,bufsize=1); s.x=s.y=None; s.ux=s.uy=0; s.log=[]
    def send(s,*c):
        for l in c: s.p.stdin.write(l+'\n')
        s.p.stdin.flush()
    def grab(s): s.send('mousemove 960 1150','mouseclick 1'); time.sleep(.5); s.x=None
    def home(s):
        for _ in range(22): s.send('mousermove -35 -35'); time.sleep(.03)      # the Amiga's mouse counters wrap at 127 a frame
        time.sleep(.15); s.x=s.y=0; s.ux=s.uy=0
    def step(s,x,y):           # go to an exact place by whole mouse units
        tx,ty=round(x*s.U),round(y*s.U); dx,dy=tx-s.ux,ty-s.uy
        while dx or dy:
            a=max(-40,min(40,dx)); b=max(-40,min(40,dy)); s.send(f'mousermove {a} {b}'); s.ux+=a; s.uy+=b; dx-=a; dy-=b
        s.x,s.y=x,y
    def move(s,x,y,pace=1.0,curve=1.0):
        if s.x is None: s.home()
        x0,y0=s.x,s.y; d=math.hypot(x-x0,y-y0)
        if d<.5: return
        T=(.16+.16*math.log2(1+d/14))/s.speed/pace; n=max(3,int(T/.0165))
        bend=s.r.uniform(-.07,.07)*d*curve; nx,ny=-(y-y0)/d,(x-x0)/d; t0=time.time(); pk=s.r.uniform(.9,1.15)
        for i in range(1,n+1):
            t=(i/n)**pk; e=t*t*t*(10-15*t+6*t*t); b=math.sin(math.pi*e)*bend
            s.step(x0+(x-x0)*e+nx*b,y0+(y-y0)*e+ny*b)
            w=t0+T*i/n-time.time()
            if w>0: time.sleep(w)
        s.step(x,y)
    def pause(s,a=.12,b=.25): time.sleep(s.r.uniform(a,b)/s.speed)
    def down(s,b=1): s.send(f'mousedown {b}')
    def up(s,b=1): s.send(f'mouseup {b}')
    def click(s,x,y,b=1,pace=1.0):
        s.move(x,y,pace); s.pause(); s.down(b); time.sleep(.11); s.up(b); s.pause(.12,.2)
    def rclick(s,x,y): s.click(x,y,3)
    def ctrl(s,x,y):
        s.move(x,y); s.pause(); s.send('keydown Control_L'); time.sleep(.08); s.down(); time.sleep(.12); s.up(); time.sleep(.08); s.send('keyup Control_L'); s.pause()
    def drag(s,x,y,x2,y2,pace=.8):
        s.move(x,y); s.pause(); s.down(); time.sleep(.12); s.move(x2,y2,pace); s.pause(.1,.18); s.up(); s.pause()
    def menu(s,*xy):
        pts=list(zip(xy[::2],xy[1::2])); s.move(*pts[0]); s.pause(.05,.1); s.down(3); time.sleep(.25)
        for p in pts[1:]: s.move(*p,curve=0); s.pause(.12,.2)
        time.sleep(.1); s.up(3); time.sleep(.2)
    def type(s,t):
        for c in t: s.send(f'str {c}' if c!=' ' else 'key space'); time.sleep(s.r.uniform(.06,.14))
    def key(s,k): s.send(f'key {k}'); time.sleep(.12)
    def shot(s,f): subprocess.run(['import','-window','root','-crop','1280x1024+320+88','+repage',f],env=s.env,check=True)
POS=os.path.join(os.path.dirname(os.path.abspath(__file__)),'pos.txt')
def cli(argv):
    h=Hand(argv[1])
    try: h.x,h.y=map(float,open(POS).read().split()); h.ux,h.uy=round(h.x*h.U),round(h.y*h.U)
    except (OSError,ValueError): h.home()
    try:
        for a in argv[2:]:
            k,_,v=a.partition(':')
            if k in('type','key','shot'): getattr(h,k)(v)
            elif k=='wait': time.sleep(float(v))
            elif k in('down','up'): getattr(h,k)(int(v or 1)); time.sleep(.15)
            elif k=='dbl': h.click(*[float(n) for n in v.split(',')]); h.down(); time.sleep(.06); h.up(); time.sleep(.2)
            elif k=='hold':
                v,_,f=v.partition('@'); p=[float(n) for n in v.split(',')]; pts=list(zip(p[::2],p[1::2])); h.move(*pts[0]); h.down(3); time.sleep(.3)
                for q in pts[1:]: h.move(*q,curve=0); time.sleep(.3)
                h.shot(f); h.move(620,480); h.up(3); time.sleep(.3)
            else: getattr(h,k)(*[float(n) for n in v.split(',')] if v else [])
    finally:
        if h.x is not None: open(POS,'w').write(f'{h.x} {h.y}')
if __name__=='__main__': cli(sys.argv)
