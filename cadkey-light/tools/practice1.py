"""practice piece 1, at hand speed: a round bearing cover, front view and section, 90 across and 30 deep"""
from ck import *
from draw1 import save_auto
import time
def cover(s,sh):
    T0=time.time(); lap=lambda n: print('%5.0f s  %s'%(time.time()-T0,n),flush=True)
    s.new(''); C=(65,90,0)
    for r in (45,22,15): s.circle(C,r)
    s.home(); lap('circles')
    s.circle((100,90,0),4); s.home()
    s.go('432'); s.sel((104,90)); s.t(5); s.xyz(C); s.t(60); time.sleep(.4); s.home(); lap('six holes')
    s.ltype(3); s.color(4); s.circle(C,35); s.line((14,90,0),(176,90,0)); s.line((65,39,0),(65,141,0)); s.home(); s.ltype(1); s.color(1); lap('centre lines')
    P=[(140,105),(140,135),(150,135),(150,112),(170,112),(170,105),(140,105)]
    s.go('112'); s.xyz(*[(x,y,0) for x,y in P]); s.home(); lap('half section')
    s.go('1611'); s.t(3); s.at(150,120); s.at(160,112); s.home(); lap('fillet')
    s.go('452'); s.win((135,100),(175,140)); pr(s,'after window'); s.f('1'); s.xyz(C); time.sleep(.4); s.home(); lap('mirrored')
    s.color(2)
    for q in (1,-1):
        y=lambda v: 90+q*(v-90)
        s.go('351'); time.sleep(.6); s.dlg(790,482); s.key('End'); [s.key('BackSpace') for _ in range(9)]; s.type('3'); s.dlg(782,305); time.sleep(.3)
        s.win((135,min(y(100),y(140))),(175,max(y(100),y(140)))); s.key('Return'); time.sleep(.5); s.home()
    lap('hatching'); sh('hatched')
    detail(s,'text',height=5,dheight=4); s.color(3)
    s.go('311'); s.xyz((140,45,0),(150,45,0),(128,30,0)); s.xyz((140,45,0),(170,68,0),(155,18,0)); s.home()
    s.go('312'); s.xyz((150,45,0),(150,135,0),(190,90,0)); s.home()
    s.go('316'); s.at(65-31.8,90+31.8); s.xyz((20,150,0)); s.home(); lap('dimensions')
    s.color(1); note(s,'BEARING COVER\n6 HOLES DIA. 8',(120,160,0)); lap('note'); s.key('Control_L+r'); time.sleep(.4); save_auto(s,'bearing',sh); lap('saved')
