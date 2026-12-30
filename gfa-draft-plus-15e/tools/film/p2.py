from hand import *
h=Hand(); f0=h.frame(); t0=time.time()
h.key('Escape'); h.type('12'); h.click(345,184); h.wait(.3); h.shot('b1'); h.click(72,361); h.wait(1); h.move(400,200); h.wait(.4); h.shot('b2')
h.menu('Options',252); h.move(400,120); h.wait(.4)
h.cmd('CI 11,14,8'); h.shot('b3')
h.cmd('MA 11,14;DA 64,27'); h.shot('b4')
print(h.frame()-f0,(h.frame()-f0)/(time.time()-t0),'fps')
