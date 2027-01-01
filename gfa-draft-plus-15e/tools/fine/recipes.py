from g import *
R = {}
def line(c): 
    com(); cmd(c)
BASEL = 'MA 20,20;DA 80,40'
def simple(*cmds):
    def f():
        com()
        for c in cmds: cmd(c)
    return f
def thick(t):
    def f(): com(); cmd(f'TH {t}'); cmd(BASEL); cmd('TH 0.30')
    return f
def styled(n):
    def f(): style(n); com(); cmd(BASEL); style(1)
    return f
def coded(n):
    def f(): linecode(n); com(); cmd(BASEL); linecode(1)
    return f
R.update(LBASE=simple(BASEL), W09=thick('0.90'), W45=thick('4.50'), STY3=styled(3), STY4=styled(4), CODE5=coded(5),
    NEG=simple('MA 60,40;DR -40,-20'), FAR=simple('MA 0,0;DA 1000,700'), FRAC=simple('MA 20.01,20.02;DA 80.55,40.99'),
    TINY=simple('MA 20,20;DA 20.02,20'), POLY=simple('MA 20,20;DA 80,20;DA 80,50;DA 50,60'))

# batch 2
def val(t): key('Escape', w=.2); text(t); key('Return', w=1.2)
def sides(n):
    menu('Preset',92,1.5); val(str(n))
def scale10():
    preset(IMAGE, ('type',150,89,'10')); com(); cmd('MA 0.2,0.2;DA 0.8,0.4')
    preset(IMAGE, ('type',150,89,'1'))
def inch():
    preset(IMAGE, (348,185)); com(); cmd('MA 10,10;DA 30,20'); preset(IMAGE,(268,185))
def poly(n):
    def f(): sides(n); com(); cmd('CI 50,40,20'); sides(36)
    return f
def opt(y): menu('Options', y, 1.2)
def arc3(pts):
    def f():
        opt(124)
        for p in pts: clickmm(*p)
        time.sleep(1.5); leave()
    return f
def seg(centre, r, a, b):
    def f():
        opt(92)
        drag(sx(*centre), sx(centre[0]+r, centre[1])); click(*sx(centre[0]+r, centre[1]), w=1.2)
        drag(sx(*a), sx(*b)); click(*sx(*b), w=1.5); leave()
    return f
def rnd():
    com(); cmd('MA 20,60;DA 20,20;DA 80,20')
    opt(140); val('10'); clickmm(20,40); clickmm(50,20, w=2); leave()
R.update(SCALE10=scale10, INCH=inch, HEX=poly(6), TRI=poly(3), CIRNEG=simple('CI 0,0,20'),
    ARCREV=arc3([(80,20),(50,60),(20,20)]), ARC0=arc3([(70,25),(80,40),(70,55)]),
    SEG0=seg((50,40),20,(64,26),(64,54)), ROUND=rnd)

# batch 3: Lines menu
def lop(base, item, *pts):
    def f():
        com()
        for c in base: cmd(c)
        menu('Lines', item, 1.2)
        for i,p in enumerate(pts): clickmm(*p, w=1.5)
        time.sleep(1); shot('dbg'); leave()
    return f
CROSS = ['MA 20,30;DA 80,30','MA 50,10;DA 50,50']
COLL = ['MA 20,30;DA 40,30','MA 60,30;DA 80,30']
R.update(CROSS=simple(*CROSS), BREAK=lop(CROSS,76,(35,30),(50,20)), TRIM=lop(CROSS,92,(70,30),(50,45)),
    COLL=simple(*COLL), JOIN=lop(COLL,108,(30,30),(70,30)), LENGTH=lop([BASEL],124,(74,38),(95,45)),
    PARAL=lop([BASEL],156,(50,30),(50,50)), TANG=lop(['CI 50,30,15'],172,(65,30),(95,60)),
    GUIDEX=lop([BASEL],28,(50,60)), GUIDEY=lop([BASEL],44,(100,20)))

# batch 4: Window menu, on a flag shape
FLAG = ['MA 20,20;DA 20,50;DA 45,50','DA 45,40;DA 20,40']
def flag():
    com()
    for c in FLAG: cmd(c)
    menu('Image',124,1.0); key('Return', w=1)     # harmless item: leaves command mode
def select(): drag(sx(15,55), sx(55,15), w=1.2)
def wop(item, value=None, dr=None, fix=True):
    def f():
        flag(); select(); menu('Window', item, 1.5)
        if value is not None: val(value)
        if dr: drag(sx(*dr[0]), sx(*dr[1]), w=1.2)
        if fix: press(1, w=1.5)
        shot('dbg'); leave()
    return f
def wdrag(mode):
    def f():
        flag(); menu('Window', mode, .8); select(); drag(sx(30,30), sx(70,30), w=1.2); press(1, w=1.5); leave()
        if mode != 172: menu('Window', 172, .8)
    return f
R.update(FLAG=flag, WDEL=wop(28, fix=False), WMOVE=wdrag(188), WCOPY=wdrag(172), WROT90=wop(60), WROT30=wop(76,'30'),
    WREFY=wop(124), WREFX=wop(140), WZOOM=wop(44,'2'), WSTRET=wop(92, dr=((45,20),(70,20))), WSKEW=wop(108, dr=((45,50),(60,50))))

# batch 5: Image menu, on the flag
def imove():
    flag(); menu('Image',92,1.5); key('Escape'); text('10'); key('Down'); key('Escape'); text('10'); key('Return', w=2)
def izoom(): flag(); menu('Image',140,1.5); val('2')
def irot(): flag(); menu('Image',156,2.5)
def iempty(): flag(); menu('Image',108,1.5); click(267,232,w=1.5)
R.update(IMOVE=imove, IZOOM=izoom, IROT=irot, IDELETE=iempty)

# batch 6: text
def cs(*c): preset(CHARSET, *c)
NORM = [(152,130),(224,211),(355,211),(108,291)]
def cp(t='cad 15E', at='20,20'): com(); cmd('MA '+at); cmd('CP '+t, 2.0)
def txt(*c):
    def f(): cs(*c); cp(); cs(*NORM)
    return f
def tsizes():
    for i,x in enumerate([88,152,216,280,344,408,472,536]):
        cs((x,130)); cp('A%d'%(i+1), '%d,30'%(10+17*i))
    cs(*NORM)
def typed(*parts, at=(20,40)):
    def f():
        move(*sx(*at), .8)
        for p in parts:
            if p.startswith('^'): key(p[1:], w=.5)
            else: text(p, 1.0)
        time.sleep(1.0); leave()
    return f
R.update(TBASE=lambda: cp(), TSET2=txt((172,291)), TSET3=txt((236,291)), TR90=txt((411,211)), TR180=txt((467,211)),
    TR270=txt((523,211)), TREFL=txt((127,211)), TSIZES=tsizes,
    TLONG=lambda: cp('ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789'),
    TPUNCT=typed('!"#$%&\'()*+,-./:;<=>?@[\\]^_'),
    TACC=typed(*['^ctrl+'+c for c in 'abcdefghijklmn']),
    TLINES=typed('first','^Return','second'))

# batch 7: dimensions and hatching on a rectangle 20,20 - 80,50
RECT = ['MA 20,20;DA 80,20;DA 80,50;DA 20,50;DA 20,20']
def rect():
    com(); cmd(RECT[0])
DEF_DIM = [(192,128),(400,209),(152,289)]
def dim(*c, pts=((20,37),(80,37),(51,14)), manual=None):
    def f():
        if c: preset(DIMS, *c)
        rect(); opt(236)
        for p in pts: clickmm(*p, w=2.0)
        if manual: shot('dbg_man'); key('Escape'); text(manual); key('Return', w=2)
        time.sleep(1); leave()
        if c: preset(DIMS, *DEF_DIM)
    return f
DEF_HAT = [('type',180,138,'3.0'),('type',180,154,'3.0'),('type',402,138,'45'),('type',402,154,'-45'),(386,250)]
def hatch(*c, shape=RECT, at=(20,35)):
    def f():
        if c: preset(HATCH, *c)
        com()
        for s in shape: cmd(s)
        opt(204); clickmm(*at, w=2.5); shot('dbg_hat'); key('Return', w=2.0); clickmm(*at, w=5); shot('dbg_hat2'); key('Return', w=1.5); leave()
        if c: preset(HATCH, *DEF_HAT)
    return f
R.update(DBASE=dim(), D2DEC=dim((376,289)), DCROSS=dim((320,128)), DNONE=dim((448,128)),
    DVERT=dim(pts=((50,20),(50,50),(92,35))), DMAN=dim((240,209), manual='ABC 12'),
    HSGL=hatch((258,250)), HANG=hatch(('type',402,138,'30'),('type',402,154,'-60')),
    HSPC=hatch(('type',180,138,'1.0'),('type',180,154,'5.0')),
    HHOLE=hatch(shape=RECT+['MA 40,28;DA 60,28;DA 60,42;DA 40,42;DA 40,28']),
    HCIRC=hatch(shape=['CI 50,40,20'], at=(70,40)))

# batch 8: symbols, entries, mixed
def store(name, box=((15,55),(55,15))):
    drag(sx(*box[0]), sx(*box[1]), w=1.2); menu('Symbols',28,1.0); fname(name); leave()
def load(name, at):
    menu('Symbols',44,1.0); fname(name); move(*sx(*at), 1.0); press(1, w=2.0); leave()
def symstore(): flag(); store('FLAG.SYM')
def sym(*ats, op=None, item=0, dr=None):
    def f():
        for a in ats: load('FLAG.SYM', a)
        if item:
            drag(sx(*op[0]), sx(*op[1]), w=1.2); menu('Window', item, 1.5)
            if dr: drag(sx(*dr[0]), sx(*dr[1]), w=1.2)
            shot('dbg_sym'); press(1, w=1.5); shot('dbg_sym2'); leave()
    return f
def symnest():
    load('FLAG.SYM',(40,40)); com(); cmd('MA 20,15;DA 90,15'); menu('Image',124,1.0); key('Return', w=1)
    shot('dbg_nest'); store('NEST.SYM', ((5,90),(110,5)))
    menu('Image',108,1.5); click(267,232,w=1.5); load('NEST.SYM',(60,50))
def entry():
    opt(268); shot('dbg_ent'); text('AB'); key('Down'); text('cd'); shot('dbg_ent2'); key('Return', w=1.5); clickmm(30,40, w=2); leave()
def mix():
    com()
    for c in ['MA 10,10;DA 130,10;DA 130,80;DA 10,80','DA 10,10;CI 35,55,12','TH 0.90;MA 20,20;DA 60,20','TH 0.30;MA 60,65;CP GFA 1.5E MIX']: cmd(c)
    style(2); com(); cmd('MA 20,28;DA 60,28'); style(1)
    opt(124)
    for p in ((70,50),(90,70),(110,50)): clickmm(*p)
    time.sleep(1.5); leave()
    load('FLAG.SYM',(100,30))
def many():
    com()
    for row in range(8):
        y=12+row*11
        cmd(f'CI 15,{y},5;CI 30,{y},5;CI 45,{y},5', 2.5)
R.update(SYMSTORE=symstore, SYM1=sym((50,30)), SYM2=sym((20,30),(80,50)),
    SYMROT=sym((50,30), op=((45,62),(85,25)), item=60), SYMMIR=sym((50,30), op=((45,62),(85,25)), item=124),
    SYMSTR=sym((50,30), op=((45,62),(85,25)), item=92, dr=((75,30),(100,30))), SYMNEST=symnest, ENTRY2=entry, MIX=mix, MANY=many)
def dman():
    preset(DIMS,(240,209)); rect(); opt(236)
    for i,p in enumerate(((20,37),(80,37),(51,14))): clickmm(*p, w=2.0); shot('dbg_man%d'%i)
    text('ABC 12', 1.5); shot('dbg_man3'); key('Return', w=2); shot('dbg_man4'); clickmm(51,14,w=2); shot('dbg_man5'); leave(); preset(DIMS,*DEF_DIM)
R['DMAN']=dman
def load(name, at):   # lower-left corner of the symbol to `at`: drag the box from where it appears
    menu('Symbols',44,1.0); fname(name); time.sleep(1); shot('dbg_load1')
    drag(sx(10,20), sx(*at), w=1.5); shot('dbg_load2'); press(1, w=2.0); leave(); shot('dbg_load3')

def _s(*ats, **k): return sym(*ats, **k)
OP=((38,70),(78,28))
R.update(SYM1=_s((40,30)), SYM2=_s((20,20),(80,40)), SYMROT=_s((40,30), op=OP, item=60), SYMMIR=_s((40,30), op=OP, item=124),
    SYMSTR=_s((40,30), op=OP, item=92, dr=((70,35),(95,35))))
def symstr():
    load('FLAG.SYM',(40,30)); drag(sx(38,70), sx(78,28), w=1.2); shot('dbg_str0')
    menu('Window',92,2.0); shot('dbg_str1')
    drag(sx(64,32), sx(89,32), w=2.0); shot('dbg_str2'); press(1, w=2.0); shot('dbg_str3'); leave()
def symnest2():
    load('NEST.sym',(10,10)); shot('dbg_n2')
R.update(SYMSTR=symstr, SYMNEST=symnest2)
R.update(SYMZOOM=sym((40,30), op=OP, item=44, dr=None))
def symzoom():
    load('FLAG.SYM',(40,30)); drag(sx(38,70), sx(78,28), w=1.2); menu('Window',44,1.5); val('1.5'); press(1,w=2.0); shot('dbg_zm'); leave()
R['SYMZOOM']=symzoom

def slow(s, at=(20,40)):
    def f():
        move(*sx(*at), 1.0)
        for ch in s:
            if ch == '\n': key('Return', w=1.2)
            else: x('type','--delay',120,'--',ch); time.sleep(.6)
        time.sleep(1.5); leave()
    return f
def hhole():
    com()
    for s in RECT+['MA 40,28;DA 60,28;DA 60,42;DA 40,42;DA 40,28']: cmd(s)
    opt(204); clickmm(20,35, w=2.5); key('Return', w=2.0); clickmm(20,35, w=5); key('Return', w=1.5); leave()
def hspc():
    preset(HATCH, ('type',180,138,'1.0'), ('type',180,154,'5.0'))
    com(); cmd(RECT[0]); opt(204); clickmm(20,35, w=2.5); key('Return', w=2.0); clickmm(20,35, w=5); key('Return', w=1.5); leave()
R.update(HHOLE=hhole, HSPC=hspc, TPUNCT=slow('!"#$%&\'()*+,-./:;<=>?@[\\]^_'), TLINES=slow('first\nsecond'))
def hang():
    preset(HATCH, ('type',402,138,'30'), ('type',402,154,'-60'))
    com(); cmd(RECT[0]); opt(204); clickmm(20,35, w=2.5); key('Return', w=2.0); clickmm(20,35, w=5); key('Return', w=1.5); leave()
R['HANG']=hang
