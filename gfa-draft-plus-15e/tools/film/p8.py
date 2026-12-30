from hand import *
h=Hand(); f0=h.frame(); t0=time.time(); at=h.at
def sp(n): print(n,h.frame()-f0,time.time()-t0,flush=True); h.shot(n)
h.menu('Preset',76); h.wait(.4); sp('h1'); h.key('Return'); h.wait(.8)
h.menu('Preset',60); h.wait(.4); sp('h2'); h.key('Return'); h.wait(.8)
h.menu('Preset',172); h.wait(.4); sp('h3'); h.key('Return'); h.wait(.8)
h.menu('Options',140); h.wait(.5); h.key('Escape'); h.wait(.4); h.type('1.0'); h.wait(.3); sp('h4'); h.key('Return'); h.wait(1)
h.click(*at(66,28.6)); h.wait(.4); h.click(*at(72,28.8)); h.wait(1); sp('h5')
h.click(*at(72,28.4)); h.wait(.4); h.click(*at(66,26.2)); h.wait(1); h.hold(500,60); sp('h6')
