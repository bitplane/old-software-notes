#!/usr/bin/env python3
"""verify.py FINE_FOLDER - compares what readcad.py reads from testdata/fine with the numbers typed when the files were made."""
import sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from readcad import read
F=sys.argv[1]
line=(60,40,140,40); rc=(60,60,120,100); c=(40,40,80,80); P='path'
def p(box=line,**k): return (201,box,k)
def t(s,box=None,**k): return (199,box,dict(text=s,**k))
def g(box=None,**k): return (200,box,k)
E={
'BLINE':[p(pen=1,line='solid',fill='no fill',outline=True,black=True,arrow1=False,arrow2=False)],
'PEN2':[p(pen=2)],'PEN8':[p(pen=8)],'DOTS5':[p(pen=3)],'LSTYLE4':[p(line='dash-dot')],
'ARROW1':[p(arrow1=True,arrow2=False)],'ARROW2':[p(arrow1=False,arrow2=True)],'ARROWS':[p(arrow1=True,arrow2=True)],
'LCOLOR':[p(black=False)],
'BRECT':[p(rc,fill='white',outline=True)],'RRECT':[(-8,rc,{})],'ROT45':[p((54.6447,44.6447,125.355,115.355))],
'OVWHITE':[p((40,80,140,80)),p(rc,fill='white',outline=True,transparent=False)],
'OVNOFILL':[p((40,80,140,80)),p(rc,fill='no fill')],'OVTRANSP':[p((40,80,140,80)),p(rc,transparent=True)],
'OVNOLINE':[p((40,80,140,80)),p(rc,fill='white',outline=False)],
'CIRC':[(-5,c,dict(angles=(0,360)))],'ARC':[(-7,c,dict(angles=(30,120),rays=False))],
'ARCRAYS':[(-7,c,dict(angles=(30,120),rays=True))],'ARCX0':[(-7,c,dict(angles=(330,30)))],
'NGON3':[g(),p((50,42.6795,80,77.3205)),p((59,59,61,61),point=True)],
'NGON12':[g(),p((40.6815,40.6815,79.3185,79.3185)),p((59,59,61,61),point=True)],
'NEG':[p((-30,-20,60,40))],'BIG':[p((60,40,1000,700))],'FRAC':[p((60.125,40.875,140.625,41.375))],
'POLYCL':[p((37.5,37.5,112.5,97.5))],'MOVED':[p((97.5,75,157.5,115))],'RESIZED':[p((57.4286,58.2857,122.571,101.714))],
'CRESIZE':[(-5,(77.1429,77.1429,82.8571,82.8571),{})],'SCALED':[p((-42.8571,-8.78571,222.857,168.911))],
'DIVIDE':[p((60,80,140,80)),p((113.333,78.5,113.333,81.5)),p((86.6667,78.5,86.6667,81.5))],
'TANGENT':[(-5,(60,60,100,100),{}),(-5,(150,50,210,110),{})]+[p(None)]*6,
'DELETED':[p()],'UNGRP':[p(),p((60,60,140,60))],
'NEST':[g((60,40,140,120)),g((60,40,140,60)),p(),p((60,60,140,60)),(-5,(80,80,120,120),{})],
'TBASE':[t('ABC ',(60,54.75,72,60.75),size=10,bold=False,italic=False,draft=False,underline=False,outline=False)],
'TSIZE6':[t('ABC ',size=6)],'TSIZE8':[t('ABC ',size=8)],'TSIZE12':[t('ABC ',size=12)],
'TFETT':[t('ABC ',bold=True)],'TKURS':[t('ABC ',italic=True)],'TDRAFT':[t('ABC ',draft=True)],
'TOUT':[t('ABC ',outline=True)],'TUNDER':[t('ABC ',underline=True)],'TROT90':[(198,(69,63.75,75,75.75),dict(text='ABC '))],
'TLINES':[t('FIRST '),t('LINE '),t('second '),t('line '),t('3rd ')],
'TSYM':[t('0123456789 '),(202,None,{}),t('!"#$%&()*+,/'),t('./:;=?@ ')],
'TLONG':[(202,None,{}),t('ABCDEFGHIJKL'),t('MNOPQRSTUVWX'),t('YZ ')],
'FRONT':[p(rc,fill='black'),p((90,80,150,120),fill='pattern',pattern=35)],
'BACK':[p((90,80,150,120),fill='pattern',pattern=35),p(rc,fill='black')],
'SHA0':[p()],'SHA3':[p()],'SHA5':[p()],'UNITIN':[p((50.8,25.4,127,25.4))],'UNITM':[p()],
'SCALE5':[p()],'SCALE10':[p()],'SCALE25':[p()],
}
H={'SHA0':dict(din=0),'SHA3':dict(din=3),'SHA5':dict(din=5),'SCALE5':dict(scale=5),'SCALE10':dict(scale=10),'SCALE25':dict(scale=25)}
# PATTERNS: forty rectangles, five columns by eight rows, typed at (40+45c,20+22r)-(70+45c,35+22r)
E['PATTERNS']=[p((40+45*col,20+22*row,70+45*col,35+22*row),**({} if row<2 and col==0 else dict(fill='pattern',pattern=col*8+row))) for row in range(8) for col in range(5)]
def near(a,b): return all(abs(x-y)<0.001 for x,y in zip(a,b))
bad=0; n=0
for f in sorted(os.listdir(F)):
    if not f.endswith('.CAD'): continue
    name=f[:-4]; h,recs=read(os.path.join(F,f)); n+=1
    errs=[]
    if (h['checksum']-h['computed'])%(1<<30): errs.append('checksum')
    for k,v in dict(dict(din=4,portrait=False,scale=1),**H.get(name,{})).items():
        if h[k]!=v: errs.append(f'header {k} {h[k]}')
    got=[r for r in recs if r['type']!=-201]
    if name=='MANY':
        want=sorted((round((80+24*cx)*.375,3),round((40+22*ry)*.375,3)) for ry in range(15) for cx in range(20))
        have=sorted((round((r['box'][0]+r['box'][2])/2,3),round((r['box'][1]+r['box'][3])/2,3)) for r in got if r['point'])
        if have!=want: errs.append(f'points {len(have)} differ')
    elif name=='ALL': pass
    elif name not in E: errs.append('no expectation')
    else:
        if len(got)!=len(E[name]): errs.append(f'{len(got)} records, expected {len(E[name])}')
        for i,(r,(k,box,att)) in enumerate(zip(got,E[name])):
            if r['type']!=k: errs.append(f'record {i}: type {r["type"]} not {k}')
            if box and not near(r['box'],box): errs.append(f'record {i}: box {r["box"]}')
            for a,v in att.items():
                if r.get(a)!=v: errs.append(f'record {i}: {a} {r.get(a)!r} not {v!r}')
    if errs: bad+=1; print(name,'; '.join(errs[:5]))
print(f'{n} files, {bad} with differences')
