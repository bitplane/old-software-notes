# mc.py - works MegaCAD on the hidden display :541 with the mouse and keyboard (run in the box)
import subprocess,time,os
D=os.path.expanduser('~/work/megacad'); C=D+'/box/pfx2/drive_c'; ENV=dict(os.environ,DISPLAY=':541')
def x(*a): subprocess.run(['xdotool',*map(str,a)],env=ENV,check=True)
def nap(s): time.sleep(s)
def key(*k):
    for i in k: x('key',i); nap(.1)
def typ(s): x('type','--delay','20','--',s); nap(.08)
def move(*p): x('mousemove',*p); nap(.08)
def click(px,py=None,b=1):
    if py is None: px,py=px
    move(px,py); x('click',b); nap(.18)
def rclick(*p): click(*p,b=3)
def shot(n,crop=None): subprocess.run(['import','-display',':541','-window','root',*(['-crop',crop,'+repage'] if crop else []),'+dither','-colors','200',f'PNG8:{D}/shots/{n}.png'])
def sel(s): key('Home','shift+End'); typ(str(s))      # replaces what is in a field
def xy(a,b): sel(a); key('Tab'); sel(b); key('Return'); nap(.35)   # the keyboard position box, when it is open
MB=dict(rys=25,edit=73,mak=115,ele=164,zoom=217,fun=264,db=306,wla=343,sia=391,setup=435,sch=485,q=524)
MY=dict(rys=dict(kas=73,new=99,load=116,ins=133,save=150,saveas=167,extr=184,look=201,print=227,psetup=244,dos=270,quit=296),
 mak=dict(manag=56,kas=73,new=99,load=116,ins=133,save=150,saveas=167,extr=184,look=201,rpnt=227,strt=244,dbinfo=261),
 fun=dict(kas=56,layer=73,group=90,info=107,txtcfg=124,editor=141), setup=dict(savparm=56,settings=73,layout=90,txtsets=107),
 ele=dict(text=56,block=73,dim=90,hatch=107), sch=dict(pic=56,meta=73,mcad=90,ole=107,insert=124))
def men(m,y=None):                                    # opens a menu, and takes an item by name
    click(MB[m],37); nap(.35)
    if y: click(MB[m]+20,MY[m][y] if isinstance(y,str) else y); nap(.7)
def hov(tag,pts,crop='900x34+90+734'):               # the hints of many buttons in one picture
    a=[]
    for i,p in enumerate(pts):
        move(p[0]+3,p[1]+3); move(*p); nap(.35); n=f'h_{tag}{i:02d}'; shot(n,crop); a.append(f'{D}/shots/{n}.png')
    subprocess.run(['montage',*a,'-tile','2x','-geometry','620x24!+0+1',f'PNG8:{D}/shots/hh_{tag}.png'])
L=[(22,69+46*i) for i in range(16)]; R=[(67,69+46*i) for i in range(16)]   # the two columns of buttons
P0=(500,400)                                          # where the pointer rests; the position box opens round it
def kb():                                             # keyboard mode
    move(*P0); key('k'); nap(.45)
def cancel(n=3):
    for _ in range(n): rclick(*P0)
    nap(.15)
def pick(bx,p):                                       # a picker of the bar at the top
    click(bx,53)
    if not waitbox(t=2): click(bx,53); waitbox(t=2)
    nap(.15); click(*p); waitbox(False,t=2); nap(.1)
def attr(G=None,L=None,P=None,W=None,S=None,C=None):  # '#' = back to the default of each kind (a colour has no such button)
    if G is not None: pick(128,(144,424) if G=='#' else (120+32*(G%8),98+16*(G//8)))
    if L is not None: pick(203,(144,424) if L=='#' else (120+32*(L%8),98+16*(L//8)))
    if P is not None: pick(278,(293,105) if P=='#' else (252+51*((P-1)//8),130+16*((P-1)%8)))
    if W is not None: pick(353,(351,105) if W=='#' else (351,131+16*(W-1)))
    if S is not None: pick(433,(433,105) if S=='#' else (409+47*((S-1)//7),146+16*((S-1)%7)))
    if C is not None: click(635+25*(C-1),53); nap(.2)
def tool(p): click(*p); nap(.35)
def line(*pts):
    tool(R[0]); kb(); [xy(*p) for p in pts]; key('Escape'); nap(.2); cancel(2)
def saveas(n,d='C:\\F\\'):
    f=f'{C}/F/{n}'
    if os.path.exists(f): raise SystemExit('exists: '+n)
    men('rys','saveas'); typ(d+n); key('Return'); nap(.9)
    if not os.path.exists(f): shot('failed'); raise SystemExit('NOT SAVED: '+n)
def new():
    men('rys','new'); nap(.4)
def text(s,*ps):                                      # one line of text, at one or more places
    tool(L[9]); nap(.2); key('Home','shift+End'); typ(s); key('Return'); nap(.4); kb(); [xy(*p) for p in ps]; key('Escape'); nap(.2); rclick(*P0); nap(.3); key('Escape'); nap(.2); cancel(1)
def block(ls,p):                                      # a block; never leave its editor with Esc, it hangs
    tool(L[10]); nap(.3)
    for i,s in enumerate(ls):
        if i: key('Return')
        typ(s)
    nap(.1); click(120,341); nap(.5); kb(); xy(*p); key('Escape'); nap(.2); rclick(*PC); nap(.5); click(168,341); nap(.3); cancel(1)
PC=(100,70)                                           # boxes opened from here sit at the left edge
def new():
    men('rys','new'); nap(.4); click(511,418); nap(.3)
DB=dict(H=(105,98),V=(154,98),S=(201,98),P=(105,130),A=(154,130),C=(201,130),D=(105,162),D2=(137,162),R=(169,162),R2=(201,162),
 above=(121,191),below=(121,217),broken=(121,243),single=(186,191),chain=(186,217),base=(186,243),
 fill=(169,280),half=(201,280),hollow=(169,296),circle=(201,296),slash=(169,312),tick=(201,312),dot1=(169,328),dot2=(201,328),
 tol=(169,344),fit=(201,344),dsign=(169,360),rsign=(201,360),edpo=(186,376),edat=(186,392),eddi=(186,408))
def dim(b):
    tool(L[12]); nap(.2); click(*DB[b]); nap(.4)
def many(*n,crop='640x440+0+40',t=4,out='mm'): subprocess.run(['tools/mont',out,crop,*n],cwd=D,env=dict(ENV,T=str(t)))
def px(X,Y): return (round(90+3.78*X),round(734-3.78*Y))   # where a point of the drawing is on the screen, in the first view (1:1)
def pts(t,*ps,end=2):                                 # a tool that only wants points
    tool(t); kb(); [xy(*p) for p in ps]; key('Escape'); nap(.2); cancel(end)
def dimp(b,*ps):
    dim(b); kb(); [xy(*p) for p in ps]; key('Escape'); nap(.2); rclick(*PC); nap(.3); key('Escape'); nap(.2); cancel(1)
def arcs(t,ps,on,end=3):                              # points, then a click on the part of the circle that is wanted
    tool(t); kb(); [xy(*p) for p in ps]; click(*px(*on)); nap(.4); key('Escape'); nap(.2); cancel(end)
def ngon(n,r,a,c):
    tool(R[6]); nap(.3); sel(n); key('Tab'); sel(r); key('Tab'); sel(a); key('Return'); nap(.4); kb(); xy(*c); key('Escape'); nap(.2); rclick(*PC); nap(.3); key('Escape'); cancel(1)
def ngon(n,r,a,c,d):                                  # d: a point in the direction of the first corner
    tool(R[6]); nap(.3); sel(n); key('Tab'); sel(r); key('Tab'); sel(a); key('Return'); nap(.4); kb(); xy(*c); xy(*d); key('Escape'); nap(.2); rclick(*PC); nap(.3); key('Escape'); cancel(1)
def held(p,q):                                        # some menus stay open only while the button is held
    move(*p); x('mousedown',1); nap(.45); move(*q); nap(.2); x('mouseup',1); nap(.4)
PL=dict(line=529,tan=549,two=569,centre=589,dir=609,angle=629,left=649,right=669,close=689,back=709)
def piece(k): held((330,757),(293,PL[k]))
def piece(k,v=None):                                  # what the next piece of an outline is; the middle button keeps the box open
    click(330,757,b=2); nap(.4)
    if v is not None: click(395,PL[k]); sel(v)
    click(293,PL[k]); nap(.3)
def kpts(*ps): kb(); [xy(*p) for p in ps]; key('Escape'); nap(.2)
def steps(*s):                                        # ('c',X,Y) click there, ('k',X,Y) type it
    for a,X,Y in s:
        if a=='c': click(*px(X,Y)); nap(.35)
        else: kb(); xy(X,Y); key('Escape'); nap(.25)
def dimend(): rclick(*PC); nap(.35); key('Escape'); nap(.2); cancel(1)
import hashlib
def look(crop): return hashlib.md5(subprocess.run(['import','-display',':541','-window','root','-crop',crop,'+repage','rgb:-'],capture_output=True).stdout).hexdigest()
HOME=D+'/home.txt'
def ishome():
    move(960,600); nap(.12); return look('88x640+1+46')+look('520x18+4+29')==open(HOME).read()
def home():                                           # back to the main buttons, whatever was open (not for the text editor)
    for i in range(9):
        if ishome(): return
        if i%2==0: key('Escape')
        else: rclick(*PC)
        nap(.25)
    shot('lost'); raise SystemExit('cannot get back to the main buttons')
def dimend(): home()
def state(): return look('30x30+8+54')+look('30x30+8+468')+look('520x18+4+29')   # insides of two buttons, and the menu bar
def ishome():
    move(960,600); nap(.12); return state()==open(HOME).read()
def boxopen():                                        # a box is open when the title bar of the program is grey
    return subprocess.run(['import','-display',':541','-window','root','-crop','1x1+700+13','+repage','rgb:-'],capture_output=True).stdout[:3]==b'\x80\x80\x80'
def waitbox(on=True,t=3):
    e=time.time()+t
    while time.time()<e:
        if boxopen()==on: nap(.1); return True
        nap(.08)
    return False
def kb():
    move(*P0); key('k')
    if not waitbox(t=1.5):
        key('k')
        if not waitbox(t=2): shot('lost'); raise SystemExit('no position box')
def xy(a,b):
    if not waitbox(): shot('lost'); raise SystemExit(f'position box closed before {a},{b}')
    sel(a); key('Tab'); sel(b); key('Return'); nap(.35)
def new():
    home(); men('rys','new')
    if waitbox(t=1.2):
        nap(.2); click(511,418)
        if not waitbox(False,t=2): shot('lost'); raise SystemExit('the save question is still there')
    nap(.3); home()
def pat(col,row,scale=None,angle=None,pages=0):       # opens the hatch box and takes a pattern: col 0-3, row 0-2 of what is shown
    tool(L[11]); waitbox(); nap(.3)
    if scale is not None: click(210,333); sel(scale)
    if angle is not None: click(210,361); sel(angle)
    for _ in range(pages): click(340,250); nap(.15)
    click(133+56*col,100+64*row); nap(.4)
def home():                                           # back to the main buttons (not for the text editor)
    for i in range(12):
        if ishome(): return
        if i%2==0: key('Escape')
        else: rclick(500,300)
        nap(.45)
    shot('lost'); raise SystemExit('cannot get back to the main buttons')
def dbinfo(*lines):                                   # the parts-list text of a macro; leave the editor only with its own O.K.
    men('mak','dbinfo'); waitbox(); nap(.3); move(*PC); key('ctrl+Home')
    for _ in range(30): key('Delete')
    for i,l in enumerate(lines):
        if i: key('Return')
        typ(l)
    nap(.2); shot('dbinfo'); click(121,341); nap(.6)
def savemac(name):
    home(); men('mak','saveas'); waitbox(); nap(.4); shot('savemac'); typ('C:\\F\\'+name); key('Return'); nap(1)
def insmac(name,places,which='mak',path='C:\\F\\'):   # places = (x,y,angle,scale); the file is picked anew for each
    for X,Y,A,S in places:
        home(); men(which,'ins'); waitbox(); nap(.4); typ(path+name); key('Return'); nap(.9)
        if not boxopen(): shot('lost'); raise SystemExit('no insert box')
        click(215,125); sel(A); click(215,178); sel(S); shot('ins'); click(120,208); waitbox(False); nap(.3)
        kb(); xy(X,Y); nap(.3); home()
def insmac(name,places,which='mak',path='C:\\F\\'):   # places = (x,y,angle,scale)
    for X,Y,A,S in places:
        home(); men(which,'ins'); waitbox(); nap(.4); typ(path+name); key('Return'); nap(.9)
        if not boxopen(): shot('lost'); raise SystemExit('no insert box')
        click(215,125); sel(A); click(215,178); sel(S); shot('ins'); click(120,208); waitbox(False); nap(.3)
        kb(); xy(X,Y); nap(.3); click(59,91); nap(.6); shot('placed'); home()   # "Makro O.K.?" - tak
def names(kind,d):                                    # kind 'layer' or 'group'; the box is already in its list-of-names view
    home(); men('fun',kind); waitbox(); nap(.4)
    for n,s in d.items(): click(288,98+16*n); nap(.15); typ(s)
    nap(.2); shot('names'); click(378,425); nap(.4); home()
def names(kind,d):                                    # '' clears a name
    home(); men('fun',kind); waitbox(); nap(.4)
    for n,s in d.items():
        click(288,98+16*n); nap(.15); key('Home','shift+End','Delete')
        if s: typ(s)
    nap(.2); shot('names'); click(378,425); nap(.4); home()
def names(kind,d):                                    # '' clears a name. The pickers in the top bar follow the view of these boxes, so go back to numbers
    home(); men('fun',kind); waitbox(); nap(.4); click(283,400); nap(.4)
    for n,s in d.items():
        click(288,98+16*n); nap(.15); key('Home','shift+End','Delete')
        if s: typ(s)
    click(288,98+16*12); nap(.2); shot("names"); click(197,400); nap(.4); shot('names2'); click(378,425); nap(.4); home()
def home():                                           # back to the main buttons (not for the text editor)
    for i in range(14):
        if ishome(): return
        if boxopen(): key('Escape')
        else: rclick(500,300) if i%4<3 else key('Escape')
        for _ in range(5):
            nap(.12)
            if state()==open(HOME).read(): return
    shot('lost'); raise SystemExit('cannot get back to the main buttons')
def line(*ps): tool(R[0]); kb(); [xy(*p) for p in ps]; key('Escape'); home()
def pts(t,*ps,end=2): tool(t); kb(); [xy(*p) for p in ps]; key('Escape'); home()
def arcs(t,ps,on,end=3): tool(t); kb(); [xy(*p) for p in ps]; key('Escape') if boxopen() else None; click(*px(*on)); nap(.4); home()
def spline(e,*ps):                                    # e: the Epsilon it asks for at the end
    tool(R[7]); nap(.3); kpts(*ps); rclick(500,300); waitbox(); nap(.2); sel(e); key('Return'); nap(.5); home()
TF=dict(h=144,w=164,gap=184,la=205,a=225,ls=245); TT=dict(box=(150,156),italic=(150,182),bold=(150,208),strike=(150,234),under=(150,260),vert=(196,210))
def txtset(*toggle,**f):                              # the text settings: fields by name, and buttons to press once
    home(); tool(L[8]); waitbox(); nap(.3)
    for k,v in f.items(): click(374,TF[k]); sel(v)
    for t in toggle: click(*(TT[t] if isinstance(t,str) else t)); nap(.15)
    nap(.1); shot('txt'); click(250,362); nap(.4); home()
def text(s,*ps):
    home(); tool(L[9]); waitbox(); nap(.2); key('Home','shift+End'); typ(s); shot('tx'); key('Return'); nap(.5); kb(); [xy(*p) for p in ps]; key('Escape'); home()
def block(ls,p):                                      # a text block; leave its editor only with its own buttons
    home(); tool(L[10]); waitbox(); nap(.4); move(*PC)
    for i,s in enumerate(ls):
        if i: key('Return')
        typ(s)
    nap(.1); shot('blk'); click(120,341); nap(.6); kb(); xy(*p); key('Escape'); nap(.3); rclick(*PC); waitbox(t=1.5); nap(.4)
    if boxopen(): click(168,341); nap(.4)
    home()
def ready():                                          # after a restart: chain mode of the position box off
    global HOME
    home(); tool(R[0]); kb(); click(500,384); nap(.2); shot('chain'); key('Escape'); home()
def dset(*bs):                                        # press buttons of the dimension box and leave it
    home(); tool(L[12]); waitbox(); nap(.2)
    for b in bs: click(*DB[b]); nap(.2)
    shot('dset'); key('Escape'); nap(.3); home()
def dim(b): home(); tool(L[12]); waitbox(); nap(.2); click(*DB[b]); nap(.4)
def dimp(b,*ps): dim(b); kb(); [xy(*p) for p in ps]; key('Escape') if boxopen() else None; home()
def tol(which,a,b='',pm=False):                       # 'tol' or 'fit'; a and b: upper and lower
    home(); tool(L[12]); waitbox(); nap(.2); click(*DB[which]); nap(.6)
    click(284,327); sel(a); click(284,347); sel(b) if b else key('Home','shift+End','Delete')
    if pm: click(129,377)
    nap(.2); shot('tol'); click(184,377); nap(.4); key('Escape'); home()
def hatch(pt,holes=(),**k):                           # hatches the area round a point; holes: points inside them
    home(); pat(**k); shot('hbox'); click(*L[8]); nap(.3); click(*px(*pt)); nap(.7)
    for h in holes: click(*px(*h)); nap(.5)
    rclick(500,300); nap(.7); home()
def edit(p): home(); click(MB['edit'],37); nap(.5); tool(p); nap(.3)   # a tool of the edit palette
def picks(*ps):                                       # single picks, then "enough"
    click(*L[0]); nap(.25)
    for p in ps: click(*px(*p)); nap(.45)
    rclick(500,300); nap(.5)
def copies(n):                                        # the box after move, mirror, rotate and scale: 0 moves, 1 copies, more repeats
    nap(.8); waitbox(); shot("nbox"); sel(n); shot("nbox2"); key('Return'); nap(.5); home()
def hand(click_=.7,key_=.25,letter=110):              # from here on at the speed of a person: a pause after each click and key, slower typing
    global x,HAND0; x0=x; HAND0=time.time()
    def x(*a):
        if a[0]=='type': a=('type','--delay',str(letter),*a[3:])
        x0(*a)
        if a[0]=='click': time.sleep(click_)
        if a[0]=='key': time.sleep(key_)
def lap(s): print(f'{time.time()-HAND0:6.0f} s  {s}',flush=True)

def opendwg(n,d='C:\\F\\'):                            # Rysunek, Wczytanie
    home(); men('rys','load'); waitbox(t=1.5)
    if not boxopen(): shot('lost'); raise SystemExit('no load box')
    nap(.3); typ(d+n); key('Return'); nap(1)
    if boxopen(): shot('lost'); raise SystemExit('box after load '+n)

def ready():                                          # chain mode of the position box off, whatever it was
    import hashlib
    home(); tool(R[0]); kb(); nap(.2)
    th=['-crop','136x20+432+374','+repage','-threshold','40%','-depth','8','gray:-']
    png=subprocess.run(['import','-display',':541','-window','root','png:-'],capture_output=True).stdout
    live=subprocess.run(['convert','png:-',*th],input=png,capture_output=True).stdout
    on=subprocess.run(['convert',D+'/fine/chain-on.png',*th],capture_output=True).stdout
    assert on and len(on)==len(live)
    diff=sum(a!=b for a,b in zip(live,on)); print('chain: pixels differing from ON',diff,flush=True)
    if diff<8: click(500,384); nap(.6); print('chain mode was on, now off')
    nap(.4); shot('chain'); key('Escape'); home()
