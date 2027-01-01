from g import *
R = {}; NAMES = {}
def simple(*cmds):
    def f():
        com()
        for c in cmds: cmd(c)
    return f
BASEL = 'MA 20,20;DA 80,40'
def thick(t):
    def f(): com(); cmd(f'TH {t}'); cmd(BASEL); cmd('TH 0.30')
    return f
def styled(s):
    def f(): icon(s); com(); cmd(BASEL); leave(); icon('solid')
    return f
def coded(n):
    def f(): linecode(n); com(); cmd(BASEL); leave(); linecode(1)
    return f
R.update(EMPTY=lambda: None, LBASE=simple(BASEL), W09=thick('0.90'), W45=thick('4.50'), LONG=styled('long'), SHORT=styled('short'), CHAIN=styled('chain'),
    CODE2=coded(2), CODE8=coded(8),
    NEG=simple('MA 60,40;DR -40,-20'), FRAC=simple('MA 20.01,20.02;DA 80.55,40.99'), TINY=simple('MA 20,20;DA 20.02,20'),
    FAR=simple('MA 0,0;DA 1000,700'), NEGXY=simple('MA -20,-10;DA 40,30'),
    POLY=simple('MA 20,20;DA 80,20;DA 80,50;DA 50,60'), TWOSEG=simple('MA 20,20;DA 80,40','MA 20,60;DA 80,60'))

# batch: circles, arcs, segments, ellipses, rectangles, spline
def arc3(pts):
    def f():
        opt(125)
        for p in pts: clickmm(*p)
        time.sleep(1.5); leave()
    return f
def seg(centre, r, a, b):
    def f():
        opt(93)
        drag(sx(*centre), sx(centre[0]+r, centre[1])); click(*sx(centre[0]+r, centre[1]), w=1.2)
        drag(sx(*a), sx(*b)); click(*sx(*b), w=1.5); leave()
    return f
def sides(n): preset(CIRC, ('type',330,183,str(n)))
def poly(n):
    def f(): sides(n); com(); cmd('MA 60,50;CI 20'); leave(); sides(36)
    return f
def shape(item, a, b, name):
    def f():
        opt(item); move(*sx(*a)); down(); time.sleep(.5); move(*sx(*b), .6); up(); time.sleep(1.0); shot('dbg_'+name); press(1, w=1.5); leave()
    return f
def rnd():
    com(); cmd('MA 20,60;DA 20,20;DA 80,20'); leave()
    opt(141); val('10'); clickmm(20,40); clickmm(50,20, w=2); leave()
def spline(closed):
    def f():
        if not closed: menu('Preset',173,1.0)
        opt(301)
        for p in ((20,20),(40,60),(60,20),(80,60),(100,30)): clickmm(*p)
        key('Return', w=2.5); leave()
        if not closed: menu('Preset',173,1.0)
    return f
R.update(CIRCLE=simple('MA 60,50;CI 20'), CIRCSMAL=simple('MA 60,50;CI 2'), HEXAGON=poly(6), TRIANGLE=poly(3), CIRCNEG=simple('MA 0,0;CI 20'), RING=simple('MA 60,50;CI 20;CI 8'), CITHREE=simple('CI 50,40,20'),
    ARC3PT=arc3([(20,20),(50,60),(80,20)]), ARCREV=arc3([(80,20),(50,60),(20,20)]), ARC0DEG=arc3([(70,25),(80,40),(70,55)]),
    SEGMENT=seg((50,40),20,(64,26),(64,54)), CIRCDRAG=shape(29,(50,40),(70,40),'cir'), ELLIPSE=shape(45,(50,40),(80,55),'ell'),
    ELLTALL=shape(45,(50,40),(60,70),'ellt'), RECTDRAG=shape(61,(20,20),(80,50),'rec'), ROUNDED=rnd, SPLINEC=spline(True), SPLINEO=spline(False))

# Lines menu
def lop(base, item, *pts):
    def f():
        com()
        for c in base: cmd(c)
        leave(); menu('Lines', item, 1.2)
        for p in pts: clickmm(*p, w=1.5)
        time.sleep(1); shot('dbg_lop%d'%item); leave()
    return f
CROSSL = ['MA 20,30;DA 80,30','MA 50,10;DA 50,50']
COLLL = ['MA 20,30;DA 40,30','MA 60,30;DA 80,30']
R.update(CROSS=simple(*CROSSL), BREAK=lop(CROSSL,77,(35,30),(50,20)), TRIM=lop(CROSSL,93,(70,30),(50,45)),
    COLL=simple(*COLLL), JOIN=lop(COLLL,109,(30,30),(70,30)), LENGTH=lop([BASEL],125,(74,38),(95,45)),
    PARALLEL=lop([BASEL],157,(50,30),(50,50)), TANGENT=lop(['MA 50,30;CI 15'],173,(65,30),(95,60)),
    GUIDEX=lop([BASEL],29,(50,60)), GUIDEY=lop([BASEL],45,(100,20)))

# Window menu, on a flag shape
FLAGL = ['MA 20,20;DA 20,50;DA 45,50','DA 45,40;DA 20,40']
def flag():
    com()
    for c in FLAGL: cmd(c)
    leave()
def select(): drag(sx(15,55), sx(55,15), w=1.2)
def wop(item, value=None, dr=None, fix=True):
    def f():
        flag(); select(); menu('Window', item, 1.5)
        if value is not None: val(value)
        if dr: drag(sx(*dr[0]), sx(*dr[1]), w=1.2)
        if fix: press(1, w=1.5)
        shot('dbg_w%d'%item); leave()
    return f
def wdrag(mode):
    def f():
        flag(); menu('Window', mode, .8); select(); drag(sx(30,30), sx(70,30), w=1.2); press(1, w=1.5); leave()
        if mode != 189: menu('Window', 189, .8)
    return f
R.update(FLAG=flag, WDELETE=wop(29, fix=False), WMOVE=wdrag(189), WCOPY=wdrag(173), WROT90=wop(61), WROT30=wop(77,'30'),
    WREFY=wop(125), WREFX=wop(141), WZOOM=wop(45,'2'), WSTRETCH=wop(93, dr=((45,20),(70,20))), WSKEW=wop(109, dr=((45,50),(60,50))))

# Image menu
def imove():
    flag(); menu('Image',93,1.5); shot('dbg_imove'); key('Escape'); text('10'); key('Down'); key('Escape'); text('10'); key('Return', w=2)
def izoom(): flag(); menu('Image',141,1.5); val('2')
def irot(): flag(); menu('Image',157,2.5)
def idel(): flag(); menu('Image',109,1.5); click(281,231,w=1.5)
R.update(IMOVE=imove, IZOOM=izoom, IROT90=irot, IDELETE=idel)

# text
SIZEX = {1.5:87, 2.5:152, 3.5:216, 5:280, 7:344, 10:408, 14:472, 20:536}
def cs(size=5, refl=False, rot=0): preset(CHARSET, (SIZEX[size],129), (224 if refl else 128,209), (356+56*(rot//90),209))
def cp(t='cad 313', at='20,40'): com(); cmd('MA '+at); cmd('CP '+t, 2.0)
def txt(size=5, refl=False, rot=0, st='set1', at='20,40', t='cad 313'):
    def f():
        cs(size, refl, rot); icon(st); cp(t, at); leave(); icon('set1'); cs()
    return f
def slow(s, at=(20,60)):
    def f():
        cs(); move(*sx(*at), 1.0)
        for ch in s:
            if ch == '\n': key('Return', w=1.2)
            elif ch == '-': x('key','KP_Subtract'); time.sleep(.5)
            else: x('type','--delay',120,'--',ch); time.sleep(.5)
        time.sleep(1.5); leave()
    return f
def ctrls():
    cs(); move(*sx(20,60),1.0)
    for c in 'abcdefghijklmn': key('ctrl+'+c, w=.7)
    time.sleep(1.5); leave()
def tsizes():
    for i,s in enumerate(SIZEX):
        cs(s); cp('A%d'%(i+1), '%d,40'%(10+25*i)); leave()
    cs()
R.update(TXT=txt(), TXT15=txt(1.5), TXT25=txt(2.5), TXT35=txt(3.5), TXT7=txt(7), TXT10=txt(10), TXT14=txt(14), TXT20=txt(20),
    TXTSIZES=tsizes, TXTSET2=txt(st='set2'), TXTSET3=txt(st='set3'), TXTR90=txt(rot=90, at='60,40'), TXTR180=txt(rot=180, at='60,40'),
    TXTR270=txt(rot=270, at='60,60'), TXTMIR=txt(refl=True, at='60,40'), TXTLONG=txt(at='5,40', t='ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789'),
    TXTSIGNS=slow('!"#$%&\'()*+,.-/:;<=>?@[\\]^_'), TXTTYPED=slow('cad 313'), TXTCTRL=ctrls, TXTLINES=slow('first\nsecond'))

# dimensions on the rectangle 20,20 - 80,50
RECTL = 'MA 20,20;DA 80,20;DA 80,50;DA 20,50;DA 20,20'
def rect(): com(); cmd(RECTL); leave()
ENDS = dict(none=(190,89), cross=(319,89), arrow=(447,89))
def dec(n): return (153+112*n, 217)
def dim(*c, pts=((20,37),(80,37),(51,14)), manual=None, undo=(ENDS['arrow'],(239,153),dec(1))):
    def f():
        if c: preset(DIMS, *c)
        rect(); opt(237)
        for p in pts: clickmm(*p, w=2.0)
        if manual: shot('dbg_man0'); key('Escape'); text(manual); key('Return', w=2); shot('dbg_man1'); clickmm(*pts[-1], w=2); shot('dbg_man2')
        time.sleep(1); leave()
        if c: preset(DIMS, *undo)
    return f
def dimunit(x_, undo=167, scale=None):
    def f():
        preset(IMAGE, (x_,273)); com(); cmd('MA 20,20;DA 80,20'); leave(); preset(IMAGE, (undo,273))
    return f
R.update(RECT=rect, DIMH=dim(), DIMD0=dim(dec(0)), DIMD2=dim(dec(2)), DIMD3=dim(dec(3)), DIMCROSS=dim(ENDS['cross']), DIMNONE=dim(ENDS['none']),
    DIMVERT=dim(pts=((50,20),(50,50),(92,35))), DIMMAN=dim((401,153), manual='ABC 12'))

# hatching
DEF_HAT = [('type',188,113,'5'),('type',436,113,'5'),('type',188,193,'45'),('type',436,193,'-45'),(204,288)]
DEF_HAT = [('type',188,113,'45'),('type',436,113,'5'),('type',188,193,'-45'),('type',436,193,'5'),(204,288)]
def hatch(*c, shape=(RECTL,), at=(20,35)):
    def f():
        if c: preset(HATCH, *c)
        com()
        for s in shape: cmd(s)
        leave(); opt(205); clickmm(*at, w=2.5); key('Return', w=2.0); clickmm(*at, w=6); shot('dbg_hat'); key('Return', w=1.5); leave()
        if c: preset(HATCH, *DEF_HAT)
    return f
HOLEL = 'MA 40,28;DA 60,28;DA 60,42;DA 40,42;DA 40,28'
R.update(HATCH=hatch(), HATCHANG=hatch(('type',188,113,'30')), HATCHSPC=hatch(('type',436,113,'2')), HATCHX=hatch((332,288)),
    HATCH2=hatch((460,288)), HATCHHOL=hatch(shape=(RECTL,HOLEL)), HATCHCIR=hatch(shape=('MA 50,40;CI 20',), at=(70,40)))

# units and scale
def scale10():
    preset(IMAGE, ('type',166,113,'10')); com(); cmd('MA 200,200;DA 800,400'); leave(); preset(IMAGE, ('type',166,113,'1'))
def unit(x_, cmdl):
    def f(): preset(IMAGE, (x_,273)); com(); cmd(cmdl); leave(); preset(IMAGE, (167,273))
    return f
R.update(SCALE10=scale10, UNITCM=unit(239,'MA 2,2;DA 8,4'), UNITINCH=unit(383,'MA 1,1;DA 3,2'))

def rnd2():
    com(); cmd('MA 20,60;DA 20,20;DA 80,20'); leave()
    opt(141); shot('dbg_r0'); clickmm(20,40, w=2); shot('dbg_r1'); clickmm(50,20, w=2); shot('dbg_r2')
    val('10'); shot('dbg_r3'); leave()
R['ROUNDED']=rnd2
def spline(closed):
    def f():
        menu('Preset',173,1.0) if not closed else None
        opt(301); shot('dbg_s0')
        for p in ((20,20),(40,60),(60,20),(80,60),(100,30)): clickmm(*p)
        key('Return', w=3); shot('dbg_s1'); leave()
        menu('Preset',173,1.0) if not closed else None
    return f
R.update(SPLINEC=spline(True), SPLINEO=spline(False))

def rnd3():
    com(); cmd('MA 20,60;DA 20,20;DA 80,20'); leave()
    opt(141); val('10'); clickmm(20,40, w=2); clickmm(50,20, w=2.5); shot('dbg_r4'); leave(); shot('dbg_r5'); click(514,250,w=1.5); shot('dbg_r6')
R['ROUNDED']=rnd3

def dragop(base, item, a, b):
    def f():
        com()
        for c in base: cmd(c)
        leave(); menu('Lines', item, 1.5); move(*sx(*a),.5); down(); time.sleep(1); move(*sx(*b),1.0); up(); time.sleep(1); press(1,w=2); leave()
    return f
R.update(LENGTH=dragop([BASEL],125,(74,38),(95,45)), PARALLEL=dragop([BASEL],157,(50,30),(50,55)), TANGENT=dragop(['MA 50,30;CI 15'],173,(65,30),(95,60)))

FLAG2 = ['MA 100,60;DA 100,90;DA 125,90','DA 125,80;DA 100,80']
def flag2():
    com()
    for c in FLAG2: cmd(c)
    leave()
def select2(): drag(sx(95,95), sx(130,55), w=1.2)

def sel2():
    move(*sx(95,95),.8); down(); time.sleep(1); move(*sx(130,55),.8); up(); time.sleep(1)
def place(at=(150,60)):
    move(*sx(*at),1.0); press(1,hold=.2,w=1.5); press(1,hold=.2,w=1.5); leave()
def op(n, icony, value=None, dr=None, at=(150,60), mode=None):
    def f():
        flag2(); sel2()
        if mode: wmenu(mode)
        if icony: click(53,icony,w=1.5)
        if value is not None: val(value)
        if dr: move(*sx(*dr[0]),.5); down(); time.sleep(1); move(*sx(*dr[1]),1.0); up(); time.sleep(1.5)
        shot('dbg_%s1'%n); place(at); shot('dbg_%s2'%n)
    return f
def wdel():
    flag2(); sel2(); click(53,45,w=2); leave()
R.update(FLAG=flag2, WDELETE=wdel, WMOVE=op('mv',285), WCOPY=op('cp',None,mode=173), WROT90=op('r9',105), WROT30=op('r3',135,'30'),
    WREFY=op('ry',255), WREFX=op('rx',225), WZOOM=op('zm',75,'2',at=(150,40)), WSTRETCH=op('st',165,dr=((125,75),(150,75))), WSKEW=op('sk',195,dr=((125,90),(140,90))))

def typ(s, at):
    move(*sx(*at), 1.0)
    for ch in s:
        if ch == '\n': key('Return', w=1.2)
        elif ch == '-': x('key','KP_Subtract'); time.sleep(.5)
        else: x('type','--delay',100,'--',ch); time.sleep(.4)
    time.sleep(1.5)
def cp(t='cad 313', at='20,40'):
    typ(t, tuple(float(v) for v in at.split(',')))
def slow(s, at=(20,60)):
    def f(): cs(); typ(s, at); leave()
    return f
R.update(TXTSIGNS=slow('!"#$%&\'()*+,.-/:;<=>?@[\\]^_'), TXTTYPED=slow('AaBbZz 0123456789'), TXTLINES=slow('first\nsecond'))

def zm():
    flag2(); sel2(); click(53,285,w=1.5); move(*sx(150,60),1.0); press(1,hold=.2,w=2.0); shot('dbg_zm1'); leave()
R['WMOVE2']=zm

def hover(m, y, w=1.5):
    move(MENU[m],10,.8); move(MENU[m],y,.8); press(1,hold=.15,w=w)
def symstore():
    flag2(); sel2(); hover('Symbols',29); shot('dbg_ss1'); fname('FLAG.SYM'); shot('dbg_ss2'); leave()
def load(name, at):
    menu('Symbols',45,1.2); fname(name); time.sleep(1); shot('dbg_ld1')
    move(*sx(*at),1.0); shot('dbg_ld2'); press(1,hold=.2,w=2.0); shot('dbg_ld3'); leave(); shot('dbg_ld4')
def sym1(): load('FLAG.SYM',(60,60))
def sym2(): load('FLAG.SYM',(40,60)); load('FLAG.SYM',(120,60))
def symop(icony, value=None):
    def f():
        load('FLAG.SYM',(100,60))
        move(*sx(70,120),.8); down(); time.sleep(1); move(*sx(150,30),.8); up(); time.sleep(1)
        click(53,icony,w=1.5)
        if value: val(value)
        shot('dbg_so'); place((180,60))
    return f
R.update(SYMSTORE=symstore, SYM1=sym1, SYM2=sym2, SYMROT=symop(105), SYMMIR=symop(255), SYMZOOM=symop(75,'1.5'))

def entry():
    menu('Options',269,1.5); shot('dbg_en1'); text('AB'); key('Down'); text('cd'); shot('dbg_en2'); key('Return', w=2); move(*sx(40,60),1.0); press(1,hold=.2,w=2); shot('dbg_en3'); leave()
def levels2():
    com(); cmd(BASEL); leave()
def mix():
    com()
    for c in ['MA 10,10;DA 130,10;DA 130,80;DA 10,80','DA 10,10;MA 35,55;CI 12','TH 0.90;MA 20,20;DA 60,20','TH 0.30']: cmd(c)
    leave(); icon('short'); com(); cmd('MA 20,28;DA 60,28'); leave(); icon('solid')
    cs(); typ('mix 313',(60,65)); leave(); arc3([(70,40),(90,60),(110,40)])(); load('FLAG.SYM',(95,60))
def many():
    com()
    for row in range(8):
        y=12+row*18
        cmd(f'MA 15,{y};CI 5;MA 30,{y};CI 5;MA 45,{y};CI 5', 3.0)
R.update(ENTRY=entry, MIX=mix, MANY=many)

def symstore2():
    flag2(); sel2(); move(215,10,1.0); move(283,10,1.0); move(283,29,1.0); press(1,hold=.15,w=2.5); fname('FLAG.SYM'); leave()
R['SYMSTORE']=symstore2

def dmove(at):
    move(*sx(at[0]-8,at[1]-8),.6); down(); time.sleep(1); move(*sx(*at),1.0); up(); time.sleep(1.2)
def drop(at=(150,60)):
    dmove(at); press(1,hold=.2,w=1.8); leave()
def op3(n, icony, value=None, dr=None, at=(150,40)):
    def f():
        flag2(); sel2(); click(53,icony,w=1.5)
        if value is not None: val(value)
        if dr: move(*sx(*dr[0]),.5); down(); time.sleep(1); move(*sx(*dr[1]),1.0); up(); time.sleep(1.5)
        shot('dbg_%s1'%n); drop(at); shot('dbg_%s2'%n)
    return f
R.update(WMOVE=op3('mv',285), WZOOM=op3('zm',75,'2'), WSTRETCH=op3('st',165,dr=((125,75),(150,75))), WSKEW=op3('sk',195,dr=((125,90),(140,90))))

def load(name, at):
    menu('Symbols',45,1.2); fname(name); time.sleep(1); drop(at)
def sym1(): load('FLAG.SYM',(60,60))
def sym2(): load('FLAG.SYM',(40,60)); load('FLAG.SYM',(120,60))
def symop(icony, value=None):
    def f():
        load('FLAG.SYM',(100,60))
        move(*sx(90,110),.8); down(); time.sleep(1); move(*sx(140,50),.8); up(); time.sleep(1)
        click(53,icony,w=1.5)
        if value: val(value)
        shot('dbg_so'); drop((170,60)); shot('dbg_so2')
    return f
R.update(SYM1=sym1, SYM2=sym2, SYMROT=symop(105), SYMMIR=symop(255), SYMZOOM=symop(75,'1.5'))
def entry():
    menu('Options',269,1.5); text('AB'); key('Down'); text('cd'); key('Return', w=2); move(*sx(40,60),1.0); press(1,hold=.2,w=2); leave(); shot('dbg_en4'); click(448,300,w=1.5); shot('dbg_en5'); leave()
R['ENTRY']=entry

def wmove3():
    flag2(); sel2(); wmenu(189); shot('dbg_m0'); dmove((150,40)); shot('dbg_m1'); press(1,hold=.2,w=1.8); shot('dbg_m2'); leave(); shot('dbg_m3')
R['WMOVE3']=wmove3
def symrot2():
    load('FLAG.SYM',(100,60))
    move(*sx(90,110),.8); down(); time.sleep(1); move(*sx(140,50),.8); up(); time.sleep(1); shot('dbg_r10')
    click(53,105,w=2); shot('dbg_r11'); press(1,hold=.2,w=2); shot('dbg_r12'); leave(); shot('dbg_r13')
R['SYMROT']=symrot2

def symrot3():
    load('FLAG.SYM',(100,60))
    move(*sx(90,110),.8); down(); time.sleep(1); move(*sx(140,50),.8); up(); time.sleep(1)
    wmenu(61,2); shot('dbg_r20'); dmove((150,40)); shot('dbg_r21'); press(1,hold=.2,w=2); shot('dbg_r22'); leave()
R['SYMROT']=symrot3
