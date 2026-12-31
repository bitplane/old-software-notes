D={}
def d(f): D[f.__name__.upper()]=f; return f
@d
def empty(s): pass
@d
def point(s): s.point(20,-30,10)
@d
def line(s): s.polyg([(-40,0),(50,0)])
@d
def pline(s): s.polyg([(-40,-20),(-10,30),(20,-10),(50,20)])
@d
def pclose(s): s.polyg([(-30,-20),(40,-20),(0,40),(-30,-20)])
@d
def rect(s): s.rect(-30,30,30,-30)
@d
def rectyz(s): s.rect(-30,30,30,-30,plane='yz')
@d
def rectxy(s): s.rect(-30,-20,40,20,plane='xy')
@d
def recty30(s): s.rect(-30,30,30,-30,third=30)
@d
def two(s): s.rect(-60,30,-20,-10); s.rect(20,40,60,0)
@d
def joint(s): s.rect(-60,30,-20,-10,joint=(20,40,60,0,0))
@d
def annul(s): s.rect(-30,30,30,-30,annul=True)
@d
def circle(s): s.ellip(0,0,40,40)
@d
def ellipse(s): s.ellip(0,0,60,20)
@d
def cylinder(s): s.ellip(0,-30,40,40,plane='xy',eleva=30) 
@d
def surf(s): s.polyg([(-40,-20),(-10,30),(20,-10),(50,20)],third=-20,eleva=20)
@d
def prism(s): s.polyg([(-20,-20),(40,-20),(-20,30),(-20,-20)],third=-10,eleva=30)
D['RECTD']=D.pop('RECTY30')
@d
def annul(s): s.rect(-60,30,-20,-10); s.rect(20,40,60,0,annul=True)
@d
def offgrid(s): s.polyg([(-43,-27),(-11,38),(29,-5),(57,23)],third=7)
def base(s): s.polyg([(10,10),(50,10),(10,40),(10,10)],third=10,eleva=30)
D['BASE']=base
def mk(n,f): D[n]=lambda s: (base(s), f(s))
for w in ('X','Y','Z','XY','XZ','YZ'): mk('FLIP'+w,lambda s,w=w: s.flip(w))
mk('TRX',lambda s: s.axis(3,'x',2)); mk('TRY',lambda s: s.axis(3,'y',-3)); mk('TRZ',lambda s: s.axis(3,'z',1))
mk('ROTX',lambda s: s.axis(4,'x',2)); mk('ROTY',lambda s: s.axis(4,'y',-6)); mk('ROTZ',lambda s: s.axis(4,'z',18))
@d
def ellxy(s): s.ellip(30,-30,20,10,plane='xy')
@d
def ellyz(s): s.ellip(20,10,30,15,plane='yz')
@d
def rev1(s): s.revol([(20,30),(40,-30)],4,90)
@d
def rev2(s): s.revol([(20,30),(40,-30)],4,180)
@d
def rev3(s): s.revol([(20,30),(40,-30)],8,90)
@d
def revz(s): s.revol([(20,30),(40,-30)],4,0)
@d
def cone(s): s.revol([(0,40),(30,-20)],8,360)
mk('ELASTX',lambda s: s.axis(5,'x',2)); mk('ELASTY',lambda s: s.axis(5,'y',-1)); mk('ELASTZ',lambda s: s.axis(5,'z',3))
def r30(s): s.rect(-30,30,30,-30)
D['COPY2']=lambda s: (r30(s), s.copy(2), s.snap('mid'))
D['OBJ2']=lambda s: (s.nuobj(2), s.ellip(0,0,20,20), s.snap('mid'))
D['TWOOBJ']=lambda s: (r30(s), s.nuobj(2), s.ellip(0,0,20,20), s.snap('mid'))
D['COPYFLIP']=lambda s: (base(s), s.copy(2), s.nuobj(2), s.flip('X'), s.snap('mid'))
@d
def obsh(s): base(s); s.obser(2,9)
@d
def obsv(s): base(s); s.obser(3,5)
@d
def obsn(s): base(s); s.obser(2,-18)
@d
def persp(s): base(s); s.obser(5)
@d
def paral(s): base(s); s.obser(5); s.obser(4)
@d
def zoom(s): base(s); s.zoom(2)
@d
def destr(s): base(s); s.destr(); s.rect(-30,30,30,-30)
D['REVZOPT']=lambda s: (D['REVZ'](s), s.optim())
D['ANNOPT']=lambda s: (D['ANNUL'](s), s.optim())
D['OBJ1OF2']=lambda s: (r30(s), s.nuobj(2), s.ellip(0,0,20,20), s.nuobj(1,2), s.snap('mid'))
D['COPYMOVE']=lambda s: (r30(s), s.copy(2), s.nuobj(2), s.flip('X'), s.axis(3,'x',4), s.snap('mid'))
D['SCENE1']=lambda s: (r30(s), s.scene(60,20))
D['SCENE2']=lambda s: (r30(s), s.scene(-50,-30))
def two_scene(s):
    r30(s); s.nuobj(2); s.ellip(0,0,30,30); s.scene(200,-100); s.nuobj(1,2); s.scene(-20,0)
D['SCENE3']=two_scene
D['SCEFFAC']=lambda s: (r30(s), s.scene(60,20), s.menu(7), s.menu(4,6), s.menu(4,8), s.box(8), s.text('o'), s.w(8), s.snap('scene'), s.menu(0), s.menu(0), s.menu(0))
mk('BIG',lambda s: s.axis(5,'x',30))
mk('TINY',lambda s: s.axis(5,'x',-40))
mk('FAR',lambda s: s.axis(3,'x',60))
mk('ZOOMBIG',lambda s: s.zoom(20))
D['MANY']=lambda s: s.revol([(10,70),(40,60),(50,40),(30,20),(20,0),(30,-20),(60,-50),(40,-70)],24,360)
D['NAME0']=r30
D['ORDER']=lambda s: (s.nuobj(2), s.ellip(0,0,20,20), s.nuobj(1,2), r30(s), s.snap('mid'))
D['OBJ5']=lambda s: (r30(s), s.nuobj(5), s.ellip(0,0,20,20), s.snap('mid'))
D['OBJEFF']=lambda s: (r30(s), s.nuobj(2), s.ellip(0,0,20,20), s.nuobj(1,2), s.objeffac(), s.menu(0), s.menu(0), s.menu(0), s.snap('mid'))
D['OBJFORTY']=lambda s: (r30(s), s.nuobj(40), s.ellip(0,0,20,20), s.snap('mid'))
