from cad import *
new('LINIEN'); tool('line')
for i in range(6): line(i+1,1,3,3); put(500,500+200*i,1700,600+200*i); none()
for i in range(5): line(1,i+1); put(2200,500+300*i,3400,600+300*i); none()
n=0
for b in (1,2,3):
    for e in (1,2,3): line(1,3,b,e); put(4000,300+300*n,5300,400+300*n); none(); n+=1
line(1,1,3,3); put(1700,2200,500,2900); none(); put(2200,2600,3000,2600); none(); put(3400,2900,3400,2100); none()
save(); shot('linien')
