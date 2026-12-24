# writes our own CONTOURS.NET and CONTOURS.TIC. The heights are a slope: height = 10 + (north-1000)/10, so the contours of 12 to 20 run due east
import os; d='/home/USER/tmp/cc-surveyor-learn/c/S/'
P={1:(1000,2000),2:(1000,2100),3:(1080,2130),4:(1060,1980),5:(1120,2050)}; T=[(1,2),(2,3),(3,5),(5,4),(4,1),(1,3),(4,3)]
open(d+'CONTOURS.NET','w',newline='').write(''.join(f' {a} , {b} \r\n' for a,b in T))
tics=[];lines=[]
for h in (12,14,16,18,20):
    n=1000+(h-10)*10; r=set()
    for a,b in T:
        (n1,e1),(n2,e2)=P[a],P[b]
        if min(n1,n2)<n<max(n1,n2): r.add(round(e1+(e2-e1)*(n-n1)/(n2-n1),3))
        elif n1==n and n2!=n: r.add(float(e1))
        elif n2==n and n1!=n: r.add(float(e2))
    r=sorted(r); k=len(tics); tics+=[(e,n,h) for e in r]; lines+=[(k+i,k+i+1) for i in range(len(r)-1)]
open(d+'CONTOURS.TIC','w',newline='').write(''.join(f'{e:.3f},{n:.3f},{h:.1f}\r\n' for e,n,h in tics)+'-1,-1,-1\r\n'+''.join(f'{a},{b}\r\n' for a,b in lines))
print(open(d+'CONTOURS.TIC').read())
