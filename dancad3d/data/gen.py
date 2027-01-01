#!/usr/bin/env python3
"""gen.py make|open NAME... - writes the macros that make the drawings (MAC\\Bk.MAC) or open them again (MAC\\Ok.MAC).
Run from the work folder; c/DC25 is the program's folder. Macros are DANCAD3D's own language."""
import sys,os
W=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); DC=W+'/c/DC25'
def n(v): return '%.12f'%v if 0<abs(v)<1e-4 else repr(v) if isinstance(v,float) else str(v)
def A(p,q,c=15,w=1,e=0,s=0): return 'APPEND %s  %s  %d %d %d %d'%(' '.join(map(n,p)),' '.join(map(n,q)),c,w,e,s)
NEW='BEGIN_NEW_ELEMENT'
def chain(*p,**k): return [A(p[i],p[i+1],**k) for i in range(len(p)-1)]
BASE=[NEW,A((-1,0,0),(1,0,0))]
def attr(**k): return [NEW,A((-1,0,0),(1,0,0),**k)]
ELL=[NEW]+chain((0,0,0),(1,0,0),(1,.25,0),(.25,.25,0),(.25,.75,0),(0,.75,0),(0,0,0))
def poly(t,d,r): return ['POLYGON %d %d %s 15 1 0 0'%(t,d,r)]
def text(s,pos=(-.75,0,0),turn=(0,0,0),size=(.25,.25),slant=0,mode='F P'):
    return ['LETTERING',s,'%s  %s  %s'%(' '.join(map(n,pos)),' '.join(map(n,turn)),' '.join(map(n,size))),'15 1 0 0    %s 0.25 0.5 1'%n(slant),mode+' DANCAD3D.FON']
ROUGH=[NEW]+chain((-1.5,.5,0),(-.5,-.5,0),(.5,.5,0),(1.5,-.25,0))
TWOL=[A((-1,-.5,0),(1,-.5,0)),A((-1,.5,0),(1,.5,0,))]
TWO=[NEW,TWOL[0],NEW,TWOL[1]]
GRID=[NEW]+[A((-1,y,0),(1,y,0)) for y in(-.8,-.4,0,.4,.8)]+[A((x,-1,0),(x,1,0)) for x in(-.8,-.4,0,.4,.8)]
OB='-25 -35 0'; FR='0 0 0'
# name: (long description, lines, element set name or None, view, preview scale, extra)
D={}
def d(name,lines,es=None,view=FR,scale=140): D[name]=(lines,es,view,scale)
d('lbase',BASE)
d('lcol12',attr(c=12))
d('lwid8',attr(w=8)); d('lw8tall',attr(w=8,e=1)); d('lw8wide',attr(w=8,e=2)); d('lw8rnd',attr(w=8,e=16))
d('ldot',attr(s=33)); d('ldash',attr(s=34)); d('ldashdt',attr(s=35)); d('ldash10',attr(s=82))
d('liney',[NEW,A((0,-1,0),(0,1,0))])
d('linez',[NEW,A((0,0,-1),(0,0,1))],view=OB)
d('point',[NEW,A((.5,-.25,.75),(.5,-.25,.75))])
d('neg',[NEW,A((-1.5,-.75,-.5),(-.25,-.125,-.0625))],view=OB)
d('frac',[NEW,A((0.123456789,-0.333333333,0.1),(1.41421356,0.666666667,-0.2))],view=OB)
d('large',[NEW,A((-123456,0,0),(654321,250000,-1000000))],scale=0.0003)
d('tiny',[NEW,A((0.000012,0,0),(0.000034,0.000005,-0.000007))],scale=5000000)
d('open3',[NEW]+chain((-1,.5,0),(0,-.5,0),(1,.5,0)))
d('closed3',[NEW]+chain((-1,.5,0),(0,-.5,0),(1,.5,0),(-1,.5,0)))
d('elem1',[NEW]+TWOL,es='ONE')
d('elem2',TWO,es='TWO')
d('joined',TWO+['JOIN_ELEMENTS 1 2'],es='JOINT')
d('centre',[NEW]+TWOL+['# 1 CENTER 0.5 0.25 -0.125'],es='CENT')
d('circ24',poly(24,24,1))
d('hexagon',poly(6,6,1))
d('arcq',poly(24,6,1))
d('arc0',poly(24,6,1)+['# 1 ROTATE ZERO 0 0 45'])
d('ellipse',poly(24,24,1)+['# 1 MAGNIFY ZERO 1.5 0.5 1'])
d('rough',ROUGH)
d('fit1',ROUGH+['# 1 CURVE_FIT 1 0.2'])
d('ell',ELL)
d('ellmove',ELL+['# 1 OFFSET ZERO 0.5 0.25 0.125'],view=OB)
d('ellrz90',ELL+['# 1 ROTATE ZERO 0 0 90'])
d('ellrx90',ELL+['# 1 ROTATE ZERO 90 0 0'],view=OB)
d('ellflip',ELL+['# 1 FLIP ZERO X'])
d('ellbig',ELL+['# 1 MAGNIFY ZERO 2 0.5 1'])
d('linedel',ELL+['DELETE_LINE 3'])
d('ellgone',ELL+[NEW,A((-1,-.5,0),(-.25,-.5,0),c=10),'# 1 ERASE_ELEMENT'],es='GONE')
d('twice',['LOAD 3DQ 3D\\ELL.3D','LOAD 3DQ 3D\\ELL.3D','# 2 OFFSET ZERO -1.25 0 0'],es='TWICE')
d('xformed',['LOAD 3DQ 3D\\ELL.3D','LOAD 3DQ 3D\\ELL.3D','# 2 MAGNIFY ZERO 1.5 0.75 1','# 2 FLIP ZERO X','# 2 ROTATE ZERO 0 0 30','# 2 OFFSET ZERO -0.5 0 0'],es='XFORM')
d('mm',['WORLD_SCALE 9.449']+[NEW,A((-25,0,0),(25,0,0))],scale=6)
d('txt',text('ABC'))
d('txtwide',text('ABC',size=(.5,.25)))
d('txtrz30',text('ABC',turn=(0,0,30)))
d('txtslnt',text('ABC',slant=.25))
d('txtcp',text('ABC',mode='C P'))
d('txtfm',text('ill WM',mode='F M'))
d('txtfp',text('ill WM'))
d('txtacc',text('A\u00c5 e\u00e9 n\u00f1 u\u00fc'))
d('txtlong',text('The quick brown fox jumps over the lazy dog, 0123456789, and back again.',pos=(-2,0,0),size=(.0625,.125)))
d('grid',GRID)
d('gridwin',GRID+['# 1 WINDOW_ELEMENT 240 -0.6 -0.6 -1 0.6 0.6 1'],es='GWIN')
# HOLE_ELEMENT is not a macro command (it ends the program): gridhol is made by keys, Draw, 2, H. The line here is for check.py
d('gridhol',GRID+['# 1 HOLE_ELEMENT 240 -0.6 -0.6 -1 0.6 0.6 1'],es='GHOL')
d('gridcut',GRID+['# 1 WINDOW_ELEMENT 240 -0.6 -0.6 -1 0.6 0.6 1','# 1 ERASE_ELEMENT'],es='GCUT')
d('l360',poly(360,360,1.5))
d('many',[x for i in range(30) for x in(NEW,A((i*0.125-1.875,-1,0),(i*0.125-1.875,1,0)))],es='MANY')
def save(name,es,plot):
    o=['# 0 SAVE 3D_QUICK 3D\\%s.3D'%name.upper(),'# 0 SAVE REAL_3D 3D\\%sR.3D'%name.upper(),'# 0 SAVE ASCII ASCII\\%s.ASC'%name.upper()]
    if es: o.append('SAVE ELEMENTS 3D\\%s.3DE'%es)
    o+=['# 0 SAVE 2D_REAL 0 0 0 1E18 240 1 0 0 2D\\%s.2D'%name.upper()]
    if plot: o+=['# 0 PLOTTER 0 0 0 1E18 240 1 0 0 DRIVERS\\X%s.PLT'%name.upper(),
        '# 0 PLOTTER 0 0 0 1E18 240 1 0 0 DRIVERS\\H%s.PLT'%name.upper()]
    return o
def drivers(name):
    for pre,src,old,ext in (('X','DXF.PLT',b'OUTPUT.DXF','DXF'),('H','HPGL.PLT',b'OUT.HPG','HPG')):
        b=open(f'{DC}/DRIVERS/{src}','rb').read(); assert old in b
        open(f'{DC}/DRIVERS/{pre}{name.upper()}.PLT','wb').write(b.replace(old,f'OUT\\{name.upper()}.{ext}'.encode()))
def put(m,lines):
    open(f'{DC}/MAC/{m}.MAC','wb').write(('\r\n'.join(lines+['TEXTMODE','ECHO DONE','WAIT'])+'\r\n').encode('cp437'))
def make(m,names):
    o=[]
    for k in names:
        lines,es,_,_=D[k]; drivers(k)
        plot=k not in('ldot','ldash','ldashdt','ldash10')
        o+=['INITIALIZE','WORLD_SCALE 240']+lines+save(k,es,plot)
    put(m,o+['# 0 SAVE ASCII ASCII\\DONE%s.ASC'%m])
def reopen(m,names):
    o=[]
    for k in names:
        lines,es,view,scale=D[k]
        if es: o+=['INITIALIZE','LOAD ELEMENTS 3D\\%s.3DE'%es,'# 0 SAVE ASCII RE\\%sE.ASC'%k.upper()]
        o+=['INITIALIZE','LOAD 3DQ 3D\\%s.3D'%k.upper(),'# 0 SAVE ASCII RE\\%s.ASC'%k.upper(),'GRAPH_MODE COLOR',
            '# 0 DISPLAY %s 1E18 %s 1 0 0'%(view,n(scale)),'LOCATE 1 1','ECHO %s'%k,'WAIT','TEXTMODE']
    put(m,o)
if __name__=='__main__':
    {'make':make,'open':reopen}[sys.argv[1]](sys.argv[2],sys.argv[3:])
