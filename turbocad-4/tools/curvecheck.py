"""curvecheck.py - compare the program's own DXF of its curves with the formulas"""
import re, subprocess, sys, os
def dxf(f):
    t=subprocess.run([sys.executable,'-I',os.path.dirname(os.path.realpath(__file__))+'/dxfpts.py',f],capture_output=True,text=True).stdout
    return [(float(a),float(b)) for a,b in re.findall(r'^VERTEX.*? 10=(\S+) 20=(\S+)',t,re.M)]
def bs(p,closed,n=20):
    o=[]
    if closed: p=p[:-1] if p[0]==p[-1] else p; m=len(p); q=[p[(i-1)%m] for i in range(m+3)]; s=m
    else: q=[tuple(2*a-b for a,b in zip(p[0],p[1]))]+p+[tuple(2*a-b for a,b in zip(p[-1],p[-2]))]; s=len(p)-1
    for i in range(s):
        for k in range(n+(i==s-1)):
            t=k/n; w=((1-t)**3/6,(3*t**3-6*t*t+4)/6,(-3*t**3+3*t*t+3*t+1)/6,t**3/6); o.append(tuple(sum(w[j]*q[i+j][c] for j in range(4)) for c in (0,1)))
    return o
def bz(p,n=20):
    o=[]; s=len(p)//3
    for i in range(s):
        for k in range(n+(i==s-1)):
            t=k/n; w=((1-t)**3,3*t*(1-t)**2,3*t*t*(1-t),t**3); o.append(tuple(sum(w[j]*p[3*i+j][c] for j in range(4)) for c in (0,1)))
    return o
def cmp(name,a,b): print(name,len(a),len(b),'worst %.7f'%max(max(abs(x-y) for x,y in zip(p,q)) for p,q in zip(a,b)))
cmp('spline',dxf('w/m-spline.dxf'),bs([(1,1),(2,4),(4,2),(6,5),(6.717822,2.842242)],0))
cmp('spline closed',dxf('w/m-splineclosed.dxf'),bs([(1,1),(2,4),(4,2),(6,5),(1,1)],1))
cmp('bezier',dxf('w/m-bezier.dxf'),bz([(1,1),(.4,1.8666667),(1,3.6666667),(2,4),(2.894427,4.298142),(3.085341,1.771335),(4,2),(5.165966,2.291492),(6.179379,3.811611),(6,5)]))
print(dxf('w/m-splineclosed.dxf')[:2])
def near(name,a,b): d=[min(max(abs(x-y) for x,y in zip(p,q)) for q in b) for p in a]; print(name,'nearest formula point, worst %.7f'%max(d),'; formula steps not used', [i for i,q in enumerate(b) if min(max(abs(x-y) for x,y in zip(p,q)) for p in a)>1e-5])
near('spline',dxf('w/m-spline.dxf'),bs([(1,1),(2,4),(4,2),(6,5),(6.717822,2.842242)],0))
near('closed',dxf('w/m-splineclosed.dxf'),bs([(1,1),(2,4),(4,2),(6,5),(1,1)],1))
