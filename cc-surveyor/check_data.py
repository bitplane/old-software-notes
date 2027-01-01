#!/usr/bin/env python3
"""check_data.py FOLDER - reads the drawings in FOLDER with read_cc.py and compares them with the numbers that were typed (not with the files)."""
import sys,os,math
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import read_cc as r
def cut(t): return float(t if len(t)<=12 else t[:11]+t[-1])   # the input field holds 12 characters; more overwrite the last
def f(*t): return tuple(cut(x) for x in t)
F=sys.argv[1]; A=(1000,2000); B=(1000,2100); C=(1100,2100); O=(1000,2000); R=35.35533906; N=f('1035.35533906')[0]; S_=f('964.64466094')[0]; W_=f('1964.64466094')[0]; E_E=f('2035.35533906')[0]; S1=f('975','2043.30127019'); S2=f('975','1956.69872981')
one=lambda p=A,h=None,d=None,n=1: dict(points={n:p},attrs={} if h is None and d is None else {n:(h or 0,d if d is not None else '0')})
line=lambda **k: dict({'points':{1:A,2:B},'lines':[(1,2)]},**k)
cur=lambda p1,p2,c=(1,3,2): dict(points={1:p1,2:p2,3:O},curves=[c])
names=['CONTROL','TOPO','BOUNDARY','EASEMENT','STREET','BUILDING','UTILITY']
def lays(**ch): return [(ch.get('n%d'%i,n),ch.get('t%d'%i,1)) for i,n in enumerate(names,1)]
E={
 'point':one(),'pthgt':one(h=12.5),'ptdesc':one(d='POST'),'ptbase':one(h=12.5,d='POST'),
 'ptdesc12':one(d='ABCDEFGHIJKN'),'ptpunct':one(d='ab;"c"d'),'ptlower':one(d='post'),'ptaccent':one(d='caf\u00e9'),
 'ptnum99':one(n=99),'ptneg':one((-1000.5,-2000.25),-3.25,'NEG'),'ptlarge':one((9999999.1238,8888888.5),9999.999,'LARGE'),
 'ptsmall':one((1e-8,0.5),0.001,'SMALL'),'pthzero':one(h=0,d='ZERO'),
 'ptorder':dict(points={1:A,2:B,3:C}),'ptagain':one((1050,2050),6,'NEW'),'ptdel':dict(points={1:A,3:C}),
 'twopts':dict(points={1:A,2:B}),'line':line(),'linerev':line(lines=[(2,1)]),'linetwic':line(),'linetwir':line(),
 'lineeras':line(lines=[]),'linepdel':dict(points={1:A},lines=[]),
 'polyopen':dict(points={1:A,2:B,3:C},lines=[(1,2),(2,3)]),'triangle':dict(points={1:A,2:B,3:C},lines=[(1,2),(2,3),(3,1)]),
 'rectangl':dict(points={1:A,2:B,3:(1060,2100),4:(1060,2000)},lines=[(1,2),(2,3),(3,4),(4,1)]),
 'twolines':dict(points={1:A,2:B,3:(1060,2000),4:(1060,2100)},lines=[(1,2),(3,4)]),
 'curvecw':cur((1050,2000),(1000,2050)),'curveccw':cur((1050,2000),(1000,2050),(2,3,1)),
 'curvenor':cur((N,W_),(N,E_E)),'curveeas':cur((N,E_E),(S_,E_E)),
 'curve170':cur((1050,2000),(950.75961235,2008.68240888)),'curveune':dict(points={1:(1050,2000),2:(1000,2080),3:O},curves=[]),
 'circle3':dict(points={1:(1050,2000),2:S1,3:O,4:S2},curves=[(1,3,2),(2,3,4),(4,3,1)]),
 'dshape':dict(points={1:(1050,2000),2:(950,2000),3:O},lines=[(1,2)],curves=[(2,3,1)]),
 'hole':dict(points={1:(1050,2000),2:S1,3:O,4:S2,11:(900,1900),12:(900,2100),13:(1100,2100),14:(1100,1900)},
   lines=[(11,12),(12,13),(13,14),(14,11)],curves=[(1,3,2),(2,3,4),(4,3,1)]),
 'moved':line(points={1:(1050,2050),2:(1050,2150)}),'turned':line(points={1:A,2:(1050,2000+50*math.sqrt(3))}),
 'scaled':line(points={1:A,2:(1000,2200)}),
 'layer3':line(ranges=[(1,2,3)]),'lay2nd':line(ranges=[(1,1,1),(2,2,3)]),'lay1st':line(ranges=[(1,1,3),(2,2,1)]),
 'layer7':line(ranges=[(1,2,7)]),'curlay4':line(ranges=[(1,2,4)]),'laydash':line(layers=lays(t1=2)),
 'layname':line(layers=lays(n1='FENCE')),'laylong':line(layers=lays(n1='Abcd-1236')),
 'altlayer':dict(points={i:(1000,2000+20*i) for i in range(1,8)},lines=[(i,i+1) for i in range(1,7)],ranges=[(i,i,2 if i%2==0 else 1) for i in range(1,8)]),
 'many99':dict(points={i*11+j+1:(1000+20*i,2000+20*j) for i in range(9) for j in range(11)},
   attrs={i*11+j+1:((i*11+j+1)/10,'R%dC%d'%(i+1,j+1)) for i in range(9) for j in range(11)},lines=[(i*11+j+1,i*11+j+2) for i in range(9) for j in range(10)]),
 'every':dict(points={1:A,2:(1000,2200),3:(1120,2200),4:(1120,2000),5:(1060,2100),6:(1060,2140),7:(1100,2100),8:(1030,2040),9:(1090,2060)},
   attrs={1:(10,'IP1'),2:(11.5,'IP2'),3:(12.25,'0'),4:(0,'PEG'),5:(-2,'CENTRE'),8:(13,'TREE'),9:(0,'MH')},
   lines=[(1,2),(2,3),(3,4),(4,1)],curves=[(6,5,7)],ranges=[(1,4,3),(5,7,1),(8,8,2),(9,9,7)],layers=lays(t1=3,t3=5)),
}
def close(a,b):
    if isinstance(a,(list,tuple)): return len(a)==len(b) and all(map(close,a,b))
    if isinstance(a,(int,float)): return abs(a-b)<2e-7
    return a==b
bad=n=0
for name,want in sorted(E.items()):
    try: got=r.ccc(os.path.join(F,name+'.ccc')); lay=r.lay(os.path.join(F,name+'.lay'))
    except Exception as e: print(name,'cannot read',repr(e)); bad+=1; continue
    got.update(layers=lay['layers'],ranges=lay['ranges']); want=dict({'attrs':{},'lines':[],'curves':[]},**want)
    for k,v in want.items():
        g=got[k]
        ok=(set(g)==set(v) and all(close(v[i],g[i]) for i in v)) if isinstance(v,dict) else close(v,g)
        if not ok: print(name,k,'typed',str(v)[:150],'read',str(g)[:150]); bad+=1
    n+=1
    # the DXF that CC-PLOT wrote is a second opinion: x is east, y is north
    d=os.path.join(F,name+'.dxf')
    if os.path.exists(d):
        E_=r.dxf(d); P=[(float(e[20]),float(e[10])) for e in E_ if e['type']=='POINT']
        miss=[p for p in got['points'].values() if not any(abs(p[0]-q[0])<1e-3 and abs(p[1]-q[1])<1e-3 for q in P)]
        nl=sum(e['type']=='LINE' for e in E_); na=sum(e['type']=='ARC' for e in E_)
        if miss or nl!=len(got['lines']) or na!=len(got['curves']): print(name,'DXF differs: points missing',miss[:3],'lines',nl,len(got['lines']),'arcs',na,len(got['curves']))
    else: print(name,'no DXF')
print(n,'drawings compared,',bad,'differences')
