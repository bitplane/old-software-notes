from hand import *
h=Hand(); h.wait_frame(71*20); f0=h.frame(); t0=time.time(); at=h.at
def sp(n): print(n,h.frame()-f0,time.time()-t0,flush=True)
print(h.pos()); h.move(300,350); print(h.pos()); h.name('A.000'); sp(0); h.shot('d0')
h.menu('Preset',28); h.wait(.3); h.key('Escape'); h.type('12'); h.click(345,184); h.wait(.3); h.click(72,361); h.wait(1); sp(1)
h.click(*at(6,9)); h.move(*at(87,9)); h.press(); h.shot('d1'); h.hold(); h.shot('d2'); sp(2)
h.menu('Options',252); h.move(500,120); h.wait(.4)
h.cmd('CI 21,17,8;CI 21,17,7;CI 21,17,1.5'); sp(3)
h.command('MA 21,17;LT 45;PU;FD 1.5;PD;FD 5.5;PU;BK 7'); h.shot('d3'); h.key('Return'); h.wait(1)
for i in range(7): h.key('Undo'); h.wait(.8); h.key('Return'); h.wait(.8)
h.move(500,60); h.shot('d4'); sp(4)
