# mt.py - works MTcad on the hidden display :481 with mouse and keyboard (run on the build machine)
import subprocess,time,os,re,sys
D=os.path.expanduser('~/tmp/mtcad-learn'); ENV=dict(os.environ,DISPLAY=':481',LOCPATH=D+'/loc',LC_ALL='ja_JP.UTF-8'); DD=D+'/box/pfx/drive_c/d'
MX=[0,18,53,81,115,162,203,237,271,306,341,375,413,457,491]; NAGS=0; FREE=(560,560)
def out(*a): return subprocess.run(list(map(str,a)),env=ENV,capture_output=True,text=True,timeout=20).stdout
def x(*a): subprocess.run(['xdotool',*map(str,a)],env=ENV,check=True,timeout=60)
nap=time.sleep
def key(*k):
    for i in k: x('key',i); nap(.1)
def typ(s):
    if s.isascii(): x('type','--delay','14','--',s)
    else:
        for c in s: x('type','--delay','60','--',c); nap(.25)
    nap(.08)
def click(p,b=1,n=1): x('mousemove',*p); nap(.05); x('click','--repeat',n,'--delay',70,b); nap(.12)
def wins():
    r=[]
    for l in out('xwininfo','-root','-tree').splitlines():
        m=re.match(r'\s+(0x\w+) "(.*?)": \("mtcw32.exe".*?(\d+)x(\d+)\+\S+\s+\+(-?\d+)\+(-?\d+)',l)
        if m and int(m[3])<1000 and '鳥瞰図(' not in m[2] and 'IsViewable' in out('xwininfo','-id',m[1]): r.append((m[2],int(m[3]),int(m[4]),int(m[5]),int(m[6])))
    return r
def nag():                                             # the shareware notice: press "try"
    global NAGS
    for t,w,h,X,Y in wins():
        if 'ご利用' in t: click((X+213,Y+170)); NAGS+=1; open(D+'/nag.log','a').write(time.strftime('%T\n')); nap(.4); return True
def dlg(name='',secs=4):                                # position of the dialog with this name
    for _ in range(int(secs*18)):
        for w in wins():
            if name in w[0] and 'ご利用' not in w[0]: return w
        nap(.05)
    shot('failed'); raise SystemExit(f'no dialog {name}: {wins()}')
def shot(n,crop='1100x800+0+0'): subprocess.run(['import','-display',':481','-window','root','-crop',crop,'+repage',f'PNG24:{D}/shots/{n}.png'],timeout=30)
def dshot(n,name=''): t,w,h,X,Y=dlg(name); shot(n,f'{w}x{h}+{max(X,0)}+{max(Y,0)}'); return t
def menu(m,*i):
    for _ in range(3):
        click((MX[m],37)); nap(.15); px,py=MX[m]+20,57+17*(i[0]-1); click((px,py)); nap(.3)
        if not nag(): return
    raise SystemExit('nag')
def sub(m,i,dx,j):                                      # a submenu: item i, then j-th line dx pixels to the right
    if m==1 and dx==160: dx=215                          # the list of recent files makes the menu wider
    for _ in range(3):
        click((MX[m],37)); nap(.15); y=57+17*(i-1); click((MX[m]+20,y)); nap(.35); x('mousemove',dx-30,y); nap(.1); click((dx,y+17*(j-1))); nap(.5)
        if not nag(): return
def right(p=FREE): click(p,3); nap(.25)
def esc(n=1):
    for _ in range(n): key('Escape'); nap(.15)
def sel(s): key('Home','shift+End'); typ(str(s))
def put(name,p,s): t,w,h,X,Y=dlg(name); click((X+p[0],Y+p[1]),1,2); key('Home','shift+End'); typ(str(s))
def press(name,p): t,w,h,X,Y=dlg(name); click((X+p[0],Y+p[1])); nap(.15)
def at(*pts):                                           # absolute positions, typed
    for p in pts:
        x('mousemove',*FREE,'key','asterisk'); t0=time.time()
        while 1:
            w=wins()
            if any('座標' in q[0] for q in w): break
            if nag(): x('key','asterisk')
            if time.time()-t0>5: shot('failed'); raise SystemExit(f'no box for a position {p} {w}')
            nap(.03)
        x('key','Home','shift+End','type','--delay','8',f'{p[0]},{p[1]}'); x('key','Return'); t0=time.time()
        while any('座標' in q[0] for q in wins()) and time.time()-t0<3: nap(.03)
        nap(.12)
def mont(o,ns,tile='4x'):
    subprocess.run(['montage',*[f'{D}/shots/{n}.png' for n in ns],'-tile',tile,'-geometry','+5+5','-background','gray',f'PNG8:{D}/shots/{o}.png'],timeout=60)
def new(): sub(1,1,150,1); nap(.4)
def ok(name): t,w,h,X,Y=dlg(name); key('Return'); nap(.4)
def new():
    esc(2); sub(1,1,160,1); nap(.3)
    for w in wins():
        if '確認' in w[0]: key('Return'); nap(.4)
    menu(1,11) if 0 else None
def confirm():
    for w in wins():
        if '確認' in w[0] or 'MTcad' == w[0] or '上書' in w[0]: key('Return'); nap(.4)
def fresh_file(f):
    p=f'{DD}/{f}'; return os.path.exists(p) and time.time()-os.path.getmtime(p)<25
def save(n,thumb=True):                                  # save the drawing in c:\d
    sub(1,1,160,7 if thumb else 6); dlg('保存'); sel(f'c:\\d\\{n}'); key('Return'); nap(.7); w=wins()
    if w: shot('w-'+n.split('.')[0]); print('after save:',w); key('Return'); nap(.5)
    if not fresh_file(n): shot('failed'); raise SystemExit('NOT SAVED '+n)
def dump(n,*a): print(n); print(out('python3','-I',D+'/tools/mtdump.py',f'{DD}/{n}',*a))
def color(n): click((575,61)); nap(.25); nag() and (click((575,61)),nap(.25)); click((541,74+int(20.3*(n-1))) if n<8 else (608,74+int(20.3*(n-8)))); nap(.2)
def ltype(n): click((621,61)); nap(.25); nag() and (click((621,61)),nap(.25)); click((661,72+17*(n-1))); nap(.2)   # 1 solid .. 5
def layer(n): click((667,61)); nap(.2); dlg('ﾚｲﾔ変更'); sel(n); key('Return'); nap(.25)
def seg(*p): menu(3,1); at(*p); right()
def opts(name,*pp):                                      # right click for the options, press these places
    right(); nag() and right(); 
    for p in pp: press(name,p)
def sheet(a=1,b=100,size=None,tall=0,frame=0):          # scale and paper; frame=1 also draws the frame at the fixed place
    menu(13,10); put('図面枠',(70,45),a); put('図面枠',(140,45),b)
    press('図面枠',(67,95) if tall else (20,95))
    if size is not None:
        t,w,h,X,Y=dlg('図面枠'); click((X+155,Y+98)); nap(.2); key('Home'); [key('Down') for _ in range(size)]; key('Return'); nap(.2)
    press('図面枠',(148,182) if frame else (60,182))
def home(): key('Home'); nap(.4)
def finish(n,*a): home(); save(n+'.dra'); dump(n+'.dra',*a)
CIR=dict(rc=(46,44),r2=(46,70),cp=(46,95),p2=(128,44),p3=(128,70),pt=(128,95)); ARC=dict(cse=(50,44),sae=(50,70),sea=(50,95),rse=(50,121),rcse=(50,146))
def circ(kind,*p,r=None):
    menu(5,1); 
    if r is not None: put('円',(80,125),r)
    press('円',CIR[kind]); at(*p)
def arc(kind,*p,r=None):
    menu(5,2)
    if r is not None: put('円弧',(140,120),r)
    press('円弧',ARC[kind]); at(*p)
def msg(n): shot(n,'700x42+0+74')
def cmd(m,i,name):                                       # choose a command and make sure its options show
    menu(m,i)
    for _ in range(3):
        t0=time.time()
        while time.time()-t0<.8:
            if any(name in w[0] for w in wins()): return
            nap(.05)
        nag(); right()
    shot('failed'); raise SystemExit('no options '+name)
def circ(kind,*p,r=None):
    cmd(5,1,'円')
    if r is not None: put('円',(80,125),r)
    press('円',CIR[kind]); at(*p)
def arc(kind,*p,r=None):
    cmd(5,2,'円弧')
    if r is not None: put('円弧',(140,120),r)
    press('円弧',ARC[kind]); at(*p)
CK=[(21,71),(21,96),(21,122),(21,147)]
def curve(kind,*p,r=None,n=None):
    cmd(3,5,'自由曲線'); press('自由曲線',CK[kind])
    if n: put('自由曲線',(45,202),n)
    if r: put('自由曲線',(135,202),r)
    press('自由曲線',(138,50)); at(*p); right(); nap(.3); esc()
def ellipse(*p,step=None):
    cmd(5,3,'楕円')
    if step: put('楕円',(40,124),step)
    press('楕円',(120,50)); at(*p)
LN=dict(none=(20,70),one=(20,89),both=(20,108),open=(83,70),closed=(83,89),dot=(83,108),start=(157,70),mid=(157,89),end=(157,108),grp=(14,139),level=(14,159),brk=(26,198),leader=(62,198),balloon=(105,198),tip=(147,198),ok=(184,198))
def lopt(*k): cmd(3,1,'単線') if 0 else menu(3,1); right(); [press('単線',LN[i]) for i in k]
def q(n,*a): home(); save(n+'.dra'); return dump(n+'.dra',*a)
def dump(n,frm=0,hd=0):
    o=out('python3','-I',D+'/tools/mtdump.py',f'{DD}/{n}').splitlines(); on=0; print(n)
    for l in o:
        if l.startswith('  ') and not l.startswith('    '):
            if hd: print(l)
        elif l[:1].isdigit(): on=int(l.split()[0])>=frm; on and print(l)
        elif on: print(l)
def q(n,frm=0,hd=0): esc(2); home(); save(n+'.dra'); dump(n+'.dra',frm,hd); shot('d-'+n)
TX=dict(text=(150,48),size=(45,106),ang=(125,106),gap=(190,106),off=(45,170),vert=(208,140),arc=(260,140),big=(303,171),ok=(303,207)); J=['lb','lm','lt','cb','cm','ct','rb','rm','rt']
def text(p,s=None,size=None,ang=None,gap=None,just=None,vert=None,font=None):
    N='文字配置'; cmd(6,1,N); t,w,h,X,Y=dlg(N)
    if s is not None: put(N,TX['text'],s)
    if size: put(N,TX['size'],size)
    if ang is not None: put(N,TX['ang'],ang)
    if gap is not None: put(N,TX['gap'],gap)
    if just is not None: click((X+118,Y+170)); nap(.15); key('Escape'); key('Home',*['Down']*J.index(just))
    if font is not None: click((X+210,Y+170)); nap(.15); key('Escape'); key('Home',*['Down']*font)
    if vert: press(N,TX['vert'])
    shot('txt',f'{w}x{h}+{X}+{Y}'); press(N,TX['ok']); at(*([p] if not isinstance(p[0],(tuple,list)) else p))
def scr(X,Y,w=29700,h=21000): return (round(93.5+X*914/w),round(768.5-Y*647/h))   # screen place, after Home with an A4 frame
def snap(n): click((11+23*(n-1),61))                      # 1 free 2 online 3 end 4 cross 5 cross/mid/end 6 mid 7 perpendicular 8 square 9 tangent 10 centre 11 grid (toolbar order)
DM=dict(single=(20,57),chain=(20,76),edit=(20,96),hv=(83,57),obl=(83,76),all=(83,96),no=(151,57),plain=(151,76),over=(151,96),dot=(235,57),arrow=(235,76),none=(235,96),level=(20,146),along=(20,165),above=(119,146),within=(119,165),narrow=(203,177),comma=(172,223),ok=(255,228))
def dopt(*k,size=None,digits=None):
    menu(7,4); right(); W='寸法線'; [press(W,DM[i]) for i in k]
    if size: put(W,(50,226),size)
    if digits is not None: put(W,(130,226),digits)
    shot('dim-dlg'); press(W,DM['ok'])
def step(p,b=1): x('mousemove',p[0]-6,p[1]-6); nap(.15); x('mousemove',*p); nap(.2); x('click',b); nap(.35)
L='ﾚｲﾔ一覧'; G='ﾚｲﾔｸﾞﾙｰﾌﾟ'
def lb(n): press(L,(27+105*(n//16),70+int(19.2*(n%16)))); nap(.2)
def openf(n):
    esc(2); sub(1,1,160,3); nap(.3)
    if any('確認' in w[0] for w in wins()): key('Return'); nap(.5)
    dlg('呼出'); sel(f'c:\\d\\{n}'); key('Return'); nap(.9)
    if wins(): print('open:',wins())
def unit(u=0,p=0):                                       # u: 0 mm 1 cm 2 m; p: 0 1, 1 0.1 ... 4 0.0001
    U='単位等設定'; menu(13,11); t,w,h,X,Y=dlg(U)
    for px,k in ((38,u),(102,p)): click((X+px,Y+68)); nap(.15); key('Escape'); key('Home',*['Down']*k); nap(.1)
    shot('unit',f'{w}x{h}+{X}+{Y}'); press(U,(60,151)); nap(.2)
def pair(n,a=1,b=100,size=None,tall=0,u=0,p=0,k=1):
    new(); unit(u,p); sheet(a,b,size,tall); color(3); f=lambda *v:tuple(round(i*k,4) for i in v)
    seg(f(1000,500),f(3000,1500)); circ('rc',f(2000,3000),r=round(500*k,4)); right(); esc(); 
    text(f(4000,1000),'Ab',size='%g,%g'%f(200,300),ang=0,gap=0,just='lb',font=0); msg('m-'+n); q(n,0,1)
def area(a,b): at(a,b)
def group(a,b): menu(8,8); at(a,b); nap(.2)
def dxfout(n):
    sub(1,8,160,2); nap(.5)
    if any('変換表' in w[0] and 'DXFOUT' not in w[0] for w in wins()): key('Return'); nap(.6)
    dlg('DXFOUT'); sel(f'c:\\d\\{n}.dxf'); key('Return'); nap(.8); w=wins()
    if w: print('dxf',n,w); shot('failed'); key('Return'); nap(.4)
    print(n,'dxf',fresh_file(n+'.dxf'))
def plot(a,b):
    sub(1,6,160,1); nap(.4); at(a,b); nap(.5); w=wins(); return w
