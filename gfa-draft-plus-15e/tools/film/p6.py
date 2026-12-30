from hand import *
h=Hand(); f0=h.frame(); t0=time.time(); at=h.at
def sp(n): print(n,h.frame()-f0,time.time()-t0,flush=True); h.shot(n)
h.key('Escape'); h.wait(.5)
h.menu('Preset',28); h.wait(.5); h.key('Escape'); h.wait(.4); h.type('12',.15); h.wait(.3); h.shot('f0'); h.click(72,361); h.wait(1)
h.menu('Image',100); h.wait(.8); h.shot('f1'); h.click(267,232); h.wait(1.5); h.move(400,200); sp('f2')
h.menu('Options',252); h.move(500,120); h.wait(.4)
h.cmd('CI 21,17,8;CI 21,17,7;CI 21,17,1.5')
h.cmd('MA 20,18;DA 72,30;DA 72,27.5'); h.cmd('DA 20,15.5;DA 20,18')
h.cmd('MA 31,20.5;DA 25,38;DA 61,38;DA 57,26.5'); h.move(500,60); sp('f3')
h.cmd('MA 51,22.6;DA 55,9;DA 57.5,9;DA 54,23.4'); h.move(500,60); sp('f4')
h.menu('Options',28+16*6); h.wait(.5); h.key('Escape'); h.wait(.4); h.type('1.0'); h.wait(.3); sp('f5'); h.key('Return'); h.wait(1)
h.click(*at(60,27.2)); h.click(*at(72,28.8)); h.wait(.5); sp('f6')
