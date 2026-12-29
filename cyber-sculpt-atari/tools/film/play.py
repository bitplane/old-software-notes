"""play.py - a hand at the Atari's mouse and keys, written down picture by picture for feed.so. Positions are pixels of the Atari's screen.
Times are seconds of the Atari's time; one picture is 32768/2342103 s (71.5 a second)."""
import json,math,os,subprocess
FPS=2342103/32768
T=os.path.dirname(os.path.abspath(__file__)); W=os.path.dirname(T); BOX='~/oldcad-data/tools/box'
SC={**{chr(97+i):4+i for i in range(26)},**{str((i+1)%10):30+i for i in range(10)},' ':44,'-':45,'.':55,',':54,'_':45}
KEYS={'Return':(13,40),'Escape':(27,41),'BackSpace':(8,42),'Control':(1073742048,224),'Shift':(1073742049,225)}
class Hand:
    def __init__(s,start=480):
        s.ev=[]; s.f=float(start); s.x=s.y=0; s.shots=[]; s.marks=[]; s.cuts=[]; s.mod=0
        for i in range(20): s.out('m',-60,-40); s.f+=2
        s.f+=10
    def out(s,*a): s.ev.append((round(s.f),)+a)
    def t(s): return s.f/FPS
    def w(s,sec): s.f+=sec*FPS
    def m(s,x,y,sec=None,pace=1.):
        x0,y0=s.x,s.y; L=math.hypot(x-x0,y-y0)
        if L<.5: return
        sec=sec or (.16+.15*math.log2(1+L/14))/pace
        sec=max(sec,L/60*2*1.6/FPS)
        n=max(2,round(sec*FPS/2)); bend=L*.05*(1 if (x-x0)*(y-y0)>=0 else -1) if not getattr(s,'straight',0) else 0
        for i in range(1,n+1):
            u=i/n; e=u*u*u*(10-15*u+6*u*u); b=bend*math.sin(math.pi*e)
            X=round(x0+(x-x0)*e-(y-y0)/L*b); Y=round(y0+(y-y0)*e+(x-x0)/L*b)
            X=min(max(X,0),639); Y=min(max(Y,0),399)
            s.f+=2
            if (X,Y)!=(s.x,s.y): s.out('m',X-s.x,Y-s.y); s.x,s.y=X,Y
        s.w(.06)
    def down(s,b=1): s.out('b',b,1); s.f+=2
    def up(s,b=1): s.out('b',b,0); s.f+=2
    def click(s,b=1,hold=.13): s.down(b); s.w(hold); s.up(b); s.w(.12)
    def c(s,x,y,sec=None,after=.35,hold=.13): s.m(x,y,sec); s.w(.12); s.click(1,hold); s.w(after)
    def d(s,x,y,after=.5): s.m(x,y); s.w(.15); s.down(); s.w(.05); s.up(); s.w(.07); s.down(); s.w(.05); s.up(); s.w(after)
    def p(s,x,y,sec=None): s.m(x,y,sec); s.w(.15); s.click(1,.36); s.w(.42)      # a point in the template editor
    def r(s,x=None,y=None):
        if x is not None: s.m(x,y)
        s.w(.2); s.click(3,.5); s.w(.4)
    def g(s,x1,y1,x2,y2,sec=1.0,after=.4): s.m(x1,y1); s.w(.15); s.down(); s.w(.3); s.straight=1; s.m(x2,y2,sec); s.straight=0; s.w(.25); s.up(); s.w(after)
    def key(s,k,down): a=KEYS[k]; s.mod=(64 if down else 0) if k=='Control' else (1 if down else 0) if k=='Shift' else s.mod; s.out('k',a[0],a[1],s.mod,down); s.f+=3
    def k(s,k): s.key(k,1); s.w(.07); s.key(k,0); s.w(.1)
    def ctrl(s,down): s.key('Control',down); s.w(.25)
    def type(s,t,gap=.13):
        for c in t:
            up=c.isupper(); c=c.lower()
            if up: s.key('Shift',1)
            for d in (1,0): s.out('k',ord(c),SC[c],s.mod,d); s.f+=4
            if up: s.key('Shift',0)
            s.w(gap)
    def field(s,x,y,t): s.c(x,y); s.w(.4); s.k('Escape'); s.w(.4); s.type(t); s.w(.3)
    def file(s,t): s.w(.7); s.k('Escape'); s.w(.4); s.type(t); s.w(.5); s.k('Return'); s.w(1.2)
    def menu(s,x,row): s.m(x,8); s.w(.55); s.c(x+(8 if x<600 else 0),row,after=.8)
    def s(s,*crop): s.shots.append(','.join(map(str,(round(s.f),)+crop)))
    def run(s,name,extra=1.0,drive=None,limit=900,env={},prog=''):
        s.w(extra); q=f'{W}/run/{name}'
        open(q+'.ev','w').write('\n'.join(' '.join(map(str,e)) for e in s.ev)+'\n')
        json.dump(dict(marks=s.marks,cuts=s.cuts,end=s.f),open(q+'.json','w'))
        e=dict(LIMIT=limit,**env)
        r=subprocess.run([BOX,'env',*[f'{k}={v}' for k,v in e.items()],'bash',T+'/hat.sh',drive or W+'/c',q+'.ev',q+'.avi',str(round(s.f)+20)]+([prog] if prog else []),stdout=subprocess.PIPE,stderr=subprocess.STDOUT,stdin=subprocess.DEVNULL,text=True).stdout
        if s.shots: subprocess.run(['python3',T+'/shots.py',q+'.avi',q+'.png',*s.shots])
        print(r.splitlines()[-1] if r else 'nothing', round(s.f))
FILE,TOOLS,OBJ=87,139,199
