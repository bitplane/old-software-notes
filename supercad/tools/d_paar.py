from cad import *
# the same one line, saved with one setting changed each time
new(); bar('line'); at((60,60),(161,80)); end(161,80); off()
save('PLINIE.ZNG')
menu('Z',2,1); save('PQUER.ZNG'); shot('pa1'); menu('Z',1,1); save('PADREI.ZNG'); shot('pa2'); menu('Z',3,1); menu('Z',6,1); save('PZOLL.ZNG'); shot('pa3'); menu('Z',5,1)
menu('B',6,1); shot('pa4'); menu('B',12,1); shot('pa5'); save('PSCHWARZ.ZNG'); menu('B',13,1); menu('B',7,1)
menu('B',4,1.5); shot('pa6'); menu('B',3,1.5); menu('B',1,1.5); save('PGROSS.ZNG'); bar('line'); at((101,61),(150,101)); end(150,101); off(); shot('pa7'); save('PFEIN.ZNG'); menu('B',1,1.5); bar('line'); at((101,61),(150,101)); end(150,101); off(); shot('pa8'); save('PFEINER.ZNG')
menu('B',3,1.5); shot('pa9'); menu('B',2,1.5); shot('pa10')
