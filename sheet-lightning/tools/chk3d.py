"compares the ends of our wires with the 3D DXF of the program (before or without a cut)"
import sys; sys.path.insert(0,'.'); import dxf,sheetlightning as s
for n in sys.argv[1:]:
    w=[(tuple(round(float(d[c][0]),3) for c in(10,20,30)),tuple(round(float(d[c][0]),3) for c in(11,21,31))) for k,d in dxf.read(f'../drawings/{n}W.DXF') if k=='LINE']
    m=[(a,b) for p in s.read(f'../drawings/{n}.GRD')['parts'] for a,b in s.wire(p)]
    P=set(x for l in w for x in l); Q=[x for l in m for x in l]
    d=lambda a,b:max(abs(x-y) for x,y in zip(a,b))
    e1=max(min(d(a,b) for b in Q) for a in P); e2=max(min(d(a,b) for b in P) for a in Q)
    U=set((tuple(sorted(l))) for l in w if l[0]!=l[1]); V=set(tuple(sorted(tuple(round(c+0,3)+0.0 for c in x) for x in l)) for l in m); V=set(l for l in V if l[0]!=l[1])
    near=lambda l,S: any(max(d(l[0],k[0]),d(l[1],k[1]))<.003 or max(d(l[0],k[1]),d(l[1],k[0]))<.003 for k in S)
    print(n,'lines',len(w),len(m),'worst point',round(e1,4),round(e2,4),'lines not in ours',sum(not near(l,V) for l in U),'of ours not in theirs',sum(not near(l,U) for l in V))
