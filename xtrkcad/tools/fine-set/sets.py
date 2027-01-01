from drv import *
D={}
def d(f): D[f.__name__]=f; return f
@d
def g01(): palette(LINES); dr((10,10),(30,20))
@d
def g02(): palette(LINES); pline((10,10),(20,25),(30,10),(40,25))
@d
def g03(): palette(ARC); dr((20,10),(30,10)); dr((30,19.5),(30,20))
@d
def g04(): palette(LINES,30); dr((10,10),(30,20))
@d
def g05(): palette(LINES,0,1); dr((10,10),(30,20))
@d
def g06(): palette(LINES,0,10); dr((10,10),(30,20))
@d
def g07(): palette(LINES); pline((10,10),(30,10)); dr((30,10),(20,25)); dr((20,25),(10,10))
@d
def g08(): palette(BOX); dr((10,10),(30,22))
@d
def g09(): palette(CIRCLE); dr((20,20),(28,20))
@d
def g10(): palette(ARC); dr((10,20),(15,25)); dr((30,19.5),(30,20))
@d
def g11(): palette(ARC); dr((20,10),(30,10)); dr((10,19.5),(10,20))
@d
def g12(): palette(LINES); at(20,20)
@d
def g13(): palette(LINES); dr((10.25,10.75),(30.5,20+1/12))
def ts(size): textsize(size); new()
@d
def x01(): ts('small'); text((20,20),'ABC')
@d
def x02(): ts('medium'); text((20,20),'ABC')
@d
def x03(): ts('large'); text((20,20),'ABC')
@d
def x04(): font('Tahoma',72); ts('medium'); text((10,20),'a\u00e0b\u00e8c\u00fcd\u00f1e\u00e7f\u00f8g\u00b5h\u00b1i\u00bdj\u00d7k\u00e4l\u00df\u00b0')
@d
def x05(): ts('medium'); text((10,20),'Say "stop" now')
@d
def x06(): ts('small'); text((2,20),'The quick brown fox jumps over the lazy dog. '*3)
@d
def x09(): ts('medium'); text((20,20),'')
@d
def x07(): font('Courier New',72); ts('medium'); text((20,20),'ABC')
@d
def x08(): font('Tahoma',12); ts('medium'); text((20,20),'ABC')
def lines3():
    for k,y in ((1,10),(2,20),(3,30)): layer(k); palette(LINES); dr((10,y),(40,y)); closepal()
    layer(1)
@d
def l01(): lines3()
@d
def l02(): layer(10); palette(LINES); dr((10,10),(40,10)); closepal()
@d
def l03(): lines3(); vis(2); vis(3)
def two(): palette(LINES); dr((10,10),(30,20)); palette(LINES); dr((10,30),(30,30)); closepal()
def pick(): select(); dr((8,8),(32,22))
@d
def o01(): two()
@d
def o02(): two(); pick(); edit(DELETE)
@d
def o03(): two(); pick(); mod('shift',(20,15),(25,20))
@d
def o04(): two(); pick(); swing([(20,10),(35,10),(20,25)])
@d
def o05(): two(); pick(); mod('shift',(20,15),(8,3))
@d
def o06(): two(); pick(); edit(COPY); edit(PASTE); sl(1)
@d
def o07(): two(); layer(4); pick(); edit(MOVELAYER)
@d
def o08(): layer(1); two(); pick(); edit(DELETE); edit(UNDO)
def setup(room=None,title=None,scale=None):
    menu(163,31); wait_title('Setup'); sl(.5)
    def fld(x_,y_,v): click(x_,y_); key('Home'); key('shift+End'); typ(v); key('Tab')
    if room: fld(578,367,str(room[0])); fld(678,367,str(room[1]))
    if title: fld(662,393,title[0]); fld(662,417,title[1])
    if scale is not None:
        click(597,445,t=.6); key('Home')
        for i in range(scale): x('key','Down'); sl(.06)
        key('Tab',t=.5)
    click(847,366,t=1)
def st(): straight((10,10),(30,10))
@d
def s01(): setup(title=('Signal box plan','Second title line')); st()
@d
def s02(): setup(room=(48,24),title=('XTrkCad','Title line 2')); st()
@d
def s03(): setup(room=(96,48),scale=1); st()
@d
def s04(): setup(scale=2); st()
def curve(a,b,c): 
    focus(); key('ctrl+shift+c',t=.6); dr(a,b); dr((c[0],c[1]-.5),c)
def ease(k):
    menu(163,48); wait_title('Ease'); sl(.5); print('ease dlg',[t for t in titles() if 'Ease' in t[1]]); shot('ease','1100x790+0+0')
def sel_tool(y): menu(118,y); sl(.4)
@d
def t01(): st()
@d
def t02(): layer(5); st(); layer(1)
@d
def t03(): curve((10,10),(20,10),(30,30))
@d
def t04(): curve((10,30),(20,30),(30,10))
@d
def t05(): curve((10,10),(15,15),(30,10))
EZ=dict(none=480,sharp=537,normal=600,broad=673)
def easement(n):
    menu(163,48); wait_title('Easement'); sl(.5); click(EZ[n],499,t=.6); click(795,450,t=.8)
def join(a,b,b2=None):
    sel_tool(188); at(*a,t=.8); dr(b,b2 or (b[0],b[1]+.25)); sl(1)
def corner(e):
    easement(e); straight((5,10),(25,10)); straight((50,25),(50,45)); join((23,10),(50,28)); easement('none')
@d
def t08(): corner('none')
@d
def t09(): corner('sharp')
@d
def t10(): corner('broad')
@d
def t07(): curve((35,20),(45,20),(50,35)); curve((30,17),(20,17),(15,2)); easement('normal'); join((36,20.1),(29,16.9),(29,16.9)); sl(1); shot('sc','1100x790+0+0'); easement('none')
@d
def t11(): curve((10,10),(20,10),(30,30)); sel_tool(205); at(24.166667,15+10/12); sl(1)
def table(): sel_tool(137); click(340,763,t=.5); key('Home'); key('shift+End'); typ('10'); key('Tab'); at(40,24,t=1.2)
@d
def t06(): table()
def stall(a,b): sel_tool(171); dr(a,b); sl(.8)
@d
def t12(): table(); stall((45,24),(60,24)); stall((40,29),(40,42)); stall((36.5,27.5),(28,36))
def picker(title,row,tool):
    sel_tool(tool); wait_title(title); sl(.5)
    w=[t for t in titles() if t[1]==title][0][0]; x('windowmove',w,690,60); sl(.8)
    g=[t for t in titles() if t[1]==title][0][2]
    X,Y=[int(v) for v in g.split()[1].split(',')]
    click(X+60,Y+17+16*row,t=.8); return X,Y
def place(title,row,tool,at_,rot=None,okrel=(360,-11)):
    X,Y=picker(title,row,tool)
    dr((at_[0]-3,at_[1]),at_)
    if rot:
        a=at_; swing([a,(a[0]+6,a[1]),rot],shift=False)
    click(X+okrel[0],Y+okrel[1],t=1)
def to(row,at_,rot=None): place('XTrkCad Turnout Selection',row,120,at_,rot)
@d
def u01(): to(0,(20,20))
@d
def u02(): to(1,(20,20))
@d
def u03(): to(0,(30,20),(34.25,24.25))
@d
def u04(): to(4,(20,20))
@d
def u05(): to(7,(20,20))
@d
def u06(): to(0,(10,20)); to(0,(40,20))
def so(row,at_,rot=None): place('XTrkCad Structure Selection',row,290,at_,rot)
@d
def z01(): so(3,(20,20))
@d
def z02(): so(3,(20,20),(20,27))
@d
def z03(): so(3,(20,20)); so(11,(30,20))
def big():
    palette(LINES); dr((2,2),(6,2)); dr((2,4),(6,4)); dr((2,6),(6,6)); dr((2,8),(6,8)); dr((2,10),(6,10)); closepal()
    for k,(dx,dy) in enumerate(((8,0),(16,0),(0,12),(32,0),(0,24),(64,0))):
        edit(SELALL); edit(COPY); edit(PASTE); sl(1.2)
        mod('shift',(40,20),(40+dx,20+dy))
@d
def b01(): big()
@d
def m01():
    to(0,(20,10)); straight((5,10),(20,10)); straight((25.41666,10),(45,10)); curve((50,10),(60,10),(70,30))
    so(11,(15,30)); layer(2); palette(BOX,4,1); dr((25,20),(40,28)); palette(CIRCLE,30); dr((50,30),(54,30)); closepal(); text((27,23),'Depot'); layer(1)
@d
def w01():
    click(69,31,t=1.5); palette(LINES,0,3); drag((100,500),(400,500)); sl(.5); closepal(); shot('zoom','1100x790+0+0')
