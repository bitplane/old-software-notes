"""practice piece 2, at hand speed: a wire model of a clamp block, 80 by 50 by 30, drawn in the slanted view with typed positions"""
from ck import *
from draw1 import save_auto,view
from export import want
import time
def block(s,sh):
    T0=time.time(); lap=lambda n: print('%5.0f s  %s'%(time.time()-T0,n),flush=True)
    s.new(''); s.go('112'); s.xyz((0,0,0),(80,0,0),(80,50,0),(0,50,0),(0,0,0)); s.home(); lap('base')
    s.go('1611'); s.t(10); s.at(80,20); s.at(60,50); s.home(); lap('rounded corner')
    s.circle((55,25,0),12); s.home(); lap('hole')
    s.go('413'); s.f('7'); s.f('1'); time.sleep(.3); s.t(1); s.t(0,0,30); time.sleep(.5); s.home(); view(s,7); s.auto(); lap('pulled up 30'); sh('up')
    view(s,2); pr(s,'front view'); s.color(2); s.circle((15,15,0),5); s.home(); lap('cross hole in the front')
    view(s,7); s.auto(); save_auto(s,'block',sh); lap('saved')
