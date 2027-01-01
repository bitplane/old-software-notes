import sys; sys.path.insert(0,__file__.rsplit('/',1)[0])
from drv import *
import drv
src=open(__file__.rsplit('/',1)[0]+'/b5.py').read()
exec(src.split('\nitems=[')[0])
def imp(f,x,y):
    click(*S(0,0)); esc(); key('shift+i',after=1.5); typ('C:\\d\\'+f+'.slvs'); key('Return',after=2.5); move(*S(x,y)); w(.8); pt(x,y); w(1.5); esc()
def grp(n,*c):
    key('Escape'); click(831,12,after=.8); click(986,101+20*n,after=1.2)
    for i in c: click(*i,after=1.5)
def scale(v): grp(3,(1013,151)); typ(v); key('Return',after=2); esc()
def partflat(): poly([(0,0),(12,0),(12,4),(4,4),(4,16),(0,16)],True); circle((9,11),3)
def steptr(): circle((-30,0),6); key('shift+t',after=2); esc(); drag(532,96,*S(-15,0)); w(1); esc()
def steprot(): circle((20,0),5); P((0,0)); key('shift+r',after=2); esc(); drag(*S(20,0),*S(0,20)); w(1); esc()
items=[
 ('part-flat',partflat),
 ('asm-flat-once',lambda:imp('part-flat',-25,10)),
 ('asm-flat-twice',lambda:(imp('part-flat',-25,10),imp('part-flat',10,-20),drag(*S(28.284,28.284),*S(-20,-15)),esc())),
 ('asm-flat-scaled-2',lambda:(imp('part-flat',-25,10),scale('2'))),
 ('asm-flat-scaled-neg',lambda:(imp('part-flat',-25,10),scale('-1'))),
 ('asm-flat-turned',lambda:(imp('part-flat',-25,10),P((-19,10)),key('9',after=2),esc())),
 ('asm-flat-nested',lambda:imp('asm-flat-twice',10,15)),
 ('asm-solid-once',lambda:imp('3d-extrude-L',25,15)),
 ('asm-solid-union',lambda:(imp('3d-extrude-L',25,15),grp(3,(838,211)))),
 ('asm-solid-suppressed',lambda:(imp('3d-extrude-L',25,15),grp(3,(838,231)))),
 ('asm-solid-scaled-2',lambda:(imp('3d-extrude-L',25,15),scale('2'))),
 ('3d-step-translate',steptr),
 ('3d-step-translate-6',lambda:(steptr(),grp(3,(1010,178)),typ('6'),key('Return',after=2),esc())),
 ('3d-step-translate-two-sided',lambda:(steptr(),grp(3,(961,138)),esc())),
 ('3d-step-rotate',steprot),
 ('3d-step-rotate-6',lambda:(steprot(),grp(3,(1010,178)),typ('6'),key('Return',after=2),esc())),
]
def exports(n,kinds):
    for y,ext in kinds: export(y,n+ext)
def after3d(n,kinds=()):
    exports(n,kinds); iso(); shot('d-'+n,'800x730+0+0')
for n,f in items:
    if n in ('asm-solid-once','asm-solid-union','asm-solid-suppressed','asm-solid-scaled-2'): drv.AFTER[n]=(lambda n=n:after3d(n))
run(items); sheet([n for n,f in items],'s12')
