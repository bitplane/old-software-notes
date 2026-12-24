#!/usr/bin/python3
# spec.py NAME... - is the .FEM that CADRE saved the same as the .json that was typed?
import json,sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import fecheck as fc
D=os.path.expanduser("~/tmp/cadre-learn/"); T=dict(straight=1,tapered=2,pinned=3)
for n in sys.argv[1:]:
    J=json.load(open(D+"models/"+n+".json")); M=fc.read(D+"work/"+n+".FEM"); bad=[]; e=lambda a,b:abs(a-b)<=1e-6*max(abs(a),abs(b),1e-30)
    P={k[3]:k[:3] for k in M['nodes']}
    for q in J["nodes"]:
        if q[0] not in P or not all(e(float(a),b) for a,b in zip(q[1:],P[q[0]])): bad.append(("node",q))
    if len(P)!=len(J["nodes"]): bad.append("number of nodes")
    E={(float(a[2]),float(a[3])):(float(a[4]),int(a[1]),v) for a,v in M['el']}
    for o,a,r,s in J["elements"]:
        g=E.get((float(o),float(a))); q=J["sections"][s]; w=[float(z) for z in q[1:]]
        if not g or g[0]!=r or g[1]!=T[q[0]] or not all(e(x,y) for x,y in zip(w,g[2])): bad.append(("element",o,a,s,g))
    if len(E)!=len(J["elements"]): bad.append("number of elements")
    B={b[7]:b[1:7] for b in M['bounds']}
    for k,b in J["bounds"]:
        if not all(e({'fix':1e-90,'free':0}.get(x,x),y) for x,y in zip(b,B.get(k,[9]*6))): bad.append(("bound",k,b,B.get(k)))
    L={l[7]:l[1:7] for l in M['loads']}
    for l in J["loads"]:
        if not all(e(float(x),y) for x,y in zip(l[1:],L.get(l[0],[9]*6))): bad.append(("load",l,L.get(l[0])))
    I={m[0]:m[1:] for m in M['inertia']}
    for m in J.get("mass",[]):
        g=I.get(m[0]); c=m[6:9] if len(m)>6 else P[m[0]]
        if not g or not all(e(float(x),y) for x,y in zip(list(m[2:6])+list(c),g)) or [int(q in m[1]) for q in 'XYZxyz']!=[int(x!=0) for x in L.get(m[0],[9]*6)]: bad.append(("mass",m,g,L.get(m[0])))
    print("%-9s"%n,"same as typed" if not bad else bad)
