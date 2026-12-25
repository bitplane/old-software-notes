"the same for pieces with corners: laid on by two far points, then all corners compared"
import sys,math,cmath; sys.path.insert(0,'.'); import dxf,sheetlightning as s
for n in sys.argv[1:]:
    p=s.read(f'../drawings/{n}.GRD')['parts'][0]; q=[complex(*v) for v in dxf.polys(f'../drawings/{n}F.DXF')[0][:-1]]; A,B=s.flat_sided(p); O=[complex(*v) for v in A+B]; best=9e9
    ends_=[complex(*v) for v in(A[0],A[-1],B[0],B[-1])]
    for a in q:
        for b in q:
            for m in(0,1):
                o=[z.conjugate() for z in O] if m else O; e=[z.conjugate() for z in ends_] if m else ends_
                if abs(abs(a-b)-abs(e[0]-e[1]))>.5 or abs(a-b)<1e-6: continue
                t=(b-a)/(e[1]-e[0]); t/=abs(t); r=[(z-e[0])*t+a for z in o]; best=min(best,max(min(abs(z-w) for w in r) for z in q))
    print(n,'worst corner %.4f'%best)
