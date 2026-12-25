from cad import *
menu('F',1,1.5); do('t:SYMBOLE.ZNG','k:Return','w:3'); settle(); menu('F',6,1); bar('B1',1.5); do('t:SYMBOLE.BID','k:Return','w:2'); settle(); shot('sb1')
# afterwards: delete the symbol from its page, and see what the copies do. Not saved over anything
menu('A',7,1); bar('B1',1); settle(); menu('A',14,1); settle(); shot('sb2'); do('k:Return','w:.6'); bar('S1',1.5); settle(); shot('sb3'); do('c:60,70','w:1'); settle(); shot('sb4')
