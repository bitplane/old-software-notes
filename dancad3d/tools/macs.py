#!/usr/bin/env python3
"""macs.py - writes the macros that draw and save the plain test drawings, into macs/"""
import os
L='APPEND %s 1 1 0 0'
def app(pts,at='1 1 0 0'):
    f=lambda p:' '.join('%g'%c for c in p)
    return [f'APPEND {f(a)}  {f(b)}  {at}' for a,b in zip(pts,pts[1:])]
new=['BEGIN_NEW_ELEMENT']
A={}
A['EMPTY']=[]
A['LINES']=new+app([(0,0,0),(2,0,0)])+app([(0,0,0),(0,1,0)])+app([(0,0,0),(0,0,.5)])+app([(-2.5,-1.25,.25),(-1.5,-.5,1),(-1.25,.75,-.375)])+app([(1,.5,0),(1,.5,0)])
A['CURVES']=['POLYGON 24 24 0.75 4 1 0 0','# 1 OFFSET ZERO -1.5 -0.5 0','POLYGON 24 5 1 4 1 0 0','# 2 OFFSET ZERO 0.5 -0.25 0.5','POLYGON 5 5 0.5 2 1 0 0','# 3 OFFSET ZERO 1.75 0.75 0']+new+app([(-2,1,0),(-1.5,.7,0),(-1,1.2,0),(-.25,.8,.4)])+['# 4 CURVE_FIT 2 0.2']
S=[(1,1,0,0),(2,1,0,0),(3,4,16,25),(4,5,1,58),(5,2,18,251),(-6,9,3,9),(0,1,20,18),(127,2,0,11),(-127,0,16,129),(4,20,16,0),(4,20,0,0)]
A['STYLES']=new+sum([app([(-2,-1.25+i*.25,0),(1+i*.1,-1.25+i*.25,i*.1)],'%d %d %d %d'%(c,w,a,b)) for i,(c,w,a,b) in enumerate(S)],[])
A['PENS']=new+sum([app([(-2,-1.25+i*.5,0),(1+i*.25,-1+i*.5,.25)],'%d %d %d %d'%q) for i,q in enumerate([(1,1,0,0),(2,2,0,0),(3,1,0,58),(4,3,0,59),(5,1,0,57)])],[])
A['ELEMS']=new+app([(-2,-1,0),(-1,-1,0),(-1.5,-.25,0),(-2,-1,0)],'4 1 0 0')+new+app([(0,-1,0),(1,-1,0),(1,-.5,.25)],'2 1 0 0')+new+app([(0,.5,0),(.25,1.25,.75)],'1 1 0 0')+['# 1 CENTER -2 -1 0','# 2 CENTER 0.125 -0.5 0.25']
T=lambda t,x,y,z,r,h,l,it,sp,ws,j,al='F P':['LETTERING',t,f'{x} {y} {z}   {r}    {h} {l}',f'1 1 0 0    {it} {sp} {ws} {j}',al+' DANCAD3D.FON']
A['TEXT']=T('Gate 7',-2,-1,0,'0 0 0',.25,.25,0,.25,.5,1)+T('Post B',-2,0,0,'0 0 30',.25,.5,0,.25,.5,1)+T('Rail',0.5,-1,0,'0 60 0',.5,.25,.25,.25,.5,1)+T('Slot 4',0.5,1,.5,'0 0 0',.125,.125,0,.5,.5,1,'C M')
A['SOLIDS']=new+app([(-2,-1,0),(-1.25,-1,0),(-1.25,-.5,0),(-1.625,-.25,0),(-2,-.5,0),(-2,-1,0)])+['# 1 THICKEN Z 0.4']+new+app([(.2,-.5,0),(.5,-.5,0),(.3,0,0),(.6,.4,0),(.2,.4,0)])+['# 2 LATHE 12 12','# 2 OFFSET ZERO 0 -0.5 0']+new+app([(.2,-.5,0),(.5,-.5,0),(.3,0,0)])+['# 3 LATHE 12 4','# 3 OFFSET ZERO 1.5 0 0']+new+app([(-2,.5,0),(-1,.5,0),(-1,1,0)])+['# 4 SLOPE X Y 0.5']
F=[(0,0,0),(1,0,0),(1,.25,0),(.25,.25,0),(.25,.75,0),(0,.75,0),(0,0,0)]
A['COPIES']=new+app(F)+['# 1 COPY','# 2 OFFSET ZERO 1.25 0 0','# 1 COPY','# 3 CENTER 0 0 0','# 3 ROTATE C 0 0 30','# 3 OFFSET ZERO -2 0 0','# 1 COPY','# 4 ROTATE ZERO 0 40 0','# 4 OFFSET ZERO 0 -1.25 0','# 1 COPY','# 5 ROTATE ZERO 25 0 0','# 5 OFFSET ZERO -2 -1.25 0','# 1 COPY','# 6 MAGNIFY ZERO 1.5 0.5 1','# 6 OFFSET ZERO 1 -1.25 0','# 1 COPY','# 7 FLIP ZERO X','# 7 OFFSET ZERO 1.25 1.25 0.5']
box=lambda x,y,z,w,h,d:app([(x,y,z),(x+w,y,z),(x+w,y+h,z),(x,y+h,z),(x,y,z)])+app([(x,y,z+d),(x+w,y,z+d),(x+w,y+h,z+d),(x,y+h,z+d),(x,y,z+d)])+sum([app([(a,b,z),(a,b,z+d)]) for a,b in((x,y),(x+w,y),(x+w,y+h),(x,y+h))],[])
A['VIEWS']=new+box(-1.5,-.5,0,2,1,.75)+new+app([(-1.5,-.5,.75),(-1.5,-1.25,.375),(-1.5,-.5,0)],'4 1 0 0')+new+app([(.5,.5,.75),(1,.5,.75)],'2 1 0 0')
def saves(n):
    n5=n[:5]
    o=[f'# 0 SAVE 3D_QUICK 3D\\{n}.3D',f'# 0 SAVE REAL_3D 3D\\{n5}R.3D',f'# 0 SAVE ASCII ASCII\\{n}.ASC',f'SAVE ELEMENTS 3D\\{n5}.3DE',
       f'# 0 SAVE 2D_REAL 0 0 0 1E18 240 1 0 0 2D\\{n}.2D',f'# 0 SAVE 2D_REAL 0 0 0 1E18 1 1 0 0 2D\\{n5}1.2D']
    if n=='VIEWS': o+=['# 0 SAVE 2D_REAL 30 0 0 1E18 240 1 0 0 2D\\VX30.2D','# 0 SAVE 2D_REAL 0 30 0 1E18 240 1 0 0 2D\\VY30.2D','# 0 SAVE 2D_REAL 0 0 30 1E18 240 1 0 0 2D\\VZ30.2D',
       '# 0 SAVE 2D_REAL 20 -35 10 1E18 240 1 0 0 2D\\VALL.2D','# 0 SAVE 2D_REAL 0 0 0 -4 240 1 0 0 2D\\VPERN4.2D','# 0 SAVE 2D_REAL 0 0 0 4 240 1 0 0 2D\\VPERP4.2D','# 0 SAVE 2D_REAL 20 -35 10 -4 240 1 0.5 0.25 2D\\VPERS.2D']
    return o
for n,b in A.items():
    open(f'macs/{n}.MAC','w',newline='').write('\r\n'.join(['INITIALIZE']+b+(saves(n) if n!='EMPTY' else saves(n)[:3])+[''])) 
P={'DXF':'DXF.PLT','HPG':'HPGL.PLT','PS':'ADOBE_PS.LZR','BAS':'BASIC.PLT','PAS':'PASCAL.PLT','DNP':'DANPLOT.PLT'}
for n in list(A)[1:]+['VTURN']:
    if n=='STYLES': continue
    m='VIEWS' if n=='VTURN' else n; v='20 -35 10 -4 240 1 0 0' if n=='VTURN' else '0 0 0 1E18 240 1 0 0'
    o=['INITIALIZE',f'LOAD ELEMENTS 3D\\{m[:5]}.3DE']+[f'# 0 PLOTTER {v} DRIVERS\\{d}' for d in P.values()]
    if n in('PENS','VTURN','TEXT'): o+=[f'# 0 DOT WORKSPACE {v} 10 1 DRIVERS\\FX286E8.PRN',f'# 0 JET WORKSPACE {v} 1 DRIVERS\\HPLJPLUS.JET']
    open(f'macs/P{n}.MAC','w',newline='').write('\r\n'.join(o+['']))
