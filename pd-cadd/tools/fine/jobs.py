import sys,os; sys.path.insert(0,os.path.dirname(__file__)); from drive import *
ACT={}
def P(X,Y):  # model -> pointer, view fitted to the 200x150 frame
    return (round(63+2.567*X), round((403-2.567*Y)/0.85))
def start(): home(); clear()
def finish(n):
    ok=save(n); shot(n); print(n,'ok' if ok else 'FAIL',flush=True)

def setv(c,v): cmd(c,.5); T(v,.5)
def ls(n): setv('ls',str(n))
def lh(n): setv('lh',str(n))
def txtset(name,c,v):
    def f():
        setv(c,v); di(name); 
    return f, lambda: setv(c,'1')
AFTER={}
def hand(n,pre,post=None):
    ACT[n]=pre
    if post: AFTER[n]=post
def seq(*fs):
    def f():
        for g in fs: g()
    return f
def D(n): return lambda: di(n)
def S(c,v): return lambda: setv(c,v)
hand('TXT-SP2',seq(S('tl','2'),D('TXT-SP2')),S('tl','1'))
hand('TXT-W05',seq(S('tw','0.5'),D('TXT-W05')),S('tw','1'))
hand('TXT-W2',seq(S('tw','2'),D('TXT-W2')),S('tw','1'))
# units and decimal places: same line and text, the label changed by DU after drawing
for n,u in (('UNIT-FIF','FIF'),('UNIT-FIS','FIS'),('UNIT-FID','FID'),('UNIT-IF','IF'),('UNIT-QT','"'),('UNIT-LNG','FURLONGS')):
    hand(n,seq(D('TXT-BASE'),S('du',u)),S('du','mm'))
hand('DP-0',seq(D('CRD-FRAC'),S('dp','0')),S('dp','3'))
# layers
hand('LAYER-2',seq(lambda: ls(2),D('LAY-BASE')),lambda: ls(1))
hand('LAYER499',seq(lambda: ls(499),D('LAY-BASE')),lambda: ls(1))
three=seq(D('LAY-1'),lambda: ls(2),D('LAY-2'),lambda: ls(3),D('LAY-3'),lambda: ls(1))
hand('LAY-3ON',three)
hand('LAY-HID2',seq(three,lambda: lh(2)),lambda: lh(500))
hand('LAY-TXT5',seq(D('LAY-BASE'),lambda: ls(5),D('LAY-TXT'),lambda: ls(1)))
hand('LAY-TXTH',seq(D('LAY-BASE'),lambda: ls(5),D('LAY-TXT'),lambda: ls(1),lambda: lh(5)),lambda: lh(500))


def typed(tl):
    def f():
        setv('tl',tl); di('LAY-BASE'); cmd('tp',.6); C(120,120)
        for w in ('UPPER','MIDDLE','LOWER'): T(w,.6)
        K('Escape',.5)
    return f
hand('TXT-TP1',typed('1'))
hand('TXT-TP2',typed('2'),S('tl','1'))


def dim(cm,a,b,pos,extra=None):
    def f():
        cmd(cm,.6); C(*P(*a),b=3); C(*P(*b),b=3); C(*P(*pos),wait=.8)
        if extra: extra()
        settle(); K('Escape',.5)
    return f
DX=dim('dx',(20,20),(140,20),(80,6)); DY=dim('dy',(20,20),(20,110),(8,65)); DA=dim('da',(20,20),(140,60),(70,50))
def at(n): return lambda: (cmd('at',.6), K(str(n),.8), settle())
def pt(c): return lambda: (cmd('pt',.6), K(c,.2), K('Return',.4))
def yr(c): return lambda: (cmd('yr',.6), K(c,.8), settle())
def dt(): cmd('dt',.6)
def de(a,t): return lambda: (cmd('de',.6), K('a',.4), T(a,.4), K('t',.4), T(t,.4), K('Escape',.5))
P_=D('PART')
hand('DIM-X',seq(P_,DX))
hand('DIM-AT0',seq(P_,at(0),DX),at(1))
hand('DIM-AT2',seq(P_,at(2),DX),at(1))
hand('DIM-AT3',seq(P_,at(3),DX),at(1))
hand('DIM-PTL',seq(P_,pt('l'),DX),pt('c'))
hand('DIM-PTR',seq(P_,pt('r'),DX),pt('c'))
hand('DIM-MAN',seq(P_,dt,dim('dx',(20,20),(140,20),(80,6),extra=lambda: T('BY HAND',.8))),dt)
hand('DIM-DE',seq(P_,de('4','10'),DX),de('12','3'))
hand('DIM-FT',seq(P_,S('du','FIF'),DX),S('du','mm'))
hand('DIM-Y',seq(P_,DY))
hand('DIM-YN',seq(P_,yr('n'),DY),yr('y'))
hand('DIM-AL',seq(P_,DA))
hand('DIM-AL0',seq(P_,S('dp','0'),DA),S('dp','3'))
def ang():
    cmd('ad',.6); C(*P(20,20),b=3); C(*P(140,20),b=3); C(*P(140,60),b=3); C(*P(50,25),wait=.8); C(*P(75,30),wait=.8); settle(); K('Escape',.5)
hand('DIM-ANG',seq(P_,ang))


def block(src,name):
    def f():
        di(src); cmd('bc',.8); C(*P(10,90)); C(*P(60,125)); C(*P(20,100),b=3,wait=.8); T(name,.8)
        save(name,'BLK')
    return f
def place(name,*pts):
    def f():
        cmd('bl',1); T(name,1.2)
        for p in pts: cmd('bp',1); T(name,.8); C(*P(*p),b=3,wait=1.2); K('Escape',.5)
    return f
def ba(a): return S('ba',str(a))
def win(cm,x0=75,y0=55,x1=105,y1=75):
    def f():
        cmd(cm,.8); C(*P(x0,y0)); C(*P(x1,y1),wait=.8)
    return f
B=D('BASEM')
hand('BSRC',block('SRC','BLKA'))
hand('BSRCC',block('SRCC','BLKC'))
hand('BSRCT',block('SRCT','BLKT'))
hand('PLC-1',seq(B,place('BLKA',(80,60))))
hand('PLC-2',seq(B,place('BLKA',(80,60),(140,60))))
hand('PLC-90',seq(B,ba(90),place('BLKA',(80,60))),ba(0))
hand('PLC-330',seq(B,ba(330),place('BLKA',(80,60))),ba(0))
hand('PLC-LAY3',seq(B,lambda: ls(3),place('BLKA',(80,60))),lambda: ls(1))
def mirror():
    win('wr')(); C(*P(80,60),b=3); C(*P(140,60),b=3,wait=.8); K('Escape',.5)
def scale():
    win('wz')(); C(*P(80,60),b=3,wait=.6); T('3',.6); T('2',.8); K('Escape',.5)
hand('PLC-MIR',seq(B,place('BLKA',(80,60)),mirror))
hand('PLC-SC',seq(B,place('BLKA',(80,60)),scale))
def nest():
    B(); place('BLKA',(80,60))(); di('NESTADD')
    cmd('bc',.8); C(*P(75,55)); C(*P(105,78)); C(*P(80,60),b=3,wait=.8); T('NEST',.8); save('NEST','BLK')
hand('NESTSRC',nest)
hand('PLC-NEST',seq(B,place('NEST',(140,60))))
hand('PLC-CIRC',seq(B,place('BLKC',(80,60))))
def astext():
    B(); place('BLKT',(80,60))()
hand('PLC-TEXT',astext)


C_=D('CIRCMOV')
CW=lambda cm: win(cm,10,95,75,135)
def two(cm,a,b,extra=None):
    def f():
        CW(cm)(); C(*P(*a),b=3,wait=.6); C(*P(*b),b=3,wait=.8)
        if extra: T(extra,1)
        K('Escape',.5); settle()
    return f
hand('CIRCBASE',C_)
hand('CIRC-WM',seq(C_,two('wm',(80,60),(140,60))))
hand('CIRC-WC',seq(C_,two('wc',(80,60),(140,60),'1')))
hand('CIRC-WR',seq(C_,two('wr',(80,60),(140,60))))
def rot():
    CW('wo')(); C(*P(80,60),b=3,wait=.8); T('90',1); K('Escape',.5); settle()
def sca():
    CW('wz')(); C(*P(20,100),b=3,wait=.6); T('2',.6); T('1.5',1); K('Escape',.5); settle()
def era():
    CW('we')(); K('Escape',.5); settle()
def ell():
    win('wz',25,45,95,115)(); C(*P(80,60),b=3,wait=.6); T('1.5',.6); T('0.5',1); K('Escape',.5); settle()
hand('CIRC-WO',seq(C_,rot))
hand('CIRC-WZ',seq(C_,sca))
hand('CIRC-WE',seq(C_,era))
hand('ELLBASE',D('ELLSRC'))
hand('ELLIPSE',seq(D('ELLSRC'),ell))
def arc(a,b):
    def f():
        di('ARCPTS'); cmd('ar',.8); C(*P(100,75),b=3); C(*P(*a),b=3); C(*P(*b),b=3); C(*P(140,75),b=3,wait=1.5); K('Escape',.5); settle()
    return f
hand('ARC-90',arc((140,75),(100,115)))
hand('ARC-270',arc((100,115),(140,75)))
hand('ARC-ZERO',arc((120,40),(100,115)))
def er(): cmd('er',1); settle()
def ue(): cmd('ue',1); settle()
E_=D('ERA3M')
hand('ERA3',E_)
hand('ERA-LAST',seq(E_,er))
hand('ERA-UE',seq(E_,er,ue))
def dout():
    di('PART'); cmd('do',.8); T('PARTPTS',.8)
    for p in ((20,20),(140,20),(140,60),(80,60),(80,110),(20,110)):
        M(320,200,.3); C(*P(*p),b=3,wait=.8)
    K('Escape',1); cmd('rg',.8)
hand('PART',dout)

hand('MIXED',seq(D('MIXED')))
def plain(n):
    start(); di(n); finish(n)
if __name__=='__main__':
    for n in sys.argv[1:]:
        if n in ACT:
            start(); ACT[n](); finish(n)
            if n in AFTER: AFTER[n]()
        else: plain(n)
