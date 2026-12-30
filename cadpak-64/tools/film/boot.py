from cp import *
T0=time.time(); b=Cad(); b.cmd(0x81)
b.setirq(); b.wait(4)
b.type('load"kbcadpak-64",8{R}'); b.until(r'ready\.[\s\S]*loading[\s\S]*ready',300,1); print('loaded',time.time()-T0,flush=True)
b.type('run{R}'); b.until('selection',600,1); b.wait(1); b.type('3{R}'); b.until('mall',600,1); b.wait(1); b.show('size q')
b.type('s'); b.wait(2.5); b.show('after s')
for i in range(4): b.type('{R}'); b.wait(3)
b.until('screen2=',300,1); b.wait(3); b.show('main'); b.snap('main0'); print('main',b.n/60,time.time()-T0)
