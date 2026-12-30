#!/usr/bin/env python3
"""take.py [FROM-CUE [TO-CUE]] - draws the scow in Home Plan and keeps every picture.
One picture per thirtieth of a second of movement; the waits are put in by cut.py from the length of the lines."""
import sys,time,json,zlib,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from g import G,W
g=G(); s=time.sleep; OUT=W+'/take'; os.makedirs(OUT,exist_ok=True)
frames=[];ev=[];last=[None]
def emit(im,n=1):
    b=im.tobytes()
    if b!=last[0]: frames.append(zlib.compress(b,1)); last[0]=b
    ev.append(['f',len(frames)-1,n])
def cue(i): ev.append(['cue',i]); print(i,g.P,flush=True)
def u(t): ev.append(['u',t])                  # stand still until t seconds into the line
def w(t): ev.append(['f',len(frames)-1,round(t*30)])
def cam(x,y,wd,d=1.0): ev.append(['cam',x,y,wd,d])
def now(n=3,lim=2): emit(g.still(None,n,lim))
def mv(x,y,k=1.0,chk=True):
    x0,y0=g.P; d=max(abs(x-x0),abs(y-y0))
    if not d: return
    n=max(5,int((9+d/13)*k))
    for i in range(1,n+1):
        t=i/n; t=t*t*(3-2*t); p=(round(x0+(x-x0)*t),round(y0+(y-y0)*t))
        if p!=g.P: g.step(*p); s(.03); emit(g.still(p,2,.6))
        else: emit(g.grab())
    if chk:
        if not g.arrive(x,y): g.go(x,y)
        now()
def click(b=1,settle=.5):
    a=g.grab(); emit(a,4); a=a.tobytes(); g.btn(b,1); s(.18); emit(g.still(None,2,.5),4); g.btn(b,0); t0=time.time()
    while time.time()-t0<2.5 and g.grab().tobytes()==a: s(.02)
    if g.grab().tobytes()==a: print('  click did nothing at',g.P,flush=True)
    s(settle); now(3)
def at(x,y,k=1.0): mv(x,y,k); click()
def menu(n,k=1.0): at(560,g.M.get(n,n),k)
def key(k,settle=.4):
    a=g.grab().tobytes()
    for i in range(3):
        g.key(k,.1); t0=time.time()
        while time.time()-t0<2.5 and g.grab().tobytes()==a: s(.02)
        if g.grab().tobytes()!=a: break
        print('  key',k,'did nothing',flush=True)
    s(settle); now(3)
def typ(t):
    for c in t: g.type(c,.1); s(.1); now(2); w(.12)
def sync(): g.sync(); now()
def pending():                        # brown length and angle in the bottom row: a line is half drawn
    return sum(1 for r,gr,b in g.grab().crop((290,468,430,480)).getdata() if 90<r<230 and gr<60 and b<60)>40
def noline():
    if pending(): print('  a line was left open at',g.P,flush=True); key('Escape',.6); print('  still open' if pending() else '  closed',flush=True)
FIG={n:(70+100*(i%6),70+100*(i//6)) for i,n in enumerate('sofa love dining chair coffee tv woodstove tub shower commode bsink wash desk dresser king queen full twin ksink cook fridge'.split())}
def fig(name,x,y,turn=0,k=1.0,show=False):
    menu('Figures',k); s(.5); sync()
    if show: cam(-107,0,853,.8)
    mv(*FIG[name],k); w(.2); click(settle=1.0); sync()
    if show: cam(0,110,640,.8)
    for i in range(turn): key('Tab',.5); w(.3)
    mv(x,y,k); click()
SC={}
def sc(f): SC[f.__name__]=f; return f
exec(open(os.path.dirname(os.path.abspath(__file__))+'/scenes.py').read())
if __name__=='__main__':
    ns=list(SC); a=ns.index(sys.argv[1]) if len(sys.argv)>1 else 0; b=ns.index(sys.argv[2]) if len(sys.argv)>2 else len(ns)-1
    g.key('Shift_L',.1); 
    if a: g.sync()
    for n in ns[a:b+1]:
        frames.clear(); ev.clear(); last[0]=None
        t=time.time(); cue(n); now(); print('  open line at start' if pending() else '  idle',flush=True); SC[n](); now()
        g.grab().save(f'{W}/shots/z_{n}.png')
        import pickle; pickle.dump((list(frames),list(ev)),open(f'{OUT}/{n}.pkl','wb'))
        m=sum(e[2] for e in ev if e[0]=='f'); print(f'   {m/30:.1f} s of movement, {len(frames)} pictures, took {time.time()-t:.0f} s, end {g.P}',flush=True)
