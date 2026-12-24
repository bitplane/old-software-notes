"""our own test drawings, part 1: every position is typed"""
from ck import *
def save_auto(s,n,sh): s.key('Control_L+r'); time.sleep(.4); sh(n.upper()); s.save(n)
def colours(s,sh):
    s.new('')
    for i in range(16): s.color(i); s.line((10,160-10*i,0),(100,160-10*i,0))
    s.color(1); s.home(); save_auto(s,'colours',sh)
def curves(s,sh):
    s.new(''); s.circle((30,30,0),20); s.circle((30,30,0),5.5)
    s.arc((80,30,0),20,0,90); s.arc((130,30,0),20,30,120); s.arc((180,30,0),20,270,45)
    s.go('124'); s.xyz((10,80,0),(20,90,0),(30,80,0)); s.go('126'); s.t(60); s.xyz((60,80,0),(90,80,0))
    s.go('171'); s.t(20,10,0,0,360); s.xyz((130,80,0)); s.go('171'); s.t(20,10,30,0,90); s.xyz((180,80,0))
    s.go('171'); s.t(15,5,90,45,200); s.xyz((180,120,0)); s.home(); save_auto(s,'curves',sh)
def splines(s,sh):
    s.new(''); K=((10,20,0),(30,50,0),(50,20,0),(70,50,0))
    def spl(m,k,ends):
        s.go(m); s.xyz(*k); s.key('Return'); time.sleep(.25); s.f(ends); time.sleep(.2); s.home()
    spl('191',K,'11'); spl('192',((90,20,0),(110,50,10),(130,20,20),(150,50,30)),'11')
    s.go('193'); s.xyz((20,80,0),(40,100,0),(60,80,0),(40,65,0)); s.key('Return'); time.sleep(.3); pr(s,'2d closed'); s.home()
    s.go('194'); s.xyz((100,80,0),(120,100,10),(140,80,20),(120,65,10)); s.key('Return'); time.sleep(.3); pr(s,'3d closed'); s.home(); save_auto(s,'splines',sh)
def shapes(s,sh):
    s.new('')
    s.go('141'); s.xyz((10,10,0),(20,10,5),(30,10,-5)); s.go('151'); s.xyz((50,10,0),(70,30,0),(90,10,0),(110,30,10)); s.key('Return'); s.home()
    s.go('1522'); s.t(30,20); s.xyz((130,10,0)); s.go('153'); s.t(6,0,10); s.f('1'); s.xyz((180,20,0)); s.home()
    s.go('181'); s.t(5,0,10); s.f('1'); s.xyz((20,60,0)); s.home(); pr(s,'pg'); s.go('1841'); s.xyz((50,50,0),(80,50,0),(65,75,0)); s.key('Return'); s.home()
    s.go('1842'); s.t(4); s.xyz((100,50,0),(130,50,0),(115,75,0)); s.key('Return'); s.home(); s.go('1842'); s.t(200); s.xyz((150,50,0),(180,50,5),(180,75,5),(150,75,0)); s.key('Return'); s.home()
    s.go('1172'); s.t(30,20); s.xyz((10,100,0)); s.go('118'); s.t(8,22.5,12); s.f('2'); s.xyz((70,110,0)); s.home(); save_auto(s,'shapes',sh)
def view(s,n): s.home(); s.key('Alt_L+v'); time.sleep(.2); s.t(n); time.sleep(.5); s.home()
def views(s,sh):
    """an arc and a circle in each of the 8 views, centred on a corner of a frame of lines, at the same places in view coordinates"""
    s.new(''); s.line((0,0,0),(60,0,0)); s.line((0,0,0),(0,60,0)); s.line((0,0,0),(0,0,60)); s.home()
    for n in range(1,9): view(s,n); s.color(n); s.circle((40,30,10*n),10); s.arc((40,30,10*n),15,0,90)
    s.color(1); s.home(); view(s,7); s.auto(); save_auto(s,'views',sh)
