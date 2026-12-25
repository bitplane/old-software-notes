from cad import *
# a lopsided symbol of five kinds of object, then copies of it, each changed with other buttons
new(); bar('hollow'); bar('line'); at((60,60),(120,60),(120,120),(60,90),(60,60)); end(60,60); bar('filled'); pattern(0,8); rect(66,64,80,72); bar('hollow'); circ(105,80,8)
write('R',90,75); off(); box(45,45,140,135); shot('sy1'); symbol('WINKEL',60,70,shots='sy'); unmark(); shot('sy4')
P=[()]+[(k,) for k in ('e2','e3','e4','e5','e6','e7')]+[('e2','e4'),('e2','e2'),('e6','e6'),('e7','e7')]
for i,k in enumerate(P): place(60,70,200+90*(i%5),80+100*(i//5),keys=k); shot('sz%d'%i); unmark()
save('SYMBOLE.ZNG'); shot('symbole')
menu('F',10,1); bar('S1',1.5); do('t:WINKEL.SMD','k:Return','w:2'); shot('sy5')
menu('F',6,1); bar('B1',1.5); do('t:SYMBOLE.BID','k:Return','w:2')
