from cad import *
# six layers with one lopsided thing each; layer 3 is hidden before saving
for n in range(6):
    edit('B%d'%(n+1)); line(n); lok(); bar('line',.3); x=40+90*n; at((x,60+20*n),(x+60,60+20*n),(x+60,160+20*n),(x,100+20*n)); end(x,100+20*n)
    write('E%d'%(n+1),x,200+20*n); menu('A',8,1)
    if n==0: shot('eb1')
save('EBENEN.ZNG'); shot('eb2')
menu('F',6,1); bar('B2',1.5); do('t:EBENE2.BID','k:Return','w:2'); shot('eb3')
menu('A',9,1); shot('eb4'); bar('B3',1.5); shot('eb5'); save('EBENENV.ZNG'); shot('eb6')
