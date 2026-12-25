"""open.py FILE... - pieces missing from the cut face: open edges that aren't on the outline, and the gap's height"""
import sys,os; sys.path.insert(0,os.path.expanduser('~/tmp/cad-3d-learn/tools')); import c3d
for fn in sys.argv[1:]:
    h,ob,r=c3d.read(open(fn,'rb').read())
    for n,p,f,_ in ob:
        E={}
        for t in f:
            for a,b in ((0,1),(1,2),(2,0)):
                e=(t[a],t[b]); E[e]=E.get(e,0)+1
        o=[(a,b) for (a,b) in E if (b,a) not in E]
        print(os.path.basename(fn),n[:5],len(p),'points, open sides',[[tuple(round(c,2) for c in p[i]) for i in e] for e in o])
