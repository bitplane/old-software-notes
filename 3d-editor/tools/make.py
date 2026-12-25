#!/usr/bin/env python3
"""make.py NAME... - draws the plain test scenes of 3D Editor, saves and exports each, and takes pictures (shots/NAME-VIEW.png)."""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from ed import *
Q=((-120,-40,30),(-90,85,30),(65,110,30),(140,-25,30))
def finish(n,views=('xy','persp'),exp=True,draws=()):
    tool('select'); click(500,310)
    save(n)
    if exp: export('qrt',n+'-qrt'); export('bau',n+'-bau')
    for v in views:
        view(v); shot(f'{n}-{v}','103,71,430,258')
        if v in draws: export('draw',f'{n}-{v}')
def sel(i):
    nosel(); 
    for _ in range(i+1): click(424,369)
def pt(x,y): go(f'm:{318+x/2:g},{199-y/2:g}','w:.4'); click(318+x/2,199-y/2)
def snapgrid(kind): go('w:.8'); click(445,372); go('w:1.2')          # the padlock in the extrude and sweep boxes: points lock to every 50 units
def extrude(pts,depth=100,angle=0,top=False,bottom=False,go_=True):
    nosel(); tool('extrude'); snapgrid(0); pt(*pts[0]); go('w:.8')       # the first click sometimes gets lost. A second one only picks the point
    for p in pts: pt(*p)
    if top: click(191,374)
    if bottom: click(191,398)
    click(375,376); go(f'u:{depth}'); click(375,399); go(f'u:{angle}')
    if go_: click(555,375); go('w:.8')
def sweep(pts,through=360,faces=10,shift=0,other=None,go_=True):
    nosel(); tool('sweep')
    if not other: click(489,396); go('w:.6'); click(489,396)      # twice: frees the fields that a two-sided sweep leaves grey
    snapgrid(0); pt(*pts[0]); go('w:.8')
    for p in pts: pt(*p)
    if other:
        click(489,396)
        for a,b in other: go('g:%g,%g,%g,%g'%(318+a[0]/2,199-a[1]/2,318+b[0]/2,199-b[1]/2))
        click(238,396); go(f'u:{faces}')
    else:
        click(238,371); go(f'u:{through}'); click(238,396); go(f'u:{faces}'); click(375,371); go(f'u:{shift}')
    if go_: shot('sweepbox'); click(555,371); go('w:1.2')
def matrix(w,h):
    nosel(); tool('matrix'); click(476,391); go(f'u:{w}'); click(476,432); go(f'u:{h}'); shot('matrixsize','20,40,680,460'); click(605,429); go('w:.6')
def lamp(pos,to,kind=0,rgb_=None,dist=None,radius=None,angle=None,box=None):
    nosel(); tool('light'); coords(290,370,*pos); coords(290,397,*to); click(403,367); go('w:.5')
    click((286,449,591)[kind],255)
    if rgb_: rgb(446,401,rgb_,RGBOK)
    if dist is not None: click(677,331); go(f'u:{dist}')
    if radius is not None: click(677,365); go(f'u:{radius}')
    if angle is not None: click(677,399); go(f'u:{angle}')
    if box:
        click(291,465)
        for v,(x,y) in zip(box,((405,498),(405,530),(405,562),(549,498),(549,530),(549,562))): click(x,y); go(f'u:{v}')
    shot('lampbox','250,170,520,440'); click(697,567)
RGBOK=469
def newobject(name): nosel(); tool('object'); click(238,372); go(f'u:{name}','k:Return','w:.5'); tool('select')
def pick(i): tool('object'); click(313,372); click(380,445+20*i)
def edit(i): nosel(); pick(i); click(388,394); tool('select')
def put(i,x,y,z): nosel(); pick(i); click(388,367); coords(248,398,x,y,z); tool('select')
S={}
def scene(f): S[f.__name__]=f; return f
@scene
def plane(): plane_(*Q); finish('plane',('xy','yz','xz','iso','persp'),draws=('xy','persp','iso'))
@scene
def planez(): plane_(*[(x,y,30 if i<2 else 230) for i,(x,y,z) in enumerate(Q)]); finish('planez',('xy','yz','xz','iso','persp'),draws=('persp','iso'))
@scene
def bent(): plane_(*Q[:3],(140,-25,130)); finish('bent')
@scene
def tri(): plane_(*Q[:3],Q[2]); finish('tri')
@scene
def painted(): plane_(*Q); paint(1); finish('painted')
@scene
def moved(): plane_(*Q); move(40,-25,60); finish('moved')
@scene
def turnx(): plane_(*Q); rotate(35,0,0); finish('turnx',('xy','yz','xz'))
@scene
def turny(): plane_(*Q); rotate(0,35,0); finish('turny',('xy','yz','xz'))
@scene
def turnz(): plane_(*Q); rotate(0,0,35); finish('turnz',('xy','yz','xz'))
@scene
def turnall(): plane_(*Q); rotate(25,40,65); scale(1.5,0.75,2); move(40,-25,60); finish('turnall',('xy','yz','xz','iso','persp'))
@scene
def applied():
    plane_(*Q); rotate(25,40,65); scale(1.5,0.75,2); move(40,-25,60); tool('select')
    go('n:250,150','w:.4','m:305,202','w:.4','c:350,202','w:.6'); finish('applied')
@scene
def mirrored():
    plane_(*Q); tool('select'); go('n:250,150','w:.4','m:305,202','w:.4','m:350,235','m:489,235','w:.5','m:540,236','c:560,236','w:.6'); finish('mirrored')

def allsel(): tool('select'); go('c:300,60','k:Control_L+a','w:.6')
def key(c): go('c:300,60',f'k:Control_L+{c}','w:.8')
@scene
def coloured():
    "one plane, and four new colours, each with one property set"
    colour(None,'Glazed',(60,61,62),mirror=(20,30,40)); shot('col1'); colour(None,'Polished',(50,51,52),spec=(71,72,73),coef=12.5)
    colour(None,'Tinted',(40,41,42),trans=(81,82,83),index=1.45); shot('col2'); colour(None,'Rounded',(33,34,35),smooth=True)
    plane_(*Q); paint(4); finish('coloured')
@scene
def erased():
    "a plane in Rust and one in Moss, then Rust deleted"
    plane_(*Q); paint(1); plane_((0,0,0),(0,60,0),(60,60,0),(60,0,0)); paint(2); sel(0); tool('colour'); shot('col3'); click(468,395); go('w:.3'); shot('col4','320,390,420,300'); click(490,445); go('w:.8'); shot('col5')
    finish('erased')
@scene
def grid(): matrix(3,2); finish('grid',('xy','xz','persp'))
@scene
def grids():
    "the same grid, one point pulled up"
    matrix(3,2); tool('matrix'); shot('matrixbox'); coords(267,371,0,100,0); finish('grids',('xy','xz','persp'))
P1=((-150,-50),(-100,100),(50,150),(150,0))
@scene
def extr(): extrude(P1,120); finish('extr',('xy','yz','xz','iso','persp'),draws=('iso',))
@scene
def extrlids(): extrude(P1,120,top=True,bottom=True); finish('extrlids',('xy','yz','xz','iso','persp'))
@scene
def extrang(): extrude(P1,120,angle=20); finish('extrang',('xy','yz','xz','iso','persp'))
P2=((-50,150),(-150,50),(-100,-100))
@scene
def sweepall(): sweep(P2,360,8); finish('sweepall',('xy','xz','iso'),draws=('iso',))
@scene
def sweeppart(): sweep(P2,90,4); finish('sweeppart',('xy','xz','iso'))
@scene
def sweepshift(): sweep(P2,360,8,shift=60); finish('sweepshift',('xy','xz','iso'))
@scene
def sweeptwo(): sweep(P2,faces=8,other=(((150,50),(100,50)),)); finish('sweeptwo',('xy','xz','iso'))
@scene
def lampparallel(): lamp((-150,120,-200),(20,30,40),0,(90,80,70),800,600); finish('lampparallel',('xy','xz','persp'))
@scene
def lamppoint(): lamp((-150,120,-200),(20,30,40),1,(90,80,70),800,600); finish('lamppoint',('xy','xz','persp'))
@scene
def lampspot(): lamp((-150,120,-200),(20,30,40),2,(90,80,70),800,600,angle=12.5); finish('lampspot',('xy','xz','persp'))
@scene
def lampdoors(): lamp((-150,120,-200),(20,30,40),2,(90,80,70),800,600,angle=12.5,box=(10,20,30,110,120,130)); finish('lampdoors',('xy','xz','persp'))

def flag(): newobject('Flag'); shot('objbox'); plane_(*Q); move(100,0,0)
V5=('xy','yz','xz','iso','persp')
@scene
def placed(): flag(); edit(0); put(1,0,0,0); finish('placed',V5,draws=('xy',))
@scene
def placedturn(): flag(); edit(0); put(1,0,0,0); rotate(0,0,90); finish('placedturn',V5,draws=('xy',))
@scene
def placedscale(): flag(); edit(0); put(1,0,0,0); scale(2,1,1); finish('placedscale',V5)
@scene
def placedpaint(): flag(); edit(0); put(1,0,0,0); paint(1); finish('placedpaint',('xy',))
@scene
def nested():
    "Flag in Arm, Arm in Root, turned at both steps, and Flag a second time straight in Root"
    flag(); newobject('Arm'); put(1,0,100,0); rotate(0,0,30); edit(0); put(2,50,0,-20); rotate(0,0,60); paint(1)
    put(1,-150,-100,30); paint(2); finish('nested',V5,draws=('iso',))
# meshes: two planes that share an edge
A=((-150,-50,0),(-150,50,0),(0,50,0),(0,-50,0)); B=((0,-50,0),(0,50,0),(120,80,100),(120,-80,100))
def pair(): plane_(*A); plane_(*B); allsel(); key('i')
@scene
def meshed(): pair(); finish('meshed',V5,draws=('xy','iso'))
def m_points(*i): pass
@scene
def split():
    "the same two, with point 2 on the shared edge split in two, and one half moved"
    pair(); tool('mesh'); click(419,370); click(419,370); shot('split1'); click(422,401); coords(265,382,20,70,0); shot('split2'); finish('split',('xy','iso'))
@scene
def third():
    "the same two, and a new plane made with the button of the mesh tool"
    pair(); tool('mesh'); click(345,401); shot('third1'); finish('third',('xy','iso'))
@scene
def togrid(): extrude(P1,120); key('n'); finish('togrid',('iso',))
@scene
def tomesh(): extrude(P1,120); key('n'); nosel(); sel(0); go('n:250,150','w:.4','m:305,202','w:.4','m:350,202','m:350,273','w:.2',f's:meshmenu,20,40,680,460','c:350,273','w:.8'); finish('tomesh',('iso',))
@scene
def twisted(): matrix(3,2); tool('twist'); shot('twistbox'); click(255,398); go('u:30'); click(413,376); finish('twisted',('xy','xz','iso'))
@scene
def tapered(): matrix(3,2); tool('taper'); coords(285,394,20,10); shot('taperbox'); click(411,372); go('w:.8'); finish('tapered',('xy','xz','iso'))
@scene
def viewed(): plane_(*Q); tool('viewer'); coords(265,392,20,30,-5000); finish('viewed',('persp',))
def ZOOM(): click(490,446); go('w:.3'); click(612,450); go('w:.6')
@scene
def zoomed(): plane_(*Q); view('xy'); tool('zoom'); click(256,368); shot('zoombox','20,40,680,560'); ZOOM(); finish('zoomed',('xy',))
if __name__=='__main__':
    import ed
    globals()['plane_']=ed.plane
    for n in sys.argv[1:]: base(); S[n]()
