"""our own test drawings, part 2"""
from ck import *
from draw1 import save_auto,view
def ell(s,c,a,b,rot=0,p=0,q=360): s.go('171'); s.t(a,b,rot,p,q); s.xyz(c); s.home()
def planar(s,sh):
    """flat objects in turned views: ellipse, 2D and 3D spline, polyline, polygon, point, line and note, each in view 2 and in view 7"""
    s.new('')
    for n,c in((2,2),(7,6)):
        view(s,n); s.color(c); ell(s,(20,20,5),15,8); s.go('191'); s.xyz((40,10,5),(50,30,5),(60,10,5)); s.key('Return'); time.sleep(.25); s.f('11'); time.sleep(.2); s.home()
        s.go('192'); s.xyz((70,10,5),(80,30,10),(90,10,15)); s.key('Return'); time.sleep(.25); s.f('11'); time.sleep(.2); s.home()
        s.go('151'); s.xyz((10,40,5),(30,40,5),(30,60,9)); s.key('Return'); s.home(); s.go('1841'); s.xyz((40,40,5),(60,40,5),(60,60,5)); s.key('Return'); s.home()
        s.go('141'); s.xyz((70,40,5)); s.line((80,40,5),(100,60,8)); s.home(); note(s,'VIEW %d'%n,(10,70,5))
    s.color(1); view(s,7); s.auto(); save_auto(s,'planar',sh)
def texts(s,sh):
    s.new(''); note(s,'Height 8',(10,150,0)); detail(s,'text',height=5); note(s,'Height 5\nand a second line',(10,135,0))
    detail(s,'text',font='BOLD'); note(s,'BOLD font 5',(10,110,0)); detail(s,'text',fill=1); note(s,'BOLD filled',(10,95,0))
    detail(s,'text',fill=1,font='BOX',slant=15); note(s,'Slant 15',(10,80,0)); detail(s,'text',slant=0,angle=30); note(s,'Angle 30',(10,50,0))
    detail(s,'text',angle=0,aspect=1); note(s,'Aspect 1',(10,30,0)); detail(s,'text',aspect=0.5,underline=1); note(s,'Underlined',(10,15,0)); detail(s,'text',underline=1)
    for i,a in enumerate('UL UC UR CL CC CR LL LC LR'.split()):
        detail(s,'text',**{a:1}); p=(130+(i%3)*30,150-i//3*25,0); s.go('141'); s.xyz(p); note(s,a,p)
    detail(s,'text',spacing=1.5); note(s,'Spacing 1.5\nline two',(120,60,0)); detail(s,'text',spacing=0.6,LL=1); note(s,"!\"#$%&'()*+,-./0123456789:;<=>?@[\\]^_`{|}~",(60,5,0)); save_auto(s,'texts',sh)
def frame(s,sh):
    """a box pulled out of a rectangle with X-FORM DELTA JOIN, and a round hole through it"""
    s.new(''); s.go('1172'); s.t(80,50); s.xyz((20,20,0)); s.circle((60,45,0),15); s.home()
    s.go('413'); pr(s,'join'); s.f('7'); pr(s); s.f('1'); time.sleep(.3); pr(s); s.t(1); pr(s); s.t(0,0,30); time.sleep(.5); pr(s); s.home(); view(s,7); s.auto(); save_auto(s,'frame',sh)
