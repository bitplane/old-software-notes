#!/usr/bin/env python3
"""lin2svg.py NAME [OUT.svg] - reads NAME.lin and NAME.pln written by ARKEY's Save Hidd and draws the lines.
See notes/format.md. Coordinates are those of the view (-1..1 about its centre, y up); z is depth."""
import sys,struct
def records(path,size):
    b=open(path,'rb').read()
    if len(b)%size: sys.exit(f'{path}: {len(b)} bytes is not a multiple of {size}')
    return [b[i:i+size] for i in range(0,len(b)-size,size)]   # the last record is a trailer
def lines(path):
    out=[]
    for r in records(path,36):
        x,y,dx,dy,z,dz=struct.unpack('>6f',r[2:26])
        out.append(dict(p1=(x,y,z),p2=(x+dx,y+dy,z+dz),refs=struct.unpack('>5h',r[26:36])))
    return out
def planes(path):
    out=[]
    for r in records(path,44):
        v=struct.unpack('>10f',r[2:42])
        out.append(dict(plane=v[:4],xrange=v[4:6],yrange=v[6:8],zrange=v[8:10],number=struct.unpack('>H',r[42:44])[0]))
    return out
if __name__=='__main__':
    n=sys.argv[1]; n=n[:-4] if n.lower().endswith(('.lin','.pln')) else n
    L=lines(n+'.lin'); P=planes(n+'.pln')
    print(f'{len(L)} lines, {len(P)} planes')
    for l in L: print('  line (%.4f %.4f %.1f) - (%.4f %.4f %.1f)'%(l['p1']+l['p2']), l['refs'])
    for p in P: print('  plane %d  a b c d = %.4g %.4g %.4g %.4g'%((p['number'],)+p['plane']))
    xs=[q[0] for l in L for q in (l['p1'],l['p2'])]; ys=[q[1] for l in L for q in (l['p1'],l['p2'])]
    if L:
        k=max(1,*[abs(v) for v in xs+ys])
        svg=[f'<svg xmlns="http://www.w3.org/2000/svg" width="640" height="640" viewBox="{-k*1.05} {-k*1.05} {k*2.1} {k*2.1}" style="background:#fff">']
        svg+=[f'<line x1="{a[0]}" y1="{-a[1]}" x2="{b[0]}" y2="{-b[1]}" stroke="black" stroke-width="{k/300}"/>' for a,b in ((l['p1'],l['p2']) for l in L)]
        open(sys.argv[2] if len(sys.argv)>2 else n+'.svg','w').write('\n'.join(svg+['</svg>\n']))
