"""c3d.py FILE... [-v] [-c OTHER] - writes out what a CAD-3D 1.0 .3d file holds; -v with all points and faces, -c compares the bytes of two files."""
import sys,struct
def ffp(b):
    """Motorola fast floating point: 24 bits of fraction, then the sign bit and an exponent with 64 added"""
    if not b[3]&127 and not any(b[:3]): return 0.0
    v=int.from_bytes(b[:3],'big')/2**24*2.0**((b[3]&127)-64); return -v if b[3]&128 else v
def read(d):
    if d[:2]!=b'==': raise SystemExit('not a version 1 file: '+d[:4].hex())
    n,*h=struct.unpack('>16h',d[2:34]); o=34; objs=[]
    for i in range(n):
        name=d[o:o+9]; nv,=struct.unpack('>H',d[o+9:o+11]); o+=11
        c=[[ffp(d[o+(k*nv+j)*4:]) for j in range(nv)] for k in range(3)]; raw=[[d[o+(k*nv+j)*4:][:4].hex() for j in range(nv)] for k in range(3)]; o+=12*nv
        nf,=struct.unpack('>H',d[o:o+2]); o+=2
        f=[struct.unpack('>3HBB',d[o+8*j:o+8*j+8]) for j in range(nf)]; o+=8*nf
        objs.append((name,list(zip(*c)),f,list(zip(*raw))))
    return h,objs,d[o:]
def volume(p,f): return sum(p[a][0]*(p[b][1]*p[c][2]-p[b][2]*p[c][1])-p[a][1]*(p[b][0]*p[c][2]-p[b][2]*p[c][0])+p[a][2]*(p[b][0]*p[c][1]-p[b][1]*p[c][0]) for a,b,c,_,_ in f)/6
def open_edges(p,f):
    """sides that aren't used once in each direction, so 0 for a closed solid"""
    e={}
    for a,b,c,_,_ in f:
        for i,j in ((a,b),(b,c),(c,a)): e[i,j]=e.get((i,j),0)+1
    return sum(e.get((j,i),0)!=n for (i,j),n in e.items())
def show(fn,v):
    d=open(fn,'rb').read(); h,ob,rest=read(d); print(f'{fn.split("/")[-1]}: {len(d)} bytes, {len(ob)} objects; lights on {h[:3]} strength {h[3:6]} then {h[6:9]} {h[9:12]} {h[12:]}; {len(rest)} bytes after the end {rest[:16].hex()}')
    for n,p,f,r in ob:
        print(f'  {n[:9]!r} {len(p)} points, {len(f)} faces, volume {volume(p,f):.3f}, {open_edges(p,f)} open sides, colours {dict((c,sum(q[4]==c for q in f)) for c in sorted(set(q[4] for q in f)))}, sides {dict((c,sum(q[3]==c for q in f)) for c in sorted(set(q[3] for q in f)))}; '+' '.join(f'{a} {min(q[i] for q in p):.4f}..{max(q[i] for q in p):.4f}' for i,a in enumerate('xyz') if p))
        if v:
            for i,q in enumerate(p): print('   ',i,*(f'{x:.5f}' for x in q),*r[i])
            for i,q in enumerate(f): print('    face',i,*q)
if __name__=='__main__':
    a=sys.argv[1:]; v='-v' in a; a=[x for x in a if x!='-v']
    if '-c' in a:
        i=a.index('-c'); x=open(a[i-1],'rb').read(); y=open(a[i+1],'rb').read(); print(len(x),len(y),'different at',[(hex(k),x[k],y[k]) for k in range(min(len(x),len(y))) if x[k]!=y[k]][:60])
    else:
        for f in a: show(f,v)
