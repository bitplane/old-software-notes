# mg.py - works MegaCAD at 1440x960 on the hidden display :461, for the film (run on the emulator machine)
import subprocess,time,os,hashlib,math
D=os.path.expanduser('~/tmp/megacad-film'); C=D+'/box/pfx2/drive_c'; ENV=dict(os.environ,DISPLAY=':461')
def x(*a): subprocess.run(['xdotool',*map(str,a)],env=ENV,check=True)
nap=time.sleep
SPEED=[1.0]          # 1 = quick, for setting up. In the film the pointer glides and clicks wait
FILM=[False]; POS=[700,500]
def key(*k):
    for i in k: x('key',i); nap(.22 if FILM[0] else .1)
def typ(s): x('type','--delay','110' if FILM[0] else '20','--',str(s)); nap(.1)
def move(a,b=None,t=.5):
    if b is None: a,b=a
    if FILM[0]:
        x0,y0=POS; d=math.hypot(a-x0,b-y0); n=max(1,int(min(t,.15+d/1500)*50)); s=[]
        for i in range(1,n+1):
            e=i/n; e=e*e*(3-2*e); s+=['mousemove',round(x0+(a-x0)*e),round(y0+(b-y0)*e),'sleep','.017']
        x(*s)
    else: x('mousemove',a,b); nap(.08)
    POS[:]=[a,b]
def click(a,b=None,k=1):
    if b is None: a,b=a
    move(a,b); nap(.12 if FILM[0] else .02); x('click',k); nap(.4 if FILM[0] else .18)
def rclick(a=None,b=None): click(*(POS if a is None else (a,b)),k=3)
def grab(crop): return subprocess.run(['import','-display',':461','-window','root','-crop',crop,'+repage','rgb:-'],capture_output=True).stdout
def shot(n,crop=None): subprocess.run(['import','-display',':461','-window','root',*(['-crop',crop,'+repage'] if crop else []),'+dither','-colors','250',f'PNG8:{D}/shots/{n}.png'])
def many(*n,crop='1440x960+0+0',t=2,out='mm'): subprocess.run(['tools/mont',out,crop,*n],cwd=D,env=dict(ENV,T=f'{t}x'))
class Lost(Exception): pass
def lost(m): shot('lost'); raise Lost(m)
def boxopen(): return grab('1x1+900+13')[:3]==b'\x80\x80\x80'      # the program's title bar is grey while a box is open
def waitbox(on=True,t=3):
    e=time.time()+t
    while time.time()<e:
        if boxopen()==on: nap(.1); return True
        nap(.06)
    return False
def sel(s): key('Home','shift+End'); typ(s)
L=[(28,75+57.3*i) for i in range(16)]; R=[(85,75+57.3*i) for i in range(16)]; L=[(a,round(b)) for a,b in L]; R=[(a,round(b)) for a,b in R]
MB=dict(rys=25,edit=73,mak=112,ele=164,zoom=217,fun=264,db=306,wla=343,sia=391,setup=435,sch=485,q=524)
MY=dict(rys=dict(new=99,load=116,save=150,saveas=167,quit=296),fun=dict(kas=56,layer=73,group=90),ele=dict(text=56,block=73,dim=90,hatch=107),zoom={})
def men(m,y=None):
    click(MB[m],37); nap(.35)
    if y: click(MB[m]+20,MY[m][y] if isinstance(y,str) else y); nap(.6)
V=[114,925.5,3.78]                                    # view: pixel of 0,0 and pixels a millimetre
def px(X,Y): return round(V[0]+V[2]*X),round(V[1]-V[2]*Y)
def state(): return hashlib.md5(grab('40x40+8+55')+grab('40x40+8+570')+grab('520x18+4+29')).hexdigest()
def ishome(): return state()==open(D+'/home.txt').read()
REST=(700,640)
def home():
    f=FILM[0]; FILM[0]=False
    for i in range(14):
        move(*REST); nap(.12)
        if ishome(): break
        if boxopen(): key('Escape')
        else: rclick(*REST) if i%4<3 else key('Escape')
        for _ in range(5):
            nap(.12)
            if ishome(): break
        else: continue
        break
    else: lost('cannot get back to the main buttons')
    FILM[0]=f
def kb():
    key('k')
    if not waitbox(t=1.5):
        key('k')
        if not waitbox(t=2): lost('no position box')
def xy(a,b):
    if not waitbox(): lost(f'position box closed before {a},{b}')
    sel(a); key('Tab'); sel(b); key('Return'); nap(.35)
def tool(p): click(*p); nap(.3)
def edit(p): click(MB['edit'],37); nap(.45); tool(p)
def g(*ps):
    for p in ps: click(*px(*p)); nap(.15)
def col(n): click(896+35*(n-1),53); nap(.2)
def pick(bx,p):
    click(bx,53)
    if not waitbox(t=2): lost('no picker')
    nap(.15); click(*p); waitbox(False,t=2); nap(.1)
def layer(n): pick(273,(152+32*(n%8),98+16*(n//8)))
def width(n): pick(483,(481,131+16*(n-1)))
def style(n): pick(602,(578+47*((n-1)//7),146+16*((n-1)%7)))
ZALL,ZWIN,ZPAN,ZIN,ZOUT,ZPREV=[(685+35*i,53) for i in range(6)]
def grid(d,dots):
    men('sia'); waitbox(); nap(.2)
    for a,b,v in ((360,193,dots),(360,213,dots),(516,193,d),(516,213,d)): click(a,b); sel(v)
    nap(.2); shot('grid'); click(386,243); waitbox(False); nap(.3)
def saveas(n):
    f=f'{C}/D/{n}'
    if os.path.exists(f): raise Lost('exists: '+n)
    men('rys','saveas'); waitbox(); nap(.2); typ('C:\\D\\'+n); key('Return'); nap(.9)
    if not os.path.exists(f): lost('NOT SAVED: '+n)
def dump(n,s=False):
    r=subprocess.run(['python3','-I',D+'/tools/mcdump.py',f'{C}/D/{n}',*(['-s'] if s else [])],capture_output=True,text=True); return r.stdout+r.stderr
V[:]=[23.5,961.7,8.827]                               # the view of the film: 10 to 160 across, 4 to 102 up
DB=dict(H=(129,98),V=(178,98),P=(129,130),A=(178,130),C=(225,130),D=(129,162),D2=(161,162),R=(193,162),R2=(225,162),above=(145,191),tol=(193,344),fit=(225,344),dsign=(193,360),rsign=(225,360),eddi=(210,408))
def dimbox(): tool(L[12]); waitbox(); nap(.3)
def dim(b,*p): dimbox(); click(*DB[b]); nap(.4); g(*p)
def dset(*b):
    dimbox()
    for i in b: click(*DB[i]); nap(.2)
    key('Escape'); nap(.3)
def tol(a,b,which='tol'):
    dimbox(); click(*DB[which]); nap(.6); click(310,327); sel(a); click(310,347); sel(b); nap(.3); shot('tol'); click(208,377); nap(.4); key('Escape'); nap(.3)
def txtset(h):
    tool(L[8]); waitbox(); nap(.3); click(398,144); sel(h); nap(.2); shot('txt'); click(274,362); nap(.4)
def view():                                           # the film's view: a window from 10,102 to 160,4 in the first view
    click(*ZWIN); nap(.3); click(152,540); nap(.3); click(719,910); nap(.7)
