from hand import *
h=Hand(); f0=h.frame(); t0=time.time(); h.home(); h.move(300,350); h.name('A.000'); h.shot('a1')
print((h.frame()-f0)/(time.time()-t0),'fps',flush=True)
h.menu('Preset',28); h.wait(.6); h.shot('a2')
print(h.frame()-f0,(h.frame()-f0)/(time.time()-t0),'fps')
