"""chkflat.py NAME... - our flat patterns of pipes against NAMEF.DXF from the program. Nothing is turned or mirrored: x = radius times angle
from the seam, y = down from end 1. Only the height at which a pattern starts is taken from the DXF. Prints how far our corners are from its lines."""
import sys,math; sys.path.insert(0,'.'); import dxf,sheetlightning as s
def seg(p,a,b):
    d=(b[0]-a[0],b[1]-a[1]); L=d[0]**2+d[1]**2; t=0 if L==0 else max(0,min(1,((p[0]-a[0])*d[0]+(p[1]-a[1])*d[1])/L)); return math.dist(p,(a[0]+t*d[0],a[1]+t*d[1]))
for n in sys.argv[1:]:
    d=s.read(f'../drawings/{n}.GR'+('P' if n=='TEEOFF2' else 'D')); P=dxf.polys(f'../drawings/{n}F.DXF'); lines=[l for q in P for l in zip(q,q[1:])]; tops=sorted({max(y for x,y in q) for q in P})
    for p in d['parts']:
        if p['D'][0]!=p['D'][1] or p['sides'] or p['flags'][2]: continue
        at,L=s.flat(d,p); T=s.trimmed(d,p); pts=[(x,-y) for i,t in enumerate(T) for c in(t[0],t[1],*[v for h in t[2] if abs(h[0]-h[1])>1e-9 for v in h]) for x,y in [at(i,c)]]; top=max(y for x,y in pts); best=9e9
        for Y in tops: best=min(best,max(min(seg((x,y-top+Y),a,b) for a,b in lines) for x,y in pts))
        print(f'{n} piece {p["id"]}: worst of {len(pts)} points {best:.5f}')
