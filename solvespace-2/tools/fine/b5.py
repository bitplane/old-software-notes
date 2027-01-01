import sys; sys.path.insert(0,__file__.rsplit('/',1)[0])
from drv import *
import drv
exec(open(__file__.rsplit('/',1)[0]+'/b4.py').read().split('items=[')[0].split('from drv import *')[1])
def angle(): twolines(); P((-15,-5),(-20,10)); key('n',after=1); esc()
def onlabel(k): click(215,400,after=.6); key(k,after=1); esc()
def dia(): circle((0,0),10); P((-7,7.2)); key('d',after=1); esc()
def editdia(): dbl(381,374); typ('25'); key('Return',after=1); esc()
def iso(): click(80,11,after=.8); click(140,125,after=2.5); key('f',after=2); move(600,700)
def ex(): key('shift+x',after=2); esc()
def g3(*c): page(3,*c)
def grp(n,*c):
    key('Escape'); click(831,12,after=.8); click(986,101+20*n,after=1)
    for i in c: click(*i,after=1.5)
def two_ex(): rc(); ex(); P((0,0)); key('shift+w',after=2); circle((10,0),6); ex()
def lathe_torus():
    circle((20,0),5); line((0,-15),(0,15)); P((0,8)); key('g'); esc(); P((0,8)); key('shift+l',after=2); esc()
def periodic():
    key('b'); pt(-20,0); pt(0,20); pt(20,0); pt(0,-20); pt(-20,0); key('Escape'); esc()
def fan():
    line((8,3),(30,8)); P((19,5.5)); paste_t(repeat=99,rotate=3.6); w(10); esc()
def everything():
    line((-35,25),(-5,30)); circle((15,20),8); key('a'); pt(35,0); pt(20,0); esc()
    key('b'); pt(-35,-5); pt(-25,5); pt(-15,-8); pt(-5,2); key('Escape'); esc()
    key('p'); pt(5,-5); esc(); rect((10,-25),(35,-12))
    key('t'); pt(-35,-12); pt(-35,-25); esc(); esc()
    key('semicolon'); pt(0,35); w(.8); esc()
    P((-20,27.5)); key('d',after=1); esc(); P((9.4,25.3)); key('d',after=1); esc()
items=[
 ('c-angle-supplement',lambda:(angle(),onlabel('u'))),
 ('c-angle-ref',lambda:(angle(),onlabel('e'))),
 ('c-angle-label-moved',lambda:(angle(),drag(215,400,260,480),esc())),
 ('group-base',rc),
 ('c-diameter-measured',dia),
 ('c-diameter-25',lambda:(dia(),editdia())),
 ('bezier-4points-closed-click',periodic),
 ('many-lines-100',fan),
 ('everything-flat',everything),
 ('3d-extrude-rect',lambda:(rc(),ex())),
 ('3d-extrude-rect-twosided',lambda:(rc(),ex(),g3((955,131)))),
 ('3d-extrude-rect-red',lambda:(rc(),ex(),g3((1120,211)),typ('1, 0, 0'),key('Return',after=1.5))),
 ('3d-extrude-rect-mesh',lambda:(rc(),ex(),g3((821,271)))),
 ('3d-extrude-circle',lambda:(circle((0,0),15),ex())),
 ('3d-extrude-with-hole',lambda:(rc(),circle((10,0),6),ex())),
 ('3d-extrude-L',lambda:(poly([(-20,-15),(20,-15),(20,-5),(-10,-5),(-10,20),(-20,20)],True),ex())),
 ('3d-two-extrudes-union',two_ex),
 ('3d-two-extrudes-difference',lambda:(two_ex(),grp(5,(919,191)))),
 ('3d-lathe-torus',lathe_torus),
 ('3d-extrude-text',lambda:(text(),ex())),
 ('3d-line-in-space',lambda:(key('shift+3',after=2),iso(),key('s'),click(250,450),click(550,250),click(600,500),key('Escape'),key('ctrl+z'),esc())),
]
for n,f in items:
    if n.startswith('3d'): drv.AFTER[n]=(lambda n=n:(iso(),shot('d-'+n,'800x730+0+0')))
run(items); sheet([n for n,f in items],'s9')
