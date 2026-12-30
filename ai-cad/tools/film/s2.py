from rec import *
t=time.time()
start('menu2'); press(*F(10), 1.0); a=[grab()]
press(*M(1), 2.5); a.append(grab()); save(); sheet('b2', a, 2)
wait(2); a.append(grab()); 
start('trav1'); press(*M(0), 2.5); a.append(grab()); sheet('b2', a, 2); save(); print(time.time()-t)
