from hand import *
h=Hand(); f0=h.frame(); t0=time.time(); at=h.at
def sp(n): print(n,h.frame()-f0,time.time()-t0,flush=True); h.shot(n)
h.move(500,60)
h.menu('Options',140); h.wait(.5); h.key('Escape'); h.wait(.4); h.type('1.0'); h.wait(.3); sp('g1'); h.key('Return'); h.wait(1)
h.click(*at(66,28.6)); h.wait(.4); h.click(*at(72,28.8)); h.wait(1); sp('g2')
h.click(*at(72,28.4)); h.wait(.4); h.click(*at(66,26.2)); h.wait(1); sp('g3'); h.hold(500,60)
h.menu('Options',204); h.click(*at(45,21.2)); h.wait(1.5); sp('g4')
h.key('Return'); h.wait(1); sp('g5'); h.click(*at(45,21.2)); h.wait(2.5); sp('g6'); h.key('Return'); h.wait(1); sp('g7'); h.hold(500,60); h.move(520,50); sp('g8')
