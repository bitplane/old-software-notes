# Made testdata/fine: drv.py drives the program (copy these to your work folder, set SHOP in drv.py); b1-b6 draw
# (b6 and b5 reuse the helpers of the one before), reopen.py reopens all, takes the pictures and makes extra exports.
# Needs: a Wine prefix in ~/work/solvespace-2 with solvespace.exe in C:\ss, arial.ttf and times.ttf,
# UseEGL=N, and an empty C:\d. Run in the box: python3 -B -I b1.py
# Driver for SolveSpace 2.0 under Wine in the box. Starts Xvfb, openbox, the program; stops them at the end.
import os, subprocess, time, signal, sys, atexit
SHOP=os.path.abspath(os.path.dirname(os.path.abspath(__file__))+'/../../../../../..')   # the workshop
W=os.path.expanduser('~/work/solvespace-2')
DISP=os.environ.get('DISP','463'); D=':'+DISP
P=W+'/wineprefix'; OUT=P+'/drive_c/d'
ENV=dict(os.environ, DISPLAY=D, WINEPREFIX=P, WINEDEBUG='-all')
ENV.pop('WAYLAND_DISPLAY',None)
procs=[]
AFTER={}
def xd(*a, check=False):
    r=subprocess.run(['xdotool',*map(str,a)],env=ENV,capture_output=True,text=True,timeout=20)
    return r.stdout.strip()
def bg(cmd,log):
    p=subprocess.Popen(cmd,env=ENV,stdout=open(W+'/'+log,'w'),stderr=subprocess.STDOUT,stdin=subprocess.DEVNULL,start_new_session=True)
    procs.append(p); return p
def wins(pat): return xd('search','--onlyvisible','--name',pat).split()
def stop():
    while procs:
        p=procs.pop()
        try: os.killpg(p.pid,signal.SIGTERM)
        except ProcessLookupError: pass
        try: p.wait(5)
        except subprocess.TimeoutExpired:
            os.killpg(p.pid,signal.SIGKILL); p.wait(5)
atexit.register(stop)
def start():
    if subprocess.run(['xdpyinfo','-display',D],capture_output=True).returncode==0: sys.exit('display busy')
    bg(['Xvfb',D,'-screen','0','1280x800x24','+extension','GLX','-nolisten','tcp','-extension','MIT-SHM'],'xvfb.log')
    for _ in range(50):
        if subprocess.run(['xdpyinfo','-display',D],capture_output=True).returncode==0: break
        time.sleep(.3)
    bg(['openbox'],'openbox.log'); time.sleep(1)
    open(W+'/run-inside.sh','w').write(f'export WINEPREFIX="{P}" WINEDEBUG=-all\ncd "{P}/drive_c/ss" && exec wine solvespace.exe\n')
    bg([SHOP+'/tools/sandbox','--display',DISP,W,'--','bash',W+'/run-inside.sh'],'wine.log')
    for _ in range(90):
        time.sleep(1)
        t=wins('SolveSpace - Browser'); m=wins('^SolveSpace - .*(saved|slvs)')
        if t and m: break
    else: sys.exit('no windows')
    time.sleep(2)
    for dw in (10,0):
        xd('windowsize',m[-1],790-dw,730-dw,'windowmove',m[-1],0,0); xd('windowsize',t[-1],470-dw,730-dw,'windowmove',t[-1],800,0); time.sleep(1.2)
    xd('windowactivate',m[-1]); time.sleep(.5)
def w(s=.5): time.sleep(s)
def move(x,y): xd('mousemove',x,y); w(.15)
def click(x,y,b=1,after=.35): move(x,y); xd('click',b); w(after)
def dbl(x,y): move(x,y); xd('click','--repeat',2,'--delay',120,1); w(.6)
def key(*k,after=.4):
    for i in k: xd('key','--clearmodifiers',i); w(after)
def typ(s): xd('type','--delay',40,'--',s); w(.4)
def drag(x1,y1,x2,y2,b=1):
    move(x1,y1); xd('mousedown',b); w(.2); move((x1+x2)//2,(y1+y2)//2); w(.15); move(x2,y2); w(.3); xd('mouseup',b); w(.4)
def S(x,y): return (round(395+5*x), round(374-5*y))          # mm -> screen, on a new drawing
def pt(x,y,b=1): click(*S(x,y),b=b)
def shot(name,crop=None):
    w(.4); a=['import','-window','root']
    if crop: a+=['-crop',crop]
    subprocess.run(a+[W+'/shots/'+name+'.png'],env=ENV,timeout=30)
def errbox():
    e=wins('^Error$')
    if e: click(614,440); w(.8); return True
    return False
def msgbox(): return wins('^SolveSpace - Message$') or wins('^SolveSpace$')
def names(): return [xd('getwindowname',i) for i in xd('search','--onlyvisible','--name','.').split()]
def title():
    return [n for n in names() if n.startswith('SolveSpace - ') and 'Browser' not in n]
def new():
    key('Escape','Escape'); key('ctrl+n',after=1)
    if len([n for n in names() if n.startswith('SolveSpace')])>2: click(640,436); w(1)
    move(395,720)
def save(name):
    click(15,11,after=.6); click(43,99,after=1.2); typ('C:\\d\\'+name+'.slvs'); key('Return',after=1.2)
    if len([n for n in names() if n in('Error',)]): errbox()
    if not os.path.exists(OUT+'/'+name+'.slvs'): print('NOT SAVED',name,names())
def export(y,fn):
    click(15,11,after=.6); click(60,y,after=1.2); typ('C:\\d\\'+fn); key('Return',after=1.5); errbox(); key('Escape')
    if not os.path.exists(OUT+'/'+fn): print('NOT EXPORTED',fn,names())
def openf(name):
    key('Escape'); key('ctrl+o',after=1)
    typ('C:\\d\\'+name+'.slvs'); key('Return',after=2)
def esc(): key('Escape')
def poly(pts,closed=False):
    key('s')
    for p in pts: pt(*p)
    if closed: pt(*pts[0]); esc()
    else: key('Escape'); key('ctrl+z')
    esc()
def line(a,b): poly([a,b])
def circle(c,r): key('c'); pt(*c); pt(c[0]+r,c[1]); esc()
def rect(a,b): key('r'); pt(*a); pt(*b); esc()
def sel(*pts):
    for p in pts: pt(*p)
def setdim(x,y,val):  # double click a label at screen x,y and type
    dbl(x,y); typ(val); key('Return'); esc()
def md(name,fn):
    new(); fn(); move(395,720); save(name); export(142,name+'.dxf')
    if name in AFTER: AFTER[name]()
    else: shot('d-'+name,'800x730+0+0')
def run(items):
    start()
    only=sys.argv[1:]
    for name,fn in items:
        if only and name not in only: continue
        md(name,fn); print('ok',name)
    stop()
def sheet(names,out='sheet',cols=4,g='400x365'):
    subprocess.run(['montage','-label','%t']+[W+'/shots/d-'+n+'.png' for n in names]+['-tile',f'{cols}x','-geometry',g+'+3+3','-pointsize','14','-background','gray40',W+'/shots/'+out+'.png'],env=ENV,timeout=60)
def label(a,b,off=10):   # where the program puts a line's distance label (mm)
    dx,dy=b[0]-a[0],b[1]-a[1]; L=(dx*dx+dy*dy)**.5
    return S((a[0]+b[0])/2+off*dy/L,(a[1]+b[1])/2-off*dx/L)
def dist(a,b,val=None):
    pt((a[0]+b[0])/2,(a[1]+b[1])/2); key('d',after=.8)
    if val: setdim(*label(a,b),val)
    else: esc()
def menu(x,itemy,ix=None):
    click(x,11,after=.7); click(ix or x+40,itemy,after=1)
def paste_t(about=None,repeat=None,rotate=None,scale=None,translate=None):   # after a selection
    key('ctrl+c'); esc()
    if translate: pt(*translate)
    key('ctrl+t',after=1)
    if translate: click(1158,175,after=.8)
    for val,xy in ((repeat,(1022,117)),(rotate,(1076,136)),(scale,(1004,195))):
        if val is not None: click(*xy,after=.6); typ(str(val)); key('Return',after=.8)
    shot('last-paste','470x300+800+0'); click(900,226,after=1); esc(); esc()
def newstyle(x,y):       # x,y mm: right-click there, Assign to Style > Newly Created Custom Style...
    sx,sy=S(x,y); click(sx,sy,b=3,after=.8); move(sx+56,sy+17); w(.8); click(sx+223,sy+33,after=1.2)
