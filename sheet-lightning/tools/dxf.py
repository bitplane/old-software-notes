import sys
def read(fn):
    "entities of a DXF as (kind, {code:[values]})"
    L=[l.strip() for l in open(fn,encoding='latin1')]; P=list(zip(L[::2],L[1::2])); i=P.index(('2','ENTITIES')); out=[]
    for c,v in P[i+1:]:
        if c=='0':
            if v=='ENDSEC': break
            out.append((v,{}))
        elif out: out[-1][1].setdefault(int(c),[]).append(v)
    return out
def short(fn,a=0,b=60):
    for k,d in read(fn)[a:b]: print(k,' '.join(f"{c}:{'/'.join(v)}" for c,v in d.items()))
def polys(fn):
    out=[]
    for k,d in read(fn):
        if k=='POLYLINE': out.append([])
        elif k=='VERTEX': out[-1].append((float(d[10][0]),float(d[20][0])))
    return out
if __name__=='__main__': short(sys.argv[1],*map(int,sys.argv[2:]))
