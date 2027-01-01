# drives A9CAD 2.2.1 under Wine on hidden display :476 (run inside the box: up.sh, then python3 -B run.py NAME...)
# made testdata/fine: gen.py has one recipe per drawing; reopen.py EXT NAME... reopens and photographs them.
import os,subprocess,time,signal
H=os.environ['HOME']; W=H+'/tmp/oc-data-a9cad'; S=os.environ.get('WORKSHOP',H+'/tmp/workshop')+'/tools/sandbox'   # set WORKSHOP to the workshop folder
ENV=dict(os.environ,DISPLAY=':476',WINEPREFIX=W+'/wineprefix',WINEDEBUG='-all',WINEDLLOVERRIDES='winemenubuilder.exe,winebrowser.exe=d;mscoree,mshtml=')
os.chdir(W)
def xd(*a): subprocess.run(['xdotool']+[str(i) for i in a],env=ENV,check=True)
def w(t): time.sleep(t)
def m(x,y): xd('mousemove',x,y); w(0.15)
def c(x,y,t=0.5): m(x,y); xd('click',1); w(t)
def dc(x,y,t=0.5): m(x,y); xd('click','--repeat',2,'--delay',80,1); w(t)
def rc(x,y,t=0.6): m(x,y); xd('click',3); w(t)
def k(*a,t=0.3): xd('key','--delay',50,*a); w(t)
def ty(s,t=0.2): xd('type','--delay',35,'--',s); w(t)
def cmd(s,t=0.6): ty(s); k('Return',t=t)
def shot(name,crop=None):
    a=['import','-window','root']+(['-crop',crop,'+repage'] if crop else [])+[name]
    subprocess.run(a,env=ENV,check=True)
def start(arg=None,wait=12):
    a='wine explorer /desktop=a9,1024x768 "C:\\\\Program Files (x86)\\\\A9Tech\\\\A9CAD\\\\a9cad.exe"'+(' "%s"'%arg.replace('\\','\\\\') if arg else '')
    p=subprocess.Popen([S,'--display','476',W,'--','sh','-c','cd "$WINEPREFIX/drive_c/Program Files (x86)/A9Tech/A9CAD" && '+a+'; wineserver -w'],env=ENV,stdout=open(W+'/run.log','w'),stderr=subprocess.STDOUT,start_new_session=True)
    open(W+'/run.pid','w').write(str(p.pid)); w(wait); return p
def stop():
    try: pid=int(open(W+'/run.pid').read())
    except Exception: return
    try: os.kill(pid,signal.SIGTERM)
    except ProcessLookupError: pass
    for i in range(40):
        try:
            os.waitpid(pid,os.WNOHANG)
        except ChildProcessError: pass
        if not os.path.exists('/proc/%d'%pid) or open('/proc/%d/stat'%pid).read().rsplit(')',1)[1].split()[0]=='Z': break
        w(0.25)
    os.remove(W+'/run.pid'); w(1)

# ---- drawing helpers -------------------------------------------------------
D=W+'/wineprefix/drive_c/d'
DRAW=dict(point=101,line=122,rectangle=143,arc=164,circle=185,ellipse=207,polyline=228,text=249,image=269,
          dimaligned=297,dimvertical=318,dimhorizontal=339,dimangular=360,dimdiameter=381,dimradial=402)
MOD=dict(select=101,deselect=122,erase=143,move=164,copy=185,scale=206,rotate=227,explode=249,trim=270,extend=291,
         fillet=312,offset=333,breakk=354,mirror=375,join=396)
def new(): k('Escape'); c(32,38); c(56,61,1.2)
def close(): k('Escape'); c(217,38); c(236,122,1)
def tool(name):
    x,t=(13,DRAW) if name in DRAW else (39,MOD)
    m(500,400); c(x,t[name],0.4)
def draw(name,*inputs,end=True,fast=False):
    k('Escape'); tool(name); tool(name)
    for s in inputs:
        if s=='RC': rc(700,200)
        else: cmd(s,0.25 if fast else 0.5)
    if end: k('Escape')
def ext(out=True):
    m(500,400); c(332,66,0.5); c(332,66,0.8)
    if out: c(420,66,0.8)
def scr(p,box):
    x0,y0,x1,y1=box; s=min(739/((x1-x0) or 1e-9),572/((y1-y0) or 1e-9))/1.2
    return (round(421.5+(p[0]-(x0+x1)/2)*s), round(365.5-(p[1]-(y0+y1)/2)*s))
def selall():
    k('Escape'); ext(); c(60,86,0.5); c(783,644,0.8)
# property panel: alphabetic rows, value column x=940
def row(i): return 165+16*i
LINE=dict(color=1,endx=2,endy=3,layer=4,linetype=6,lineweight=7,penwidth=8,startx=9,starty=10)
CIRC=dict(cx=1,cy=2,color=3,fillbk=4,fillcolor=5,fillmode=6,layer=7,linetype=9,lineweight=10,penwidth=11,radius=12)
def setval(i,v):
    c(940,row(i),0.5); k('ctrl+a'); ty(v,0.3); k('Return',t=0.6)
def dots(i): c(940,row(i),0.5); c(1002,row(i),1.2)
def colordlg(n):   # Select Color box already open
    dc(452,283,0.4); k('ctrl+a'); ty(str(n),0.3); c(579,510,1)
LT=['BYLAYER','BYBLOCK','CONTINUOUS','APIDASH','APIDOT','APIDASHDOT','APIDOTDOT','CENTER','DASHDOT','DASHED','HIDDEN','HIDDEN2','BORDER','BORDER2']
def linetypedlg(name): c(320,300+13*LT.index(name),0.4); c(609,499,1)
def layermgr(): k('Escape'); m(500,400); c(539,66,0.4); c(539,66,1.5)
def textstyle(): k('Escape'); m(500,400); c(495,66,0.4); c(495,66,1.5)
def dimstyle(): k('Escape'); m(500,400); c(473,66,0.4); c(473,66,1.5)
def docset(): k('Escape'); m(500,400); c(517,66,0.4); c(517,66,1.5)
def docok(): c(335,385,1.2)
def saveas(path):
    c(32,38,0.5); c(68,119,1.2); ty(path,0.3); k('Return',t=1.5)
def export(path):
    c(32,38,0.5); c(68,138,1.2); ty(path,0.3); k('Return',t=1.5)
def saveall(n):
    for e in ('dxf','dwg','emf'):
        f=D+'/%s.%s'%(n,e)
        if os.path.exists(f): os.remove(f)
    k('Escape'); saveas('C:\\d\\%s.dxf'%n); saveas('C:\\d\\%s.dwg'%n); export('C:\\d\\%s.emf'%n)
def alive():
    try: pid=int(open(W+'/run.pid').read()); return open('/proc/%d/stat'%pid).read().rsplit(')',1)[1].split()[0]!='Z'
    except Exception: return False
def mod(name,*inputs):
    tool(name); w(0.3); tool(name)
    for s in inputs: cmd(s)
def prep(box):                      # view on the whole drawing, nothing selected
    k('Escape'); ext(); return lambda p: scr(p,box)
def combo(i,n,scroll=0):             # property panel drop-down in row i: click entry n (0 = first)
    c(940,row(i),0.8)
    for x in range(scroll): c(1002,row(i)+81,0.2)
    c(940,row(i)+16+13*(n-scroll),1)
