"""cy.py - works CYCAS 2.08 by the names of its buttons. Positions are for a 1280x960 screen with the window maximised.
Drawing positions are typed: a, X Y, Return. The view is always 1:100 with the origin in the middle, unless view() says otherwise."""
import os,sys,time,subprocess
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import h
B=os.path.expanduser('~/tmp/cycas-learn'); DR=B+'/work/home/.cycas2/draw/'
h.SPEED=float(os.environ.get('SPEED','8'))
M=dict(line=(1115,67),circle=(1220,67),wall=(1115,96),opening=(1220,96),dim=(1115,125),text=(1220,125),room=(1115,154),pattern=(1220,154),d3=(1115,183),unit=(1220,183),edit=(1115,212),symbol=(1220,212))
def P(x,y): return (1066+x,22+y)
F={ # button places in each list, from tools' contact sheet
'line':dict(line=(100,244),x=(40,273),y=(108,273),a=(175,273),parallel=(60,334),ppoint=(160,334),orthogonal=(100,363),frame=(50,424),distance=(150,424),npolygon=(100,453),join=(100,514),jline=(60,543),jarc=(160,543),attach=(100,604),extend=(100,633),erase=(100,662),delpart=(100,691),cut=(100,720),delete=(100,785)),
'circle':dict(circle=(100,244),c3=(100,273),arc=(100,339),a3=(100,368),parallel=(100,434),ppoint=(100,463),erase=(100,529),ellipse=(100,595),eframe=(100,624),spline=(100,690),dissolve=(100,719),delete=(100,785)),
'wall':dict(wall=(100,244),axis=(100,273),side=(100,302),angle=(100,331),box=(18,395),pick=(200,395),connect=(100,459),connall=(100,488),separate=(100,552),sepall=(100,581),join=(100,645),attach=(100,674),extend=(100,703),erase=(100,732),height=(100,796),delete=(100,861)),
'opening':dict(opening=(100,244),obox=(18,273),opick=(200,273),ofix=(18,302),owidth=(100,302),door=(100,363),dbox=(18,392),dpick=(200,392),dfix=(18,421),dwidth=(100,421),window=(100,482),wbox=(18,511),wpick=(200,511),wfix=(18,540),wwidth=(100,540),aopening=(100,626),adoor=(100,655),awindow=(100,684),aheight=(100,713),dissolve=(100,765),remove=(100,794),delete=(100,861)),
'dim':dict(dim=(100,244),d0=(100,273),d90=(100,302),auto=(100,331),plus=(35,397),minus=(98,397),height=(165,397),radius=(50,463),diameter=(150,463),angle=(50,492),heights=(150,492),box=(18,558),pick=(200,558),value=(100,649),move=(100,678),size=(100,707),style=(100,736),original=(100,788),delete=(100,861)),
'text':dict(text=(100,244),t0=(100,273),t90=(100,302),box=(18,359),pick=(200,359),left=(18,442),right=(18,473),centered=(18,504),justified=(18,535),sizefield=(80,623),content=(100,710),format=(100,739),size=(100,768),style=(100,797),delete=(100,861)),
'room':dict(polygon=(100,306),area=(100,335),aplus=(25,431),apolygon=(120,431),bplus=(25,460),aarea=(120,460),box=(18,531),pick=(200,531),description=(100,622),number=(100,651),factor=(100,680),height=(100,709),inscription=(100,738),position=(100,790),delete=(100,861)),
'pattern':dict(polygon=(100,311),area=(100,340),apolygon=(100,441),aarea=(100,470),box=(18,546),pick=(200,546),pattern=(100,642),angle=(100,671),space=(100,700),origin=(100,729),dissolve=(100,781),delete=(100,861)),
'd3':dict(nw=(28,244),n=(68,244),ne=(110,244),w=(28,273),plan=(68,273),e=(110,273),sw=(28,302),s=(68,302),se=(110,302),persp=(68,331),render=(168,244),wire=(168,273),hidden=(168,302),camera=(45,386),angle=(103,386),change=(160,386),light=(100,415),lalter=(45,444),lbox=(103,444),lpick=(200,444),line=(100,499),polygon=(100,528),prism=(100,557),cuboid=(100,586),tube=(100,615),mbox=(24,695),mpick=(196,695),malter=(100,724),delete=(100,785)),
'unit':dict(gable=(100,244),ceiling=(100,314),beam=(100,343),pillar=(100,413),rpillar=(100,442),stair=(100,512),profile=(100,582),mbox=(24,677),mpick=(196,677),malter=(100,706),delete=(100,785)),
'edit':dict(move=(100,244),copy=(100,304),multi=(100,333),series=(100,393),polar=(100,422),rplus=(18,482),rotate=(100,482),mplus=(18,511),mirror=(100,511),stretch=(100,571),alter=(100,631),pen=(100,660),line=(100,689),delete=(100,749)),
'symbol':dict(load=(100,244),save=(100,273),remove=(100,302),lnew=(100,415),lremove=(100,444),create=(100,562),ungroup=(100,591),cut=(100,709),copy=(100,738),paste=(100,767),delete=(100,861)),
}
S,CX,CY=100,0.0,0.0
def w(t=.15): time.sleep(t)
def click(x,y,b=1): h.move(x,y); h.press(b,.05); w(.12)
def menu(m): click(*M[m]); w(.15)
def do(m,f=None):
    menu(m)
    global LAST; LAST=(m,f)
    if f: click(*P(*F[m][f])); w(.15)
def ret(n=1):
    for _ in range(n): h.key('Return'); w(.12)
def typ(s): h.typ(str(s)); w(.05)
def val(s): typ(s); ret()
def at(*p): h.key('a'); w(.15); val(' '.join(f'{v:g}' for v in p))
def rel(k,v): h.key({'r':'Right','l':'Left','u':'Up','d':'Down'}.get(k,k)); w(.12); val(f'{v:g}')
def px(x,y): k=3750/S; return 534+(x-CX)*k, 461-(y-CY)*k
def pick(x,y): click(*px(x,y)); w(.1)
def view(s=100):
    global S
    steps=[500,200,100,50,20,10,5,2,1]; click(573,917); w(.35); click(573,917); w(.35)
    for _ in range(steps.index(s)): click(531,917); w(.25)
    S=s
def proj(y): click(1101,37); w(.3); click(1096,y); w(.6)
def new():
    proj(339); click(572,1018-510+0); w(.3)
def blank():
    shot('blank','20,40,1030,840'); r=subprocess.run(['identify','-format','%k',B+'/shots/blank.png'],capture_output=True,text=True).stdout
    return r.strip()=='1'
def win(name): return subprocess.run(['xdotool','search','--onlyvisible','--name',name],env=dict(os.environ,DISPLAY=':571'),capture_output=True,text=True).stdout.split()
def menuwin(y,name):
    for i in range(4):
        w(.2); proj(y)
        for _ in range(8):
            if win(name): return w(.1)
            w(.1)
        shot('lost%d'%i); h.key('Escape'); w(.3)
    raise SystemExit('no window '+name)
def load(n):
    menuwin(99,'Load Drawing|Option request')
    if win('Option request'): click(572,508); w(.6)
    assert win('Load'),'no load window'
    click(640,636); h.key('Control_L+a'); h.key('Control_L+k'); typ(n); ret(); w(.8)
def shot(n,crop=None): h.shot(n+(','+crop if crop else ''))
def esc(): h.key('Escape'); w(.2)
def tab(): h.key('Tab'); w(.3)
def line(*a): at(*a[:2]); at(*a[2:4]); ret()
def ok(): click(*P(*SEL['ok']))
SEL={}
def pen(n): h.key('F%d'%(n+1)); w(.15)
def style(n): h.key('Shift_L+F%d'%(n+1)); w(.15)
_n=[0]
def bar(label=''):  # the help bar and the input box, for a strip of pictures
    shot('bar%02d'%_n[0],'0,932,860,28'); _n[0]+=1
def bars(name):
    subprocess.run('convert '+' '.join('bar%02d.png'%i for i in range(_n[0]))+f' -append {name}.png',shell=True,cwd=B+'/shots'); _n[0]=0
def wins(): 
    r=subprocess.run(['xwininfo','-root','-tree'],env=dict(os.environ,DISPLAY=':571'),capture_output=True,text=True).stdout
    return [l.strip() for l in r.split('\n') if '"' in l and '200x200' not in l and '10x10' not in l and 'penbox' not in l and 'OPENBOX' not in l]
def field(x,y,v): click(x,y); h.key('Control_L+a'); h.key('Control_L+k'); typ(v); ret(); w(.1)
WALLNOW=[None]
def wall(x1,y1,x2,y2): at(x1,y1); at(x2,y2); ret()
OPN=dict(o=('obox',329,[1],(124,153,215,244),620),d=('dbox',296,[2],(124,153,182,211),587),w=('wbox',296,[3],(124,153,182,211),587))
def opening(k,wx,wy,x,y,tx,ty,ox,oy,lx=None,ly=None):  # wall picked at wx,wy; start x,y; towards tx,ty; outer side ox,oy; leaf lx,ly
    do('opening',dict(o='opening',d='door',w='window')[k]); pick(wx,wy); at(x,y); ret(); pick(tx,ty); pick(ox,oy)
    if k=='d': pick(lx,ly)
def xd(*a): return subprocess.run(['xdotool',*map(str,a)],env=dict(os.environ,DISPLAY=':571'),capture_output=True,text=True).stdout.split()
def dialog(m,f,title):  # opens a dialog box by its ? button, or brings it to the front
    for i in range(5):
        if not win('^'+title): do(m,f)
        for _ in range(10):
            g=win('^'+title)
            if g: xd('windowactivate','--sync',g[0]); w(.25); return g[0]
            w(.1)
    raise SystemExit('no dialog '+title)
def shut(title):
    for i in range(8):
        g=win('^'+title)
        if not g: return
        xd('windowactivate','--sync',g[0]); h.key('Alt_L+F4'); w(.2)
    raise SystemExit('will not close '+title)
def opt(x,y,cur,new,mx=17):  # option menu: held down, moved to the item and let go
    h.move(x,y); h.btn(1,1); w(.3); h.move(mx,y+27*(new-cur)); w(.2); h.btn(1,0); w(.25)
TIT=dict(o='Opening',d='Door',w='Window')
def wallset(t=None,b=None,ht=None):
    dialog('wall','box','Wall')
    for y,v in ((124,t),(153,b),(181,ht)):
        if v is not None: field(47,y,v)
    shot('wallbox','0,0,240,420'); shut('Wall')
import json
SF=B+'/state.json'
def state(): 
    try: return json.load(open(SF))
    except Exception: return {}
def remember(k,v): s=state(); s[k]=v; json.dump(s,open(SF,'w'))
def openset(k,sym=None,base=None,height=None,sw=None,sd=None):
    b,y,_,ys,close=OPN[k]; cur=state().get('sym'+k,dict(o=1,d=2,w=3)[k]); dialog('opening',b,TIT[k])
    for f,v in zip(ys,(base,height,sw,sd)):
        if v is not None: field(47,f,v)
    if sym and sym!=cur: opt(60,y,cur,sym); remember('sym'+k,sym)
    shot('open_'+k,'0,0,220,640'); shut(TIT[k])
def restart():
    subprocess.run([B+'/tools/stop']); 
    if os.path.exists(SF): os.remove(SF)
    subprocess.run([B+'/tools/run'],env=dict(os.environ,WM='1')); w(1)
    for _ in range(30):
        if win('Cycas 2.08'): break
        w(.2)
    shut('Cycas 2.08'); xd('windowactivate','--sync',win('CYCAS  File')[0]); h.move(640,18); h.press(1,.05); h.press(1,.05); w(1)
    shot('start')
def yes(name='Option request'):
    g=win(name)
    if not g: return False
    o=dict(l.split('=') for l in xd('getwindowgeometry','--shell',g[0]) if '=' in l); x,y,ww,hh=(int(o[k]) for k in('X','Y','WIDTH','HEIGHT'))
    click(x+ww*.28,y+hh-46); w(.3); return True
def clear():  # New, with Yes if it asks, until the sheet is empty
    for i in range(5):
        h.key('Escape'); proj(339)
        for _ in range(6):
            if yes(): break
            w(.1)
        w(.3); click(877,931); h.move(1160,20); w(.3)
        if blank(): return
        shot('notblank'); print('not blank',i)
    raise SystemExit('cannot clear')
def save(n):
    p=DR+n; old=os.path.exists(p) and os.stat(p).st_mtime_ns
    menuwin(126,'Save Drawing')
    click(640,636); h.key('Control_L+a'); h.key('Control_L+k'); typ(n); ret(); w(.4); yes()
    for _ in range(20):
        if os.path.exists(p) and os.stat(p).st_mtime_ns!=old: break
        w(.1)
    else: raise SystemExit('not saved '+n)
    print('saved',n,os.path.getsize(p))
def load(n):
    menuwin(99,'Load Drawing|Option request'); yes(); w(.3)
    for _ in range(10):
        if win('Load Drawing'): break
        w(.1)
    click(640,636); h.key('Control_L+a'); h.key('Control_L+k'); typ(n); ret(); w(.8)
SEL=dict(active=(20,299),passive=(20,330),switch=(20,361),range=(20,422),element=(20,453),opening=(20,484),group=(20,515),point=(20,546),all=(100,610),last=(100,639),fbox=(18,696),filter=(120,696),cancel=(100,756),ok=(100,785))
def sel(n): click(*P(*SEL[n])); w(.15)
def elems(*ps):  # pick elements at these places, then OK
    for p in ps: pick(*p)
    sel('ok')
def points(x1,y1,x2,y2): sel('point'); pick(x1,y1); pick(x2,y2); 
_load=load
def load(n,s=100): _load(n); view(s)
FONTS=['Barker','Filled_1','Filled_2','Filled_3','Filled_4','Filled_5','Filled_6','Freihand','Outline','Rund','RundProp','Simpel','SimpelProp']
def combo(x,y,i,first=30):  # drop-down list by its arrow at x,y: item i, 23 pixels apart
    h.move(x,y); h.btn(1,1); w(.4); h.move(x-160,y+first+23*i); w(.3); h.btn(1,0); w(.4)
def textset(font=None,size=None,width=None,space=None,lines=None):
    if font or width or space or lines:
        dialog('text','box','Text')
        for y,v in ((124,lines),(153,width),(181,space)):
            if v is not None: field(47,y,v)
        if font: combo(223,264,FONTS.index(font))
        shot('textbox','0,0,260,640'); shut('Text')
def textsize(tens,tenths):  # 1.0 plus so many tens and tenths, by the arrows
    menu('text'); click(1267,651,3)
    for i in range(tens): click(1267,639,2)
    for i in range(tenths): click(1267,639)
def poly(*p):  # polygon: each point typed and confirmed, closed on the first one
    for q in p+p[:1]: at(*q); ret()
def reval(v): h.key('Control_L+a'); h.key('Control_L+k'); val(v)   # answer a question that has the old value in it
TABS=dict(pen=43,line=76,view=109,input=142,dim=175,local=208,print=241,colors=307,gui=340)
def settings(tab):
    if not win('^Settings'): proj(186); w(.6)
    xd('windowactivate','--sync',win('^Settings')[0]); w(.2); click(28,TABS[tab]); w(.3)
PATNOW=[0]
def patset(typ=None,s1=None,a1=None,s2=None,a2=None,rgb=None):
    dialog('pattern','box','Pattern')
    if typ is not None: opt(80,368,PATNOW[0],typ); PATNOW[0]=typ
    for x,s,a in ((35,s1,a1),(94,s2,a2)):
        if s is not None or a is not None:
            click(x,99); w(.2)
            if s is not None: field(60,138,s)
            if a is not None: field(60,184,a)
    if rgb:
        click(152,99); w(.2)
        for y,v in zip((223,252,281),rgb): field(420,y,v)
    shot('patbox','0,0,450,640'); shut('Pattern')
def symfile(n):
    for _ in range(20):
        if win('Symbol'): break
        w(.1)
    w(.2); click(640,636); h.key('Control_L+a'); h.key('Control_L+k'); typ(n); ret(); w(.5); yes()
def place(n,x,y,dx=None,dy=None):
    do('symbol','load'); symfile(n); at(x,y); ret()
    if dx is not None: at(dx,dy)
    ret()
EXP=B+'/work/home/export/'; os.makedirs(EXP,exist_ok=True)
def exportmenu(y): click(1101,37); w(.4); h.move(1096,246); w(.5); h.move(1165,250); w(.1); h.move(1172,y); w(.2); h.press(1,.05); w(.6)
def fileto(n,want):
    w(.4); click(640,636); h.key('Control_L+a'); h.key('Control_L+k'); typ('/w/home/export/'+n); ret(); w(.5); yes()
    for _ in range(30):
        if os.path.exists(want) and os.path.getsize(want): break
        w(.1)
    w(.4); print(n,os.path.exists(want) and os.path.getsize(want))
def eps(n):
    exportmenu(280); click(475,525); fileto(n+'.eps',EXP+n+'.eps')
def pov(n):
    exportmenu(334); shot('pov'); click(475,525); fileto(n+'.pov',EXP+n+'.pov')
def prn(n,x,y):
    proj(279); w(.4); at(x,y); ret(); w(.6); click(652,525); fileto(n+'.ps',EXP+n+'.ps')
import shutil
