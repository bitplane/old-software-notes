#!/usr/bin/env python3
"""cmpdxf.py DRAWINGDIR DXFDIR - checks what riscad.py reads against the DXF that !RiscDXF wrote from the same drawing
(points, lines, circles, arcs and text; dimensions and symbols are only counted)."""
import sys,os,math,struct,collections
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import riscad as R
def dxf(f):
    l=[x.strip() if i%2==0 else x for i,x in enumerate(open(f,'rb').read().decode('latin-1').replace('\r\n','\n').replace('\r','\n').split('\n'))]
    p=[(int(l[i]),l[i+1]) for i in range(0,len(l)-1,2) if l[i].lstrip('-').isdigit()]
    out=[]; sec=''; cur=None
    for i,(c,v) in enumerate(p):
        if c==0:
            if cur and sec=='ENTITIES': out.append(cur)
            cur=dict(t=v); 
            if v=='ENDSEC': sec=''
        elif c==2 and cur and cur['t']=='SECTION': sec=v; cur=None
        elif cur is not None: cur[c]=v
    return out
def n(*v): return tuple(round(x+0.0,1)+0.0 for x in v)
def ours(d):
    out=collections.Counter(); ox,oy,unit=struct.unpack_from('<3i',d,24)
    def w(o,e):
        for t,layer,fl,box,b,s,x in R.records(d,o,e):
            if t==0xC8: w(s,x); continue
            v=[q/1000 for q in R.ints(b)]
            if t==1: out['POINT',n(v[0],v[1])]+=1
            elif t==2: out['LINE',tuple(sorted((n(v[0],v[1]),n(v[2],v[3]))))]+=1
            elif t==3: out['CIRCLE',n(v[2],v[3],math.hypot(v[0]-v[2],v[1]-v[3]))]+=1
            elif t==4: out['ARC',n(v[2],v[3],math.hypot(v[4]-v[2],v[5]-v[3])),tuple(round(math.degrees(math.atan2(q,p)))%360 for p,q in((v[4]-v[2],v[5]-v[3]),(v[0]-v[2],v[1]-v[3])))]+=1
            elif t==5: out['TEXT',R.string(b[16:]).strip()]+=1
            else: out['other']+=1
    w(0x4C8,len(d)); return out
def theirs(f):
    out=collections.Counter()
    for e in dxf(f):
        g=lambda c: float(e.get(c,0)); t=e['t']
        if t=='POINT': out[t,n(g(10),g(20))]+=1
        elif t=='LINE': out[t,tuple(sorted((n(g(10),g(20)),n(g(11),g(21)))))]+=1
        elif t=='CIRCLE': out[t,n(g(10),g(20),g(40))]+=1
        elif t=='ARC': out[t,n(g(10),g(20),g(40)),(round(g(50))%360,round(g(51))%360)]+=1
        elif t=='TEXT': out[t,e.get(1,'').replace('%%U','').replace('%%u','').strip()]+=1
        else: out['other']+=1
    return out
if __name__=='__main__':
    ok=parts=0
    for f in sorted(os.listdir(sys.argv[1])):
        if not f.endswith(',020'): continue
        d=open(sys.argv[1]+'/'+f,'rb').read(); x=sys.argv[2]+'/'+f[:-4]+',dea'
        if d[:4]!=b'RCAD' or not os.path.exists(x): print(f,'-- no pair'); continue
        a,b=ours(d),theirs(x)
        if a==b: ok+=1
        elif a.pop('other',0) and not a-b: parts+=1      # dimensions and pointers come out as lines and text
        else: print(f,'only in drawing',list((a-b).items())[:4],'| only in DXF',list((b-a).items())[:4],sum((a-b).values()),sum((b-a).values()))
    print(ok,'agree,',parts,'agree but for dimensions, pointers and symbols, which the DXF writes as lines, text and blocks')
