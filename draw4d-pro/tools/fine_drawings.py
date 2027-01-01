# The drawings of ../../testdata/fine: make(NAME, steps) from fine_ui.py (FS-UAE in the box, display in fine_ui.py).
# Run in the box with: from fine_ui import *  then  exec() of this file, in pieces of 6 or so (about 60 s a drawing).
# The Make A Rectangle and Arc requesters keep their last values (Grid too), Extrude keeps Last Poly Off.
# --- batch 1
make('empty',lambda: None)
make('rect-base',lambda: rct())
make('line',lambda: manual([[(-6000,0,-3000),(5000,0,4000)]]))
make('polyline',lambda: manual([[(-6000,0,-3000),(5000,0,4000),(6000,0,-5000)]]))
make('polygon-concave',lambda: manual([[(-6000,0,-5000),(6000,0,-5000),(6000,0,5000),(0,0,-1000),(-6000,0,5000)]]))
make('point-one',lambda: manual([[(3000,0,2000)]]))
# --- batch 2
make('rect-xy',lambda: rct(6000,4000,0))
make('rect-yz',lambda: rct(0,6000,4000))
make('box',lambda: rct(6000,5000,4000))
def grid():
    click(558,318); nap(1)
    shot('grid-dlg')
    for y,v in ((335,3),(353,1),(372,2)): fill(560,y,v)
make('rect-grid',lambda: rct(6000,0,4000,extra=grid))
# --- batch 3
def a():
    rct(6000,4000,0); view(60,0,210)
make('rect-xy',a)
def b():
    rct(0,6000,4000); view(60,0,210)
make('rect-yz',b)
def c():
    rct(6000,5000,4000); view(60,0,210)
make('box',c)
def d():
    manual([[(-6000,0,-3000),(5000,0,4000)]]); movepoly(-2000,0,1000)
make('line-moved',d)
make('coords-negative',lambda: manual([[(-9000,-8000,-7000),(-1000,-2000,-3000)]]))
make('coords-large',lambda: manual([[(0,0,0),(1000000,2000000,-3000000)]]))
make('coords-fraction',lambda: manual([[(1.5,0,-2.7),(4000.9,0,3000.2)]]))
def g():
    rct(); refl('refl-dlg',red=255,grn=0,blu=0)
make('colour-red',g)
# --- batch 4
BASE=[(-6000,0,-3000),(5000,0,4000)]
def a():
    rct(6000,4000,0,extra=lambda: click(558,318)); view(60,0,210)
make('rect-xy',a)
def b():
    rct(0,6000,4000); view(60,0,210)
make('rect-yz',b)
def c():
    rct(6000,5000,4000); view(60,0,210)
make('box',c)
def d():
    rct(); refl(red=255,grn=0,blu=0)
make('colour-red',d)
def e():
    rct(); refl(red=10,grn=120,blu=230)
make('colour-rgb',e)
def f():
    rct(); refl(ref=100)
make('ref-100',f)
def g():
    rct(); refl(trn=100)
make('trn-100',g)
make('line-moved',lambda: manual([BASE],then=lambda: xyz((5000,0,1000),'movepoly')))
make('line-point-moved',lambda: manual([BASE],then=lambda: xyz((5000,0,-4000),'movepnt')))
# --- batch 5
make('rotate-y90',lambda: (manual([BASE]), rot(0,90,0)))
def a():
    rct(); view(60,0,210); rot(0,0,45)
make('rotate-z45',a)
def b():
    rct(); view(60,0,210); extr(fin=(50,100,50))
make('extrude-taper',b)
def c():
    rct(); view(60,0,210); extr(seg=3)
make('extrude-segments',c)
def d():
    rct(); view(60,0,210); extr(lastoff=True)
make('extrude-open',d)
make('two-polys',lambda: manual(TWO))
def e():
    manual(TWO); boxsel(340,235,440,312); shot('del-sel'); icon('L',7); shot('del-ask'); click(135,112); nap(2); stable(5)
make('delete-one',e)
def f():
    manual(TWO); boxsel(340,235,440,312); icon('R',9)
make('hide-one',f)
# --- batch 6
make('two-polys',lambda: manual1(TWO))
def e():
    manual1(TWO); click(367,263); nap(1); stable(4); shot('del-sel'); icon('L',7); click(135,112); nap(3); stable(5); shot('del-after')
make('delete-one',e)
def f():
    manual1(TWO); click(367,263); nap(1); stable(4); icon('R',9)
make('hide-one',f)
def g():
    rct(); selall(); icon('L',12,3)
    for y,v in ((300,0),(317,0),(334,6000)): fill(560,y,v)
    click(559,357); nap(1); stable(5); shot('cln-after'); selall(); icon('L',12); rc()
make('clone-offset',g)
def h():
    rct(); selall(); tools(130)
make('triangles',h)
def i():
    rct(); refl(shotit='hrd-dlg',hrd=100)
make('hrd-100',i)
# --- batch 7
make('two-polys',lambda: manual1(TWO))
def a():
    rct(); refl(shotit='trn-dlg',trn=100)
make('trn-100',a)
def b():
    rct(); selall(); icon('R',11,3)
    for y,v in ((300,200),(317,100),(334,50)): fill(560,y,v)
    shot('scl-dlg'); click(568,385); nap(1.5); stable(5); shot('scl-after'); rc()
make('scale',b)
make('lathe-4',lambda: lathe(360,4))
make('lathe-90',lambda: lathe(90,3))
def c():
    rct(); view(60,0,210)
make('view-3d',c)
# --- batch 8
def lt(a,s):
    manual([[(3000,0,-3000),(0,0,3000)]]); view(60,0,210); sweep(a,s)
make('lathe-4',lambda: lt(360,4))
make('lathe-90',lambda: lt(90,3))
def a():
    rct(); refl(shotit='trn-dlg',trn=100,hrd=0)
make('trn-100',a)
make('arc-360',lambda: arc(360,12,look=True))
make('arc-90',lambda: arc(90,6))
make('arc-neg90',lambda: arc(-90,6))
# --- batch 9
click(607,480); nap(1.5); click(566,383); nap(1.5); stable(5); shot('x0')
make('arc-360',lambda: arc(360,12))
make('arc-90',lambda: arc(90,6))
make('arc-neg90',lambda: arc(-90,6))
# --- batch 10
cancel(); ok()
make('text-ab',lambda: wtext('AB'))
make('text-spacing',lambda: wtext('AB',spacing=2000))
make('text-lower',lambda: wtext('ab 1!'))
def t():
    rct(); refl(trn=50)
make('trn-50',t)
new(); rct(); selall(); menu(400,430,97); nap(2); stable(5); shot('light-dlg'); cancel()
new(); click(861,558,3); nap(2); stable(5); shot('space-dlg'); cancel()
new(); menu(610,620,205); nap(2); stable(5); shot('fill-dlg')
# --- batch 11
click(561,318); nap(2); stable(5)
def a():
    rct(); light()
make('light-default',a)
def b():
    rct(); light(rgb=(255,40,10))
make('light-red',b)
def c():
    rct(); light(strength=(0.5,2),rng=50000)
make('light-range',c)
def s():
    rct(); click(861,558,3); nap(1.5); stable(5); click(561,263); nap(2); stable(5); shot('sp-created'); click(561,299); nap(2); stable(5); shot('sp-2'); manual([[(-5000,0,-5000),(5000,0,-5000),(0,0,3000)]])
make('space-two',s)
new(); menu(610,640,205); nap(2); stable(5); shot('fill-dlg')
# --- batch 12
click(314,293); nap(2); stable(5)
def a():
    rct(); fillmode()
make('fill-on',a)
def s():
    rct(6000,0,4000); selall(); extr(off=(0,4000,0)); selall(); refl(red=255,grn=0,blu=0)
    manual([[(-9000,-9000,-6000),(-7000,-9000,-6000),(-7000,-9000,-4000),(-9000,-9000,-4000)]])
    click(353,205); nap(1); stable(4); shot('s-sel'); menu(400,430,97); nap(2); click(684,378); nap(1.5); stable(5)
    view(60,0,210); fillmode()
make('scene',s)
menu(225,260,269); nap(8); stable(8); shot('render')
# --- batch 15
def s():
    rct(6000,0,4000); selall(); extr(off=(0,4000,0)); selall(); refl(red=255,grn=0,blu=0)
    manual([[(-9000,-9000,-6000),(-7000,-9000,-6000),(-7000,-9000,-4000),(-9000,-9000,-4000)]])
    click(332,247); nap(1.5); stable(4); shot('s-sel'); menu(400,430,97); nap(2); stable(5); shot('s-lt'); click(684,378); nap(1.5); stable(5)
    view(60,0,210); fillmode()
make('scene',s)
menu(225,260,269); nap(10); stable(8); shot('render')
def export(y,name,shotn):
    rmenu(y); click(200,221); nap(1.5); stable(5); fill(550,489,name,ret=False); shot(shotn); click(656,531); nap(4); stable(8)
export(203,'scene.pic','iffreq'); shot('after-iff'); export(246,'scene.clip','clipreq'); shot('after-clip'); toedit(); shot('back')
# --- batch 16
def g():
    click(558,318); nap(1)
    for y,v in ((335,20),(353,1),(372,20)): fill(560,y,v)
make('many-400',lambda: rct(20000,0,20000,extra=g))
