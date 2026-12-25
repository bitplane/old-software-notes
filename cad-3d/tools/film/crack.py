"""crack.py FILE... - how much of the cut face isn't covered: points inside the knob's outline and outside the hole"""
import sys,os; sys.path.insert(0,os.path.expanduser('~/tmp/cad-3d-learn/tools')); import c3d
for fn in sys.argv[1:]:
    h,ob,r=c3d.read(open(fn,'rb').read()); n,p,f,_=ob[0]
    if len(ob)>1 and len(p)==179: print(fn[-7:],'not cut'); continue
    X=max(q[0] for q in p); T=[[(p[i][1],p[i][2]) for i in t[:3]] for t in f if all(abs(p[i][0]-X)<.05 for i in t[:3])]
    TOP=max([p[i][2] for t in f if t[4]==3 for i in t[:3]])+.05
    far=[t for t in f if max(abs(c) for i in t[:3] for c in p[i])>13]
    def ins(t,y,z):
        s=[(b[0]-a[0])*(z-a[1])-(b[1]-a[1])*(y-a[0]) for a,b in zip(t,t[1:]+t[:1])]; return min(s)>=0 or max(s)<=0
    miss=[]; N=0
    for j in range(150):
        z=-11.15+j*.149
        row=[(-13+.05*i,any(ins(t,-13+.05*i,z) for t in T)) for i in range(521)]; ys=[y for y,c in row if c]
        if not ys: miss.append('row'); continue
        N+=len(row); miss+=[(round(y,2),round(z,2)) for y,c in row if not c and ys[0]<y<ys[-1] and not(abs(y)<1.62 and z<TOP)]
    print(os.path.basename(fn),len(T),'triangles, uncovered points',len(miss),'faces far out',len(far),sorted({z for m in miss if m!="row" for z in [m[1]]}),miss[::12])
