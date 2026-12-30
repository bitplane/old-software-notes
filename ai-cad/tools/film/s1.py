from rec import *
print(OX, OY)
t=time.time()
start('menu')
for i in (0,1,2,5): go(*M(i)); wait(0.2)
go(*M(0)); click(1.5); save(); a=[grab()]
start('entry')
enter(0.5); typ('W'); a.append(grab()); typ('100'); typ('100'); enter(0.8); a.append(grab())
typ('E'); typ('100'); typ('124'); a.append(grab()); enter(1.0); a.append(grab())
key('Up',0.6); a.append(grab()); save(); sheet('b1', a, 2); print(time.time()-t)
