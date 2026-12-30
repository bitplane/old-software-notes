from hand import *
h=Hand(); f0=h.frame(); t0=time.time(); at=h.at
def sp(n): print(n,h.frame()-f0,time.time()-t0,flush=True); h.shot(n)
h.command('MA 21,17;LT 45;PU;FD 1.5;PD;FD 5.5;PU;BK 7'); h.shot('e0'); h.key('Return'); h.wait(1)
for i in range(7): h.key('Undo'); h.wait(.7); h.key('Return'); h.wait(.7)
h.cmd('PD;MA 20,18;DA 72,30;DA 72,27.5'); h.cmd('DA 20,15.5;DA 20,18')
h.cmd('MA 31,20.5;DA 25,38;DA 61,38;DA 57,26.5'); h.move(500,60); sp('e1')
h.cmd('MA 51,22.6;DA 55,9;DA 57.5,9;DA 54,23.4'); h.move(500,60); sp('e2')
h.menu('Options',28+16*6); sp('e3'); h.key('Escape'); h.type('1.0'); h.key('Return'); h.wait(1)
h.click(*at(60,27.2)); h.click(*at(72,28.8)); sp('e4')
