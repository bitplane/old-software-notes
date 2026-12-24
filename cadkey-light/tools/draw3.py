"""our own test drawings, part 3: dimensions, labels, arrows, hatching, levels, groups"""
from ck import *
from draw1 import save_auto,view
from draw2 import ell
def dim(s,kind,a,b,at): s.go(kind); s.xyz(a,b,at); s.home()
def dims(s,sh):
    s.new(''); detail(s,'text',dheight=4); s.line((20,20,0),(100,60,0)); s.home()
    dim(s,'311',(20,20,0),(100,60,0),(60,8,0)); dim(s,'312',(20,20,0),(100,60,0),(112,40,0)); dim(s,'313',(20,20,0),(100,60,0),(55,48,0))
    s.circle((160,40,0),15); s.circle((160,120,0),20); s.home()
    s.go('314'); s.at(175,40); s.xyz((190,65,0)); s.home(); s.go('316'); s.at(160,140); s.xyz((195,150,0)); s.home()
    s.line((20,90,0),(80,90,0)); s.line((20,90,0),(60,130,0)); s.home(); s.go('315'); s.at(70,90); s.at(50,120); s.at(75,105); s.f('1'); time.sleep(.2); pr(s,'ang'); s.xyz((62,105,0)); s.home(); save_auto(s,'dims',sh)
def tols(s,sh):
    s.new(''); detail(s,'text',dheight=4); L=lambda y:((20,y,0),(100,y,0),(60,y+8,0))
    def one(y): s.line(*L(y)[:2]); s.home(); dim(s,'311',*L(y))
    one(10); choose(s,'tol','tol',1,lambda:sh('tolbox')); one(30); choose(s,'tol','tol',2); one(50); choose(s,'tol','tol',0)
    choose(s,'dim','units',0); one(70); choose(s,'dim','units',3); one(90); choose(s,'dim','units',1); choose(s,'dim','round',0); one(110)
    choose(s,'dim','round',3); choose(s,'lead','arrow',1); one(130); choose(s,'lead','arrow',2); one(150); save_auto(s,'tols',sh)
def labels(s,sh):
    s.new(''); detail(s,'text',height=5)
    s.go('33'); s.type('LABEL'); s.f('6'); time.sleep(.2); s.xyz((20,140,0)); pr(s,'side'); s.xyz((60,142,0),(80,120,0)); pr(s,'after tip'); s.home()
    s.go('3411'); s.xyz((20,100,0),(80,100,0)); s.go('3412'); s.xyz((20,80,0),(50,80,0),(80,60,0)); s.key('Return'); time.sleep(.2); pr(s,'string arrow'); s.home()
    s.go('3421'); s.xyz((120,100,0),(180,100,0)); s.go('3422'); s.xyz((120,80,0),(150,80,0),(180,60,0)); s.key('Return'); time.sleep(.2); s.home(); save_auto(s,'labels',sh)
def hatch(s,sh):
    """three shapes hatched: iron 45 degrees 0.125 as offered, brass (the 6th) with typed angle and spacing, and a ring made of two circles"""
    s.new(''); s.go('1172'); s.t(50,40); s.xyz((10,20,0)); s.circle((110,40,0),20); s.circle((170,40,0),25); s.circle((170,40,0),10); s.home()
    def go(sel,name=None,**k):
        s.go('351'); time.sleep(.6)
        if name: s.dlg(*name)
        for f,v in k.items(): s.dlg(*dict(angle=(790,458),space=(790,482))[f]); s.key('End'); [s.key('BackSpace') for _ in range(9)]; s.type(str(v))
        if name: sh('hatchbox')
        s.dlg(782,305); time.sleep(.3); s.sel(*sel); time.sleep(.6); pr(s,'hatch'); s.home()
    go([(35,20),(60,40),(35,60),(10,40)]); go([(130,40)],(634,433),angle=30,space=4); go([(195,40),(180,40)])
    save_auto(s,'hatch',sh)
def levels(s,sh):
    """lines on levels 1, 2, 5, 200 and 256, and a group of a circle and two lines"""
    s.new('')
    for i,n in enumerate((1,2,5,200,256)): s.level(n); s.line((10,20+20*i,0),(80,20+20*i,0))
    s.level(1); s.circle((150,60,0),20); s.line((130,60,0),(170,60,0)); s.line((150,40,0),(150,80,0)); s.home()
    s.go('251'); s.t('WHEEL'); time.sleep(.2); s.sel((150,80),(140,60),(150,50)); pr(s,'group'); s.home(); save_auto(s,'levels',sh)
def polygons(s,sh):
    s.new(''); s.go('181'); s.t(5,0,20); s.f('1'); pr(s,'after corner'); s.f('1'); time.sleep(.1); pr(s,'after outline'); s.xyz((40,40,0)); pr(s); s.home(); save_auto(s,'polygons',sh)
