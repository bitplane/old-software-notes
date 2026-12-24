# mkiges.py OUTDIR - write our own small IGES files with known geometry, one topic each
import sys,math,os
class I:
    def __init__(s,unit='IN',name='PART'):
        s.e=[];s.unit=unit;s.name=name
    def add(s,t,par,form=0,level=0,color=0,matrix=0,status='00000000'):
        s.e.append((t,par,form,level,color,matrix,status)); return 2*len(s.e)-1
    def save(s,fn):
        def H(x): return '%dH%s'%(len(x),x)
        def num(v):
            if isinstance(v,int): return str(v)
            if isinstance(v,str): return v
            r=repr(float(v)); return r.replace('e','D') if 'e' in r else r
        S=['Test part'.ljust(72)]
        g=[H(','),H(';'),H(s.name),H(s.name+'.IGS'),H('OWN'),H('1.0'),32,38,6,308,15,H(s.name),1.0,1 if s.unit=='IN' else 2,H(s.unit),1,0.01,H('961201.120000'),0.00001,20.0,H('NONE'),H('NONE'),6,0]
        def wrap(toks,w):
            L=[];c=''
            for i,t in enumerate(toks):
                t=num(t)+(';' if i==len(toks)-1 else ',')
                if len(c)+len(t)>w: L.append(c);c=''
                c+=t
            return L+[c]
        G=wrap(g,72); D=[];P=[]
        for n,(t,par,form,lev,col,mat,st) in enumerate(s.e):
            pl=wrap([t]+par,64); p0=len(P)+1
            for l in pl: P.append(l.ljust(64)+'%8d'%(2*n+1))
            D.append('%8d%8d%8d%8d%8d%8d%8d%8d%8s'%(t,p0,0,0,lev,0,mat,0,st)); D.append('%8d%8d%8d%8d%8d%8s%8s%8s%8d'%(t,0,col,len(pl),form,'','','',0))
        with open(fn,'w',newline='') as f:
            for c,L in(('S',S),('G',G),('D',D),('P',P)):
                for i,l in enumerate(L): f.write(l.ljust(72)+c+'%7d'%(i+1)+'\r\n')
            f.write(('S%7dG%7dD%7dP%7d'%(len(S),len(G),len(D),len(P))).ljust(72)+'T%7d'%1+'\r\n')
def flat(p): return [float(c) for q in p for c in q]
def nurb(k,U,P,W,closed=0,planar=0): # degree k
    return [len(P)-1,k,planar,closed,0 if len(set(W))>1 else 1,0]+[float(u) for u in U]+[float(w) for w in W]+flat(P)+[float(U[k]),float(U[-k-1]),0.0,0.0,1.0]
r2=math.sqrt(.5)
def circle(cx,cy,z,r,ccw=True):
    P=[(1,0),(1,1),(0,1),(-1,1),(-1,0),(-1,-1),(0,-1),(1,-1),(1,0)]
    if not ccw:P=P[::-1]
    return nurb(2,[0,0,0,1,1,2,2,3,3,4,4,4],[(cx+r*x,cy+r*y,z) for x,y in P],[1,r2]*4+[1],1,1)
def rect(x0,y0,x1,y1,z=0.): return nurb(1,[0,0,1,2,3,4,4],[(x0,y0,z),(x1,y0,z),(x1,y1,z),(x0,y1,z),(x0,y0,z)],[1]*5,1,1)
def surf(k,l,U,V,P,W,n,m): # P,W lists with u fastest; n x m points
    return [n-1,m-1,k,l,0,0,0 if len(set(W))>1 else 1,0,0]+[float(x) for x in U]+[float(x) for x in V]+[float(w) for w in W]+flat(P)+[float(U[k]),float(U[-k-1]),float(V[l]),float(V[-l-1])]
def plane(x0,y0,x1,y1,z=0.): return surf(1,1,[x0,x0,x1,x1],[y0,y0,y1,y1],[(x0,y0,z),(x1,y0,z),(x0,y1,z),(x1,y1,z)],[1]*4,2,2)
def trim(g,s,outer,inner,**k):
    def cos(c): # curve on surface: the plane's u,v are x,y, so the same numbers serve twice
        b=g.add(126,c,status='00010500'); x=g.add(126,c,status='00010000'); return g.add(142,[0,s,b,x,3],status='00010000')
    o=cos(outer) if outer else 0; i=[cos(c) for c in inner]
    g.add(144,[s,1 if outer else 0,len(i),o]+i,**k)
def main(o):
    for u in('IN','MM'):
        g=I(u,'POINTS')
        for i,p in enumerate([(0,0,0),(1,2,3),(-4,5,-6),(10,0,0)]): g.add(116,[float(c) for c in p]+[0],level=i,color=i+1)
        g.add(110,flat([(0,0,0),(10,0,0)]),level=4,color=5); g.save(o+'/pts%s.igs'%u.lower())
    g=I(name='ARCS')
    g.add(100,[0.,0.,0.,2.,0.,2.,0.],level=1,color=2)                 # full circle r2 at 0,0
    g.add(100,[1.,5.,0.,8.,0.,5.,3.],level=1,color=3)                 # quarter r3, centre 5,0,1
    m=g.add(124,[1.,0.,0.,0.,0.,0.,-1.,0.,0.,1.,0.,0.],status='00010000')   # x->x, y->z, z->-y
    g.add(100,[0.,0.,0.,2.,0.,-2.,0.],level=2,color=4,matrix=m)       # half circle standing in XZ
    m=g.add(124,[0.,0.,1.,7.,1.,0.,0.,0.,0.,1.,0.,0.],status='00010000')    # x->y, y->z, z->x
    g.add(100,[0.,0.,0.,1.,0.,0.,1.],level=2,color=5,matrix=m); g.save(o+'/arcs.igs')
    g=I(name='CURVES')
    g.add(126,nurb(1,[0,0,1,2,2],[(0,0,0),(1,1,0),(2,0,0)],[1]*3),color=2)
    g.add(126,nurb(3,[0,0,0,0,1,1,1,1],[(0,2,0),(1,4,1),(2,0,2),(3,2,3)],[1]*4),color=3)
    g.add(126,nurb(2,[0,0,0,1,1,1],[(5,0,0),(5,2,0),(3,2,0)],[1,r2,1]),color=4)
    g.add(126,circle(8,1,0,1),color=5)
    # parametric spline, one cubic piece: x=t*4, y=t^2, z=t^3-t  (0<=t<=1), type 3
    g.add(112,[3,1,3,1,0.,1., 10.,4.,0.,0., 0.,0.,1.,0., 0.,-1.,0.,1., 14.,4.,0.,0.,1.,2.,1.,0.,0.,2.,3.,1.],color=6)
    g.save(o+'/curves.igs')
    g=I(name='SURFS')
    g.add(128,plane(0.,0.,4.,3.),color=2,level=1)
    g.add(128,surf(2,1,[0,0,0,1,1,1],[0,0,1,1],[(7,0,0),(7,0,2),(5,0,2),(7,3,0),(7,3,2),(5,3,2)],[1,r2,1,1,r2,1],3,2),color=3,level=2) # quarter of a cylinder r2
    a=g.add(110,[0.,5.,0.,4.,5.,0.],status='00010000');b=g.add(110,[0.,8.,0.,4.,8.,2.],status='00010000'); g.add(118,[a,b,0,0],color=4,level=3)
    a=g.add(110,[10.,0.,0.,10.,0.,1.],status='00010000');b=g.add(110,[12.,0.,0.,12.,0.,4.],status='00010000'); g.add(120,[a,b,0.,math.pi/2],color=5,level=4)
    P=[(x,y+10,(x-1.5)**2/2+(y-1.5)**2/4) for y in range(4) for x in range(4)]
    g.add(128,surf(3,3,[0]*4+[1]*4,[0]*4+[1]*4,P,[1]*16,4,4),color=6,level=5)
    g.save(o+'/surfs.igs')
    for n,ou,inn in(('tin',circle(5,4,0,3),[]),('tout',None,[circle(5,4,0,3,False)]),('tboth',rect(1,1,9,7),[circle(5,4,0,2,False)]),('tincw',circle(5,4,0,3,False),[]),('ttwo',None,[circle(3,4,0,1.5,False),circle(7,4,0,1.5,False)])):
        g=I(name=n.upper()); s=g.add(128,plane(0.,0.,10.,8.),status='00010000' ); trim(g,s,ou,inn,color=3,level=1); g.save(o+'/%s.igs'%n)
if __name__=="__main__": main(sys.argv[1])
