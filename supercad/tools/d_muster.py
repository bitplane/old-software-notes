from cad import *
new(); bar('filled')
for n in range(36): c,r=n//9,n%9; pattern(c,r); rect(30+70*c,30+38*r,80+70*c,58+38*r)
# the same shapes in other kinds, with one pattern each
pattern(0,0); rect(340,30,390,58); pattern(3,3); full('circle',365,110,28,0); pattern(2,1); full('ellipse',365,180,40,20); pattern(1,0); arc('circle',340,270,50,0,20,70); pattern(0,8); arc('ellipse',340,340,60,25,20,70)
save('MUSTER.ZNG'); off(); shot('muster')
