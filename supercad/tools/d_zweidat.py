from cad import *
# symbols from two files: S1 made here and saved by itself, S2 loaded from WINKEL.SMD
new(); bar('hollow'); circ(80,80,20); rect(70,70,110,90); off(); box(45,45,130,120); symbol('RING',70,70); unmark(); shot('zd1')
menu('F',10,1); bar('S1',1.5); do('t:RING.SMD','k:Return','w:2'); settle(); shot('zd2')
menu('F',9,1); bar('S2',1.5); shot('zd3'); do('t:WINKEL.SMD','k:Return','w:3'); settle(); shot('zd4')
edit('B1'); place(70,70,250,80); unmark(); place(60,70,350,80,s='S2',keys=('e2','e6')); unmark(); shot('zd5')
edit('B2'); shot('zd6'); place(60,70,450,200,s='S2'); unmark(); save('ZWEIDAT.ZNG'); shot('zd7')
