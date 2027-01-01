#!/usr/bin/env python3
"""check.py FOLDER - read every NAME.ocd in FOLDER with ocd.py and compare with the numbers that we typed or expect."""
import sys,os,struct
from struct import unpack_from as U
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); sys.dont_write_bytecode=True
import ocd
F=sys.argv[1]
def read(n):
    d=open(f'{F}/{n}.ocd','rb').read(); fs,fi,sp=U('<iii',d,8); ip,isz=U('<ii',d,24)
    S={}; b=fs
    while b:
        nx,=U('<i',d,b)
        for i in range(256):
            o,=U('<i',d,b+4+4*i)
            if o:
                _,num,otp,tp,fl,ext,sel,st=U('<hhhBBhBB',d,o); S[num]=dict(o=o,status=st,name=ocd.ps(d,o+52,31),kind=otp)
        b=nx
    O=[]; b=fi; blocks=0
    while b:
        nx,=U('<i',d,b); blocks+=1
        for i in range(256):
            x0,y0,x1,y1,o,ln,s=U('<iiiiiHh',d,b+4+24*i)
            if ln==0 and s==0 and o==0: continue
            if s==0: O.append(None); continue
            sy,ot,uc,ni,nt,an,rr=U('<hBBhhhh',d,o)
            P=[]; m=[]
            for k in range(ni):
                x,y=U('<ii',d,o+32+8*k); P.append(((x>>8)/100,(y>>8)/100)); m.append((x&255,y&255))
            t=d[o+32+8*ni:o+32+8*(ni+nt)].split(b'\0')[0].decode('cp1252') if nt else ''
            O.append(dict(sym=sy,kind=ot,ang=an/10,P=P,m=m,t=t))
        b=nx
    cols={}
    for i in range(U('<h',d,48)[0]):
        o=72+72*i; cols[U('<h',d,o)[0]]=(ocd.ps(d,o+8,31),tuple(b/2 for b in d[o+4:o+8]))
    return dict(d=d,S=S,O=O,blocks=blocks,cols=cols,info=d[ip:ip+isz].split(b'\0')[0].decode('cp1252'),sp=sp,ncol=len(cols))
def live(m): return [o for o in m['O'] if o]
def sq(x,y,a,b): return [(x,y),(a,y),(a,b),(x,b)]
L=[(-20,0),(20,0)]
def one(m,sym,P,ang=0,kind=None,text=None,dead=0):
    o=live(m); r=[]
    if len(o)!=1: return [f'{len(o)} objects, not 1']
    o=o[0]
    if o['sym']!=sym: r.append(f"symbol {o['sym']/10}")
    if P is not None and o['P'][:len(P)]!=P: r.append(f"points {o['P']}")
    if abs(o['ang']-ang)>0.15: r.append(f"angle {o['ang']}")
    if kind and o['kind']!=kind: r.append(f"kind {o['kind']}")
    if text is not None and o['t']!=text: r.append(f"text {o['t']!r}")
    if m['O'].count(None)!=dead: r.append(f"{m['O'].count(None)} deleted entries")
    return r
def want(c,w): return [] if c else [w]
def s(m,no): return m['S'][no]
def W(m,no,off,fmt='<h'): return U(fmt,m['d'],s(m,no)['o']+off)[0]
E={
 'empty':lambda m:want(not m['S'] and not m['O'] and m['ncol']==1,'not empty'),
 'base-line':lambda m:one(m,2010,L),
 'line-symbol':lambda m:one(m,2020,L),
 'line-moved':lambda m:one(m,2010,[(-20,10),(20,10)]),
 'line-deleted':lambda m:want(m['O']==[None],str(m['O'])),
 'line-optimized':lambda m:want(m['O']==[],str(m['O'])),
 'line-duplicated':lambda m:want([o['P'] for o in live(m)]==[L,[(-17.6,-2.4),(22.4,-2.4)]],str([o['P'] for o in live(m)])),
 'line-rotated':lambda m:one(m,2010,[(0,-20),(0,20)]),
 'line-cut':lambda m:want([o['P'] for o in live(m)]==[[(-20,0),(0,0)],[(0,0),(20,0)]],str([o['P'] for o in live(m)])),
 'two-lines':lambda m:want([o['P'] for o in live(m)]==[[(-20,0),(0,0)],[(0,0),(20,10)]],str([o['P'] for o in live(m)])),
 'lines-merged':lambda m:one(m,2010,[(-20,0),(0,0),(20,10)],dead=2),
 'bend':lambda m:one(m,2010,[(-20,-10),(0,10),(20,-10)])+want(live(m)[0]['m'][1][1]&1,'no corner mark'),
 'bend-normal':lambda m:one(m,2010,[(-20,-10),(0,10),(20,-10)])+want(not live(m)[0]['m'][1][1]&1,'corner mark still there'),
 'bend-point-removed':lambda m:one(m,2010,[(-20,-10),(20,-10)]),
 'polyline-closed':lambda m:one(m,2010,[(-20,-10),(20,-10),(20,10),(-20,10),(-20,-10)]),
 'rectangle':lambda m:one(m,2010,[(-20,-10),(20,-10),(20,10),(-20,10),(-20,-10)]),
 'fence':lambda m:one(m,2080,L),
 'fence-reversed':lambda m:one(m,2080,L[::-1]),
 'curve':lambda m:one(m,2010,[(-20,0),(-20,16),(19.99,16),(20,0)])+want(live(m)[0]['m'][1][0]&1 and live(m)[0]['m'][2][0]&2,'no curve marks'),
 'circle':lambda m:one(m,2010,[(-10,0)]),
 'ellipse':lambda m:one(m,2010,None),
 'point':lambda m:one(m,1010,[(0,0)],kind=1),
 'point-arrow':lambda m:one(m,1030,[(0,0)],kind=1),
 'point-arrow-90':lambda m:one(m,1030,[(0,0)],ang=90,kind=1),
 'area-square':lambda m:one(m,3020,sq(-10,-10,10,10),kind=3),
 'area-hatched':lambda m:one(m,3030,sq(-10,-10,10,10),kind=3),
 'area-hatch-turned':lambda m:one(m,3030,sq(-10,-10,10,10),ang=45,kind=3),
 'area-hole':lambda m:one(m,3020,sq(-10,-10,10,10)+sq(-4,-4,4,4),kind=3,dead=1)+want(live(m)[0]['m'][4][1]&2,'no hole mark'),
 'area-bordered':lambda m:want([(o['sym'],o['P']) for o in live(m)]==[(3020,sq(-10,-10,10,10)),(2050,sq(-10,-10,10,10))],str(live(m))),
 'rect-symbol':lambda m:one(m,5010,sq(-20,-10,20,10),kind=5),
 'rect-grid':lambda m:one(m,5020,sq(-20,-12,20,12),kind=5)+want(W(m,5020,354)==3 and W(m,5020,364)==2,'grid fields'),
 'rect-grid-off':lambda m:one(m,5020,sq(-20,-12,20,12),kind=5)+want(W(m,5020,354)==0,'grid flags'),
 'rect-grid-all-numbered':lambda m:one(m,5020,sq(-20,-12,20,12),kind=5)+want(W(m,5020,354)==3 and W(m,5020,364)==0,'grid fields'),
 'text':lambda m:one(m,4010,[(0,0)],kind=4,text='OCAD'),
 'text-accents':lambda m:one(m,4010,[(-20,0)],kind=4,text='äöü ß é è ñ ç ø µ ° € ½'),
 'text-long':lambda m:one(m,4010,[(-30,0)],kind=4,text='abcdefghij0123456789'*10,dead=1),
 'text-lines':lambda m:one(m,4010,[(0,0)],kind=4,text='one\r\ntwo\r\nthree'),
 'text-empty':lambda m:one(m,4010,[(0,0)],kind=4,text=''),
 'text-rotated':lambda m:one(m,4010,[(0,0)],ang=45,kind=4,text='OCAD'),
 'text-box':lambda m:one(m,4010,None,kind=5,text='OCAD'),
 'line-text':lambda m:one(m,4060,L,kind=2,text='OCAD line text'),
 'text-size':lambda m:one(m,4010,[(0,0)],text='OCAD')+want(W(m,4010,348+32+2)==240,'size'),
 'text-font':lambda m:one(m,4010,[(0,0)],text='OCAD')+want(ocd.ps(m['d'],s(m,4010)['o']+348,31)=='Times New Roman','font'),
 'text-centred':lambda m:one(m,4010,None,text='OCAD')+want(W(m,4010,348+44)==1,'align'),
 'sym-width':lambda m:one(m,2010,L)+want(W(m,2010,350)==100,'width'),
 'sym-colour':lambda m:one(m,2010,L)+want(W(m,2010,348)==3,'colour'),
 'sym-round-ends':lambda m:one(m,2010,L)+want(W(m,2010,352)==1,'ends'),
 'sym-renamed':lambda m:one(m,2010,L)+want(s(m,2010)['name']=='Renamed line','name'),
 'sym-renumbered':lambda m:one(m,2010,L)+want(9991 in m['S'] and 2010 not in m['S'],'symbol numbers'),
 'sym-dashed':lambda m:one(m,2010,L)+want((W(m,2010,358),W(m,2010,362))==(400,200),'dashes %d %d'%(W(m,2010,358),W(m,2010,362))),
 'sym-hidden':lambda m:one(m,2010,L)+want(s(m,2010)['status']==2,'status'),
 'sym-protected':lambda m:one(m,2010,L)+want(s(m,2010)['status']==1,'status'),
 'colour-cmyk':lambda m:one(m,2010,L)+want(m['cols'][0][1]==(0,0,0,50),str(m['cols'][0])),
 'colour-renamed':lambda m:one(m,2010,L)+want(m['cols'][0][0]=='Ink black',str(m['cols'][0])),
 'info-text':lambda m:one(m,2010,L)+want(m['info']=='First line of the information\r\nSecond line: Grße, 20 °C',repr(m['info'])),
 'offset-large':lambda m:one(m,2010,L)+want(U('<dd',m['d'],m['sp']+32)==(500000,6000000),'offset %s'%(U('<dd',m['d'],m['sp']+32),)),
 'many-300':lambda m:want(len(live(m))==300 and m['blocks']==2 and all(o['P']==[(round(-30+2.4*i,2),round(20-2.4*i,2))] for i,o in enumerate(live(m))),f"{len(live(m))} {m['blocks']}"),
 'tiny-line':lambda m:one(m,2010,[(0,0),(0.1,0)]),
 'far-line':lambda m:one(m,2010,[(-384,-256),(384,256)]),
}
bad=0
for n,f in E.items():
    try: r=f(read(n))
    except Exception as e: r=[repr(e)]
    if r: bad+=1; print(n,*r)
print(len(E)-bad,'of',len(E),'as typed')
