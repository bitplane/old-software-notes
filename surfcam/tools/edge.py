# edge.py FILE... - follow each surface's chain of trimming curves, on side A or B of each table
import sys,struct,os,importlib.util
sp=importlib.util.spec_from_file_location('rd',os.path.join(os.path.dirname(os.path.abspath(__file__)),'rd.py')); rd=importlib.util.module_from_spec(sp); sp.loader.exec_module(rd)
def edge(t):
    n,A,B,nA,nB,f1,f2,fl,own,i0,x0,i1,x1=struct.unpack_from('<HIIIIffHIHfHf',t,0)
    return n,(A,B),(nA,nB),fl,own,(i0,x0,i1,x1),(f1,f2),[struct.unpack_from('<5f',t,44+20*i) for i in range(n)]
def chain(R,s):
    b=R[s][5]; c,=struct.unpack_from('<I',b,84 if R[s][1]==5 else 64); out=[]
    while c and len(out)<99:
        if c not in R or not R[c][6]: out.append((c,None)); break
        e=edge(R[c][6]); side=0 if e[1][0]==s else 1 if e[1][1]==s else None
        if side is None: out.append((c,None)); break
        n,_,nx,fl,own,(i0,x0,i1,x1),_,uv=e
        def at(i,x):
            if i+1>=n: return uv[-1][2*side:2*side+2]
            return tuple(uv[i][2*side+k]*(1-x)+uv[i+1][2*side+k]*x for k in(0,1))
        pts=[at(i0,x0)]+[tuple(uv[i][2*side:2*side+2]) for i in range(i0+1,min(i1,n-1)+1)]+[at(i1,x1)]
        out.append((c,side,fl,own,pts,n,(i0,round(x0,3),i1,round(x1,3)))); c=nx[side]
    return out
def area(q): return sum(q[i][0]*q[(i+1)%len(q)][1]-q[(i+1)%len(q)][0]*q[i][1] for i in range(len(q)))/2
if __name__=='__main__':
  for f in sys.argv[1:]:
    d=open(f,'rb').read(); R={r[0]:r for r in rd.recs(d)}; print('==',os.path.basename(f))
    for s,r in R.items():
        if r[1] in(5,13):
            ch=chain(R,s)
            if not ch: continue
            print(' surface',s,'k%d'%r[1],rd.D(r[5],16,4) if r[1]==13 else struct.unpack_from('<HH',r[5],8))
            for e in ch:
                if e[1] is None: print('   ? ',e[0]); continue
                c,side,fl,own,p,n,rg=e; print('   %d %s %s own %d %d..  %.3f,%.3f -> %.3f,%.3f'%(c,'AB'[side],format(fl,'016b'),own,n,*p[0],*p[-1]),rg)
