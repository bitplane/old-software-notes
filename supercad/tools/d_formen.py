from cad import *
new(); pattern(0,1); bar('filled')
arc('circle',60,65,30,0,30,100); arc('ellipse',160,65,40,20,200,130); rect(230,40,310,90); full('circle',370,65,30,0); full('ellipse',470,65,40,20)
line(1,0,0,1); lok(); bar('hollow')
arc('circle',60,165,30,0,30,100); arc('ellipse',160,165,40,20,200,130); rect(230,140,310,190); full('circle',370,165,30,0); full('ellipse',470,165,40,20)
line(0,1,2,3); lok(); arc('circle',60,280,40,0,20,110); arc('ellipse',160,280,50,25,20,110)
line(0,0,0,1); lok(); bar('line',.3); at((260,250),(360,240),(400,300),(290,330),(260,250)); end(260,250)
pattern(1,1); bar('kidney',1); do('k:Return','w:.8'); at((320,280)); settle(1)
save('FORMEN.ZNG'); off(); shot('formen')
