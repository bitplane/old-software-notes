from hand import *
h=Hand(); f0=h.frame(); t0=time.time(); at=h.at
def sp(n): print(n,h.frame()-f0,time.time()-t0,flush=True)
h.menu('Image',100); h.click(267,232); h.wait(1.2); h.shot('c1'); sp(1)
h.click(*at(6,9)); h.move(*at(87,9)); h.press(); h.shot('c2'); h.hold(); h.shot('c3'); sp(2)
h.menu('Options',252); h.move(500,120); h.wait(.4)
h.cmd('CI 21,17,8;CI 21,17,7;CI 21,17,1.5'); h.shot('c4'); sp(3)
h.cmd('MA 21,17;LT 45;PU;FD 1.5;PD;FD 5.5;PU;BK 7'); h.shot('c5'); sp(4)
h.key('Undo'); h.wait(1); h.shot('c6'); h.key('Return'); h.wait(1.2); h.shot('c7'); sp(5)
