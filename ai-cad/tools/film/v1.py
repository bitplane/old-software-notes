from rec import *
import sys, time
t=time.time(); click(0.6); shot('v0')
start('menu'); wait(0.5)
for i in (0,1,2,5): go(*M(i)); wait(0.3)
go(592,104); click(2.0, 0.08); wait(0.5); save(); print(round(time.time()-t), flush=True)
start('entry'); enter(0.6); typ('W', settle=0.6); typ('100', settle=0.6); typ('100', settle=0.6); enter(1.0)
wait(0.5); typ('E', settle=0.6); typ('100', settle=0.6); typ('124', settle=0.6); enter(1.2)
key('Up', 0.8); save(); shot('v1'); print(round(time.time()-t))
