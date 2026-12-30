"""Records the hidden display one film picture at a time: the film's clock is the picture count, so a busy machine
can't make it stutter. Pictures that didn't change are stored once; the log says which one each 1/30 s shows,
where the camera looks and when each spoken line starts."""
import json, math, subprocess, sys, time, wave, os
W0=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,W0)
import xd
from xd import np
FPS=30
def dur(i):
    with wave.open(f'{W0}/voice/{i}.wav') as w: return w.getnframes()/w.getframerate()
class Rec:
    def __init__(s,out,dry=False):
        s.dry=dry; s.out=out; s.idx=[]; s.cams=[]; s.voices=[]; s.marks=[]; s.last=None; s.n=0; s.pos=tuple(int(v.split(':')[1]) for v in subprocess.check_output(['xdotool','getmouselocation'],text=True).split()[:2]); s.vend=0; s.v0=0
        os.makedirs(out,exist_ok=True)
        s.ff=None if dry else subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1280x720','-r','30','-i','-',
            '-c:v','libx264rgb','-qp','0','-preset','ultrafast','-threads','4','-g','30',out+'/raw.mkv'],stdin=subprocess.PIPE)
        xd.move(*s.pos); time.sleep(.2)
    def snap(s):
        if s.dry: return
        g=xd.grab()
        if s.last is None or (g!=s.last).any(): s.ff.stdin.write(g.tobytes()); s.last=g; s.n+=1
        s.idx.append(s.n-1)
    def hold(s,sec):
        if s.dry: return
        for _ in range(round(sec*FPS)): s.idx.append(s.n-1)
    @property
    def t(s): return len(s.idx)/FPS
    def settle(s,q=.3,lim=8): xd.settle(q,lim)
    def move(s,x,y,speed=1.0):
        x0,y0=s.pos; d=math.hypot(x-x0,y-y0)
        if d<1: return
        n=1 if s.dry else int(min(38,max(9,(10+d/26)/speed)))
        nx,ny=-(y-y0)/d,(x-x0)/d; b=min(14,d*.04)
        for i in range(1,n+1):
            u=i/n; e=u*u*u*(u*(6*u-15)+10); k=b*math.sin(math.pi*e)
            xd.move(x0+(x-x0)*e+nx*k,y0+(y-y0)*e+ny*k); time.sleep(.035); s.snap()
        xd.move(x,y); s.pos=(x,y)
        if s.dry: time.sleep(.3)
        else: time.sleep(.06); s.snap()
    def click(s,x=None,y=None,pre=.12,post=.25,speed=1.0):
        if x is not None: s.move(x,y,speed)
        s.settle(.12,2); s.snap(); s.hold(pre)
        xd.button(1); time.sleep(.08); s.snap(); s.hold(.07); xd.button(0); s.settle(); s.snap(); s.hold(post)
    def pts(s,*ps,post=.18,speed=1.0):
        for p in ps: s.click(*px(*p),post=post,speed=speed)
    def menu(s,gy,*path):
        """click a group of the side menu, then follow (x,y) entries; the last is clicked"""
        s.click(1217,gy,post=.15); s.settle(.4)
        y=gy+3
        for k,(x,yy) in enumerate(path):
            s.move(x,y,1.3)
            s.move(x,yy,1.1); y=yy
            s.settle(.6 if k<len(path)-1 else .2); s.snap(); s.hold(.15)
        s.click(post=.2)
    def sub(s,x,y,x2,y2):
        """in an open flyout: hover an entry, go across and click in its sub-menu"""
        s.move(x,y); s.settle(.6); s.snap(); s.hold(.15); s.move(x2,y,1.3); s.move(x2,y2,1.1); s.settle(.2); s.click(post=.2)
    def cmdline(s):
        s.click(860,704,post=.05)
    def typ(s,text,enter=True,focus=True,cps=16):
        if focus: s.cmdline()
        if s.dry: xd.typ(text,8)
        else:
            for c in text:
                xd.xdo('type','--',c); time.sleep(.03); s.snap(); s.hold(1/cps-1/FPS)
        time.sleep(.1); s.snap(); s.hold(.2)
        if enter: xd.key('Return'); s.settle(); s.snap(); s.hold(.25)
    def key(s,*k): xd.key(*k); s.settle(); s.snap()
    def cam(s,x=640,y=360,w=1280,sec=1.0): s.cams.append((len(s.idx),x,y,w,sec))
    def say(s,i,gap=.35):
        """wait for the line before, then start this one"""
        s.wait(gap); s.v0=s.t; s.vend=s.t+dur(i); s.voices.append((i,len(s.idx))); print(f'{s.t:7.2f} {i}',flush=True)
        if s.dry: s.vend=0
    def at(s,sec):
        if not s.dry: s.hold(max(0,s.v0+sec-s.t))
    def wait(s,gap=.35):
        if not s.dry: s.hold(max(0,s.vend+gap-s.t))
    def close(s):
        if s.ff: s.ff.stdin.close(); s.ff.wait()
        json.dump(dict(idx=s.idx,cams=s.cams,voices=s.voices),open(s.out+'/log.json','w'))
def px(x,y): return 492.85+1.8672*x, 576.8-1.8672*y
