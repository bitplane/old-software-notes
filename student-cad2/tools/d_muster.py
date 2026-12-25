from cad import *
new('MUSTER'); tool('fbox')
for r in range(1,7):
    for c in range(1,7): fill(c,r); put(300+700*(c-1),200+450*(r-1),800+700*(c-1),500+450*(r-1)); none()
do('i:S,4','w:.6','l:421,127','k:Return','w:.8'); put(4700,900,5900,1300); none()
fill(1,5); tool('fcircle'); put(5000,1900,5300,1900); none(); tool('pie'); put(5700,2000,6000,2000); none()
border(); tool('fbox'); put(4700,2500,5300,2900); none(); border(); put(5500,2500,6000,2900); none()
save(); shot('muster')
