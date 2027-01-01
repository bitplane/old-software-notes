#!/usr/bin/env python3
"""Compare the reader's output for new/testdata/fine with the numbers typed when the files were made.  check-fine.py FINEDIR"""
import sys,os,importlib.util,struct
here=os.path.dirname(os.path.abspath(__file__))
sp=importlib.util.spec_from_file_location('d',os.path.join(here,'dgsread.py')); R=importlib.util.module_from_spec(sp); sp.loader.exec_module(R)
F=sys.argv[1]; n_ok=0; bad=[]
def d(n): return open(f'{F}/{n}.dgs','rb').read()
def chk(n,what,got,want):
    global n_ok
    if got==want: n_ok+=1
    else: bad.append((n,what,got,want))
def corners(n): return sorted({(round(x,3),round(y,3)) for o,x,y in R.points(d(n))})
def box(x0,y0,x1,y1): return sorted({(x0,y0),(x1,y0),(x0,y1),(x1,y1)})
for n,w,h in [('51-rect-typed',20,10),('52-rect-frac',12.34,5.67),('53-rect-large',5000,3000),('54-rect-tiny',.05,.02),
 ('105-unit-inch-rect-10x5',25.4,12.7),('106-unit-mm-rect-100x50',10,5),('107-unit-cun-rect-10x5',33.333,16.667)]:
    chk(n,'corners',corners(n),box(10,10,round(10+w,3),round(10+h,3)))
chk('55-rect-negative','corners',corners('55-rect-negative'),box(-20,-10,10,10))
chk('56-line-angle30','ends',corners('56-line-angle30'),[(30,30),(38.66,25)])
chk('57-line-angle150','ends',corners('57-line-angle150'),[(21.34,25),(30,30)])
for n in ('58-polyline-open','61-curve-4pt'): chk(n,'points',corners(n),[(10,20),(20,10),(30,20),(40,10)])
chk('59-polyline-closed','corners',corners('59-polyline-closed'),box(10,10,30,30))
chk('62-arc-ccw','points',[(x,y) for o,x,y in R.points(d('62-arc-ccw'))],[(47.1,47.1),(50,40),(47.1,32.9)])
chk('63-arc-cw','points',[(x,y) for o,x,y in R.points(d('63-arc-cw'))],[(47.1,32.9),(50,40),(47.1,47.1)])
for n,t,h,a in [('66-text-h2','ABC abc 123',2,0),('67-text-h2-45deg','ABC abc 123',2,45),('68-text-h4','ABC abc 123',4,0),
 ('70-text-chinese','服装样板 前片 é ü',2,0),('72-text-two-lines','LINE ONE\r\nLINE TWO',2,0),('73-text-italic-underline','ABC abc 123',2,0)]:
    T=R.texts(d(n)); chk(n,'text',[(x['text'],x['height_cm'],x['angle']) for x in T],[(t,h,a)])
T=R.texts(d('71-text-long')); chk('71-text-long','length',[(len(x['text']),x['height_cm']) for x in T],[(395,1)])
x=R.texts(d('73-text-italic-underline'))[0]; chk('73-text-italic-underline','style',(x['italic'],x['underline']),(1,1))
chk('74-piece-info','piece',R.pieces(d('74-piece-info')),dict(count=1,name='FRONT',comment='TEST COMMENT',code='C-17'))
chk('75-style-info','style',set(R.style(d('75-style-info')).values())-{''},{'TOP-01','STYLE NOTE','ACME','ORDER 7'})
chk('88-piece-pasted','pieces',R.pieces(d('88-piece-pasted'))['count'],2)
for n,base,shown in [('93-sizes5-measures',2,True),('94-base-size-xs',0,True),('95-size-xs-hidden',2,False)]:
    s=R.sizes(d(n)); chk(n,'sizes',([a[0] for a in s[0]],s[1],s[0][0][2],s[2]),(['XS','S','M','L','XL'],base,shown,[('WAIST',[64,68,72,76,80])]))
def has(n,vals): chk(n,'u32 values %s'%(vals,),struct.pack('<%dI'%len(vals),*vals) in d(n),True)
has('79-drill-radius1',[0,1000]); has('80-drill-only-draw',[1,250]); has('81-drill-m43',[2,250]); has('78-drill',[0,250])
has('82-notch-deep1',[1000,700]); has('83-notch-type2',[1000,700])
for n,t,w in [('100-line-solid',0,1),('109-line-dashed',1,1),('101-line-dotted',2,1),('102-line-dashdot',3,1),('103-line-thick',0,2)]:
    D=d(n); i=D.find(bytes.fromhex('a55a58a8')); chk(n,'type,width',(D[i+80],D[i+84]),(t,w))
chk('104-line-green','colour',d('104-line-green')[0x73:0x76],b'\x00\xff\x00')
print(n_ok,'checks agree;',len(bad),'differ'); [print(*b) for b in bad]
