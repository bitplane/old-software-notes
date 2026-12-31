# MacDraft: tools, menus, and one saved drawing at a time. Places are in inches from the page's top left corner.
from mac import *
X0,Y0=35,40
def P(a,b): return X0+72*a, Y0+72*b
TOOL=dict(arrow=68,text=86,ortho=102,line=122,rect=140,rrect=157,circle=176,arc=194,oval=212,poly=230,free=248,dup=265,stretch=283)
def tool(n,letter=0): click(6 if letter else 24,TOOL[n],.25)
def D(x1,y1,x2,y2): drag(*P(x1,y1),*P(x2,y2))
def C(a,b,t=.3): click(*P(a,b),t)
LINE=dict(inside=27,centered=42,outside=57,dash=88,w1=103,w2=117,w3=133,w4=148,w5=163,w6=178,w7=193,w8=208,plain=237,right=252,left=267,both=282,dim=297)
STYLE=dict(plain=27,bold=43,italic=59,underline=75,hollow=91,shadow=109,left=145,center=161,right=177,single=208,half=224,double=240,entered=272,upper=288,lower=304,title=320)
FONT={'9':28,'10':45,'12':63,'14':81,'18':99,'24':117,'36':135,'48':153,'72':171,'Chicago':205,'Courier':221,'Geneva':237,'Helvetica':253,'Monaco':269,'New York':285,'Palatino':301,'Symbol':317,'Times':333,'Zapf':349}
def line(n): menu(216,240,LINE[n])
def style(n): menu(130,150,STYLE[n])
def font(n): menu(175,200,FONT[n])
def fill(col,row): menu(252,251+30*col,28+15*row)      # from 0
def edit(n): item(90,n)
def arrange(n): item(345,n)
def layout(n,t=.6): item(407,n,t)
def view(n,t=.6): item(290,n,t)
def text(a,b,t): tool('text'); C(a,b); typ(t); tool('arrow')
def rect(a=1,b=1,c=3,d=2): tool('rect'); D(a,b,c,d)
def opt(k,t=.15): x('keydown','Super_L'); s(.06); x('key',k); s(.06); x('keyup','Super_L'); s(t)
def new(): cmd('n',1.2)
def close(): item(52,4,1)
def wait(p,secs=8):
    t=time.time()
    while time.time()-t<secs:
        if os.path.exists(p) and os.path.getsize(p): s(.5); return True
        s(.2)
    return False
def save(n,pict=True):
    f=f'{W}/xfer/{n}'
    for q in f,f+'.pict':
        if os.path.exists(q): os.remove(q)
    shot('drawn/'+n); cmd('s',1.3); typ(n); key('Return',.5); ok=wait(f)
    if pict: item(52,6,1.3); typ(n+'.pict'); click(305,288); key('Return',.5); ok=wait(f+'.pict') and ok
    s(.3); print(n,'ok' if ok else 'NOT SAVED',flush=True); return ok
def run(jobs,names,pict=True):
    for n in names or jobs:
        new(); jobs[n]()
        if not save(n,pict): shot('stuck'); break
        close()
import struct
def _res():
    d=open(W+'/md.rsrc','rb').read(); do,mo,_,ml=struct.unpack('>4I',d[:16]); m=d[mo:mo+ml]; tl=struct.unpack('>H',m[24:26])[0]
    for i in range(struct.unpack('>H',m[tl:tl+2])[0]+1):
        t,c,ro=struct.unpack('>4sHH',m[tl+2+8*i:tl+10+8*i])
        for j in range(c+1):
            r,_,o=struct.unpack('>hHI',m[tl+ro+12*j:tl+ro+12*j+8]); o=do+(o&0xffffff); yield t,r,d[o+4:o+4+struct.unpack('>I',d[o:o+4])[0]]
DL={}; IT={}
for t,r,b in _res():
    if t==b'DLOG': DL[struct.unpack('>h',b[18:20])[0]]=struct.unpack('>4h',b[:8])
    if t==b'DITL':
        p=2
        for i in range(struct.unpack('>h',b[:2])[0]+1):
            q=struct.unpack('>4h',b[p+4:p+12]); ln=b[p+13]; IT[r,i+1]=q,b[p+14:p+14+ln].decode('mac_roman'); p+=14+ln+(ln&1)
def dlg(ditl,*items):
    "click items of a dialog, then OK"
    s(.4)
    for n in list(items)+[1]:
        q=IT[ditl,n][0]; click(DL[ditl][1]+q[1]+7,DL[ditl][0]+(q[0]+q[2])//2,.3)
    s(.5)
def scale(n): layout(4); dlg(272,n)
def metric(n=None):
    layout(2)
    if n: layout(4); dlg(276,n)
def reshape(n): edit(11); dlg(273,n)
def desel(a=7.5,b=5.5): dbl(*P(a,b))
def pick(a,b,shift=False):
    tool('arrow')
    if shift: x('keydown','Shift_L'); s(.06)
    C(a,b)
    if shift: x('keyup','Shift_L'); s(.1)
def poly(pts,closed=False):
    tool('poly'); D(*pts[0],*pts[1])
    for q in pts[2:-1] : C(*q)
    dbl(*P(*pts[-1]))
def drop(): close(); click(113,135,1)
def windows():
    "is a drawing window open? then the menu bar has more than File on it"
    im=grab().crop((395,3,440,16)).convert('L'); return min(im.getdata())<200
def clean():
    for i in range(8):
        if not windows(): return True
        close(); click(113,135,.6)
    return not windows()
def run(jobs,names,pict=True):
    for n in names or jobs:
        if not clean(): print('cannot clear'); shot('stuck'); return
        new(); jobs[n]()
        if not save(n,pict): shot('stuck-'+n); key('Return'); key('Return')
        close()
def clean():
    for i in range(8):
        if not windows(): return True
        close()
        if windows(): click(113,135,.8)
    return not windows()
