# Fine test set (testdata/fine): gen.py makes the drawings by name, lib.py drives the program through W/x (a wrapper
# for x.sh in the box), check.py DRAWINGS TOOLSDIR compares the files with the typed numbers and the exports.
import sys, os, shutil, traceback
from lib import *

import lib
D_=lib.D
def tool(x,y): return ['c %d %d'%(x,y),'w 0.3']
CREATE=(76,232); SELECT=(76,129); MOVE=(76,161); SCALE=(55,177); ROT=(98,177); PRIM=(76,216); BLOB=(76,358)
LINE=(698,107); TRI=(726,107); FACE=(755,107); FRONT=(698,82); BACK=(727,82); BOTH=(754,82)
CANCEL=['r 400 600','w 0.4']
def create(mode, *pts, side=FRONT):
    act(*tool(*CREATE), *tool(*side), *tool(*mode), *add(*pts))
def quad(pts=((0,0,0),(100,0,0),(100,100,0),(0,100,0)), side=FRONT): create(FACE,*pts,side=side)
def line(*pts): create(LINE,*pts); act(*CANCEL)
def sel(): act(*tool(*SELECT),'k ctrl+a','w 0.3')
def menu(mx,y,*more): act('c %d 36'%mx,'w 0.4','c %d %d'%({147:160,201:220}[mx],y),'w 0.8',*more)
OP=['c 400 53','k ctrl+q','w 0.2','k ctrl+q','w 0.4']; MP=['c 400 53','k ctrl+m','w 0.2','k ctrl+m','w 0.4']
def prop(*a): act(*OP,'c 420 594','w 0.8',*a,'c 524 611','w 0.6')
def mprop(*a): act(*MP,'c 270 546','w 1',*a,'c 590 635','w 0.6')
def newmat(): act(*MP,'c 270 530','w 0.6')
def attach(): menu(201,211)
def move(x,y,z): sel(); act(*tool(*MOVE),*fld(727,108,x),*fld(727,135,y),*fld(727,163,z),'c 727 193','w 0.6')
def scale(x,y,z,uncheck=False):
    sel(); a=[*tool(*SCALE),'c 717 175','w 1']
    if uncheck: a+=['c 436 428','w 0.3']
    a+=[*fld(550,345,0),*fld(550,373,0),*fld(550,401,0),*fld(455,345,x)]
    if y is not None: a+=[*fld(455,373,y),*fld(455,401,z)]
    act(*a,'c 463 484','w 0.6')
def rot(axis,ang):
    sel(); act(*tool(*ROT),'c 717 175','w 1','c %d 340'%{'x':403,'y':505,'z':608}[axis],*fld(437,410,ang),*fld(440,456,0),*fld(523,456,0),*fld(606,456,0),'c 460 505','w 0.6')
def flat():
    act(*tool(*PRIM),'c 698 88',*fld(727,197,0),*fld(727,225,0),*fld(727,253,0),'c 726 283','w 0.8')
def prim(icon,pos=(0,0,0)):
    act(*tool(*PRIM),'c %d %d'%icon,*fld(727,197,pos[0]),*fld(727,225,pos[1]),*fld(727,253,pos[2]),'c 726 283','w 0.8')

def from_(base): op(r'C:\d\%s.mqo'%base)

L=[]
def d(name,desc,pair=None,base=None):
    def reg(f):
        L.append((name,desc,pair,base,f)); return f
    return reg
def D(name,desc,f,pair=None,base=None): L.append((name,desc,pair,base,f))

D('empty','nothing: File > New, saved',lambda:None)
D('line','one line (0,0,0)-(100,0,0)',lambda:line((0,0,0),(100,0,0)),'empty')
D('line-xyz','one line (10,20,30)-(40,50,60)',lambda:line((10,20,30),(40,50,60)),'line')
D('line-reversed','one line typed (100,0,0)-(0,0,0)',lambda:line((100,0,0),(0,0,0)),'line')
D('polyline-open','polyline (0,0,0) (100,0,0) (100,100,0)',lambda:line((0,0,0),(100,0,0),(100,100,0)),'line')
D('polyline-closed','polyline (0,0,0) (100,0,0) (100,100,0) (0,0,0), last point typed again',lambda:line((0,0,0),(100,0,0),(100,100,0),(0,0,0)),'polyline-open')
D('lines-two','two separate lines (0,0,0)-(100,0,0) and (0,50,0)-(100,50,0)',lambda:(line((0,0,0),(100,0,0)),line((0,50,0),(100,50,0))),'line')
D('triangle','triangle (0,0,0) (100,0,0) (0,100,0), typed in that order',lambda:create(TRI,(0,0,0),(100,0,0),(0,100,0)),'empty')
D('quad','square (0,0,0) (100,0,0) (100,100,0) (0,100,0), typed in that order; base of most pairs',quad,'empty')
D('quad-clockwise','the same corners typed the other way round',lambda:quad(((0,0,0),(0,100,0),(100,100,0),(100,0,0))),'quad')
D('quad-back','quad with the Create panel set to Back',lambda:quad(side=BACK),'quad')
D('quad-both','quad with the Create panel set to Both',lambda:quad(side=BOTH),'quad')
D('quad-negative','square with corners (0,0,0) (-100,0,0) (-100,-100,0) (0,-100,0)',lambda:quad(((0,0,0),(-100,0,0),(-100,-100,0),(0,-100,0))),'quad')
D('quad-fraction','corners (0.12,0.34,0.56) (100.78,0,0) (100.5,99.25,0) (-0.01,100.99,0)',lambda:quad(((0.12,0.34,0.56),(100.78,0,0),(100.5,99.25,0),(-0.01,100.99,0))),'quad')
D('quad-large','square typed with side 100000; the fields stop at 10000',lambda:quad(((0,0,0),(100000,0,0),(100000,100000,0),(0,100000,0))),'quad')
D('quad-small','square of side 0.05',lambda:quad(((0,0,0),(0.05,0,0),(0.05,0.05,0),(0,0.05,0))),'quad')
D('quad-warped','quad with the third corner at z=50',lambda:quad(((0,0,0),(100,0,0),(100,100,50),(0,100,0))),'quad')
D('quad-two','two quads typed separately, sharing the edge x=100',lambda:(quad(),quad(((100,0,0),(200,0,0),(200,100,0),(100,100,0)))),'quad')
D('quad-moved','quad moved by (10,20,30) with the Move panel',lambda:move(10,20,30),'quad','quad')
D('quad-scaled','quad scaled 2 x proportionally about 0,0,0',lambda:scale(2,None,None),'quad','quad')
D('quad-scaled-uneven','quad scaled X 2, Y 0.5, Z 1 about 0,0,0',lambda:scale(2,0.5,1,True),'quad','quad')
D('quad-rot-x90','quad turned 90 degrees about the X axis, centre 0',lambda:rot('x',90),'quad','quad')
D('quad-rot-y45','quad turned 45 degrees about the Y axis, centre 0',lambda:rot('y',45),'quad','quad')
D('quad-rot-z30','quad turned 30 degrees about the Z axis, centre 0',lambda:rot('z',30),'quad','quad')
D('quad-deleted','quad, all selected, then Selected > Delete',lambda:(sel(),act('k Delete','w 0.8')),'quad','quad')
D('quad-inverted','quad after Selected > Invert',lambda:(sel(),menu(147,134)),'quad','quad')
D('quad-doubleside','quad after Selected > double side face',lambda:(sel(),menu(147,151)),'quad','quad')
D('quad-mirrored-yz','quad after Selected > Mirror, YZ',lambda:(sel(),menu(147,202,'c 407 375','c 463 483','w 0.6')),'quad','quad')
D('quad-triangulated','quad after Selected > Triangulate selected faces',lambda:(sel(),menu(147,262)),'quad','quad')
D('quad-extruded','quad extruded by 25 (Selected > Extrude faces, sides on)',lambda:(sel(),act('k ctrl+e','w 0.8',*fld(530,402,25),'c 460 480','w 0.8')),'quad','quad')
D('name','quad with the object renamed part_a',lambda:prop(*fld(470,199,'part_a')),'quad','quad')
D('name-accent','object renamed Étude',lambda:prop(*fld(470,199,'Étude')),'name','quad')
D('name-japanese','object renamed 部品テスト',lambda:prop(*fld(470,199,'部品テスト')),'name','quad')
D('name-long','object renamed with 80 letters a',lambda:prop(*fld(470,199,'a'*80)),'name','quad')
D('name-spaces','object renamed "two words (1) {x}"',lambda:prop(*fld(470,199,'two words (1) {x}')),'name','quad')
D('hidden','quad, Visible unticked',lambda:prop('c 406 230'),'quad','quad')
D('locked','quad, Lock ticked',lambda:prop('c 491 230'),'quad','quad')
D('object-color','object line colour set to H 120, S 100, V 100 (green)',lambda:prop('c 572 202','w 0.8',*fld(587,400,120),*fld(587,428,100),*fld(587,456,100),'c 460 502','w 0.6'),'quad','quad')
D('smooth-off','quad, Smoothing unticked',lambda:prop('c 634 495'),'quad','quad')
D('smooth-angle','quad, smoothing angle 90',lambda:prop(*fld(725,495,90),'k Tab'),'quad','quad')
D('spline1','quad, Patch Spline Type1',lambda:prop('c 408 312'),'quad','quad')
D('spline2','quad, Patch Spline Type2',lambda:prop('c 408 336'),'quad','quad')
D('spline2-seg8','quad, Spline Type2, segment 8',lambda:prop('c 408 336',*fld(500,362,8),'k Tab'),'spline2','quad')
D('mirror-sep-x','quad, Mirroring Separated (axis X)',lambda:prop('c 408 447'),'quad','quad')
D('mirror-join-x','quad, Mirroring Joined (axis X)',lambda:prop('c 408 471'),'mirror-sep-x','quad')
D('mirror-y','quad, Mirroring Separated, axis Y only',lambda:prop('c 408 447','c 514 557','c 472 557'),'mirror-sep-x','quad')
D('mirror-z','quad, Mirroring Separated, axis Z only',lambda:prop('c 408 447','c 556 557','c 472 557'),'mirror-sep-x','quad')
D('mirror-xyz','quad, Mirroring Separated, axes X, Y and Z',lambda:prop('c 408 447','c 514 557','c 556 557'),'mirror-sep-x','quad')
D('mirror-distance','quad, Mirroring Joined, Restrict distance 25',lambda:prop('c 408 471','c 425 492',*fld(530,515,25),'k Tab'),'mirror-join-x','quad')
D('profile','one line (50,0,0)-(100,100,0), base of the lathes',lambda:line((50,0,0),(100,100,0)),'line')
D('lathe-y','profile with Lathe ticked (Y, 12)',lambda:prop('c 634 406'),'profile','profile')
D('lathe-x','profile, Lathe about X',lambda:prop('c 634 406','c 653 433'),'lathe-y','profile')
D('lathe-z','profile, Lathe about Z',lambda:prop('c 634 406','c 729 433'),'lathe-y','profile')
D('lathe-seg24','profile, Lathe Y, 24 segments',lambda:prop('c 634 406',*fld(727,406,24),'k Tab'),'lathe-y','profile')
def clone(n,x,y,z): act(*OP,'c 464 578','w 1',*fld(518,280,n),*fld(518,370,x),*fld(518,398,y),*fld(518,426,z),'c 468 526','w 1')
def second():
    act(*OP,'c 424 578','w 0.6'); quad(((0,0,100),(100,0,100),(100,100,100),(0,100,100)))
D('objects-two','quad in obj1 and a second quad at z=100 in obj2',second,'quad','quad')
D('objects-two-hidden','objects-two with obj1 hidden',lambda:prop('c 406 230'),'objects-two','objects-two')
D('objects-two-deleted','objects-two with obj1 removed (Object panel > Delete)',lambda:act(*OP,'c 503 578','w 0.8','k Return','w 0.6'),'objects-two','objects-two')
D('object-clone','quad, Object panel > Clone, Number 1, offset 0',lambda:clone(1,0,0,0),'quad','quad')
D('object-clone-moved','quad cloned 3 times, each offset (10,20,30) from the one before or from the original',lambda:clone(3,10,20,30),'object-clone','quad')
D('object-empty','quad plus an empty second object',lambda:act(*OP,'c 424 578','w 0.8'),'quad','quad')
D('mat','quad with a new material, attached with Object > Attach current material',lambda:(newmat(),attach()),'quad','quad')
D('mat-unused','quad with a material that no face uses',newmat,'mat','quad')
def M(name,desc,*a,pair='mat',base='mat'): D(name,desc,lambda:mprop(*a),pair,base)
M('mat-name','material renamed oak wood',*fld(505,195,'oak wood'))
M('mat-name-japanese','material renamed 木材',*fld(505,195,'木材'))
M('mat-alpha','alpha 0.50',*fld(540,312,0.5),'k Tab')
M('mat-diffuse','diffuse 0.30',*fld(540,340,0.3),'k Tab')
M('mat-emission','emission 0.80',*fld(540,368,0.8),'k Tab')
M('mat-specular','specular 0.60',*fld(540,396,0.6),'k Tab')
M('mat-power','power 40.00',*fld(540,424,40),'k Tab')
M('mat-ambient','ambient 0.90',*fld(540,452,0.9),'k Tab')
M('mat-red','colour H 0 S 100 V 100',*fld(808,295,0),*fld(808,323,100),'k Tab')
M('mat-blue-dark','colour H 240 S 100 V 50',*fld(808,295,240),*fld(808,323,100),*fld(808,351,50),'k Tab')
D('mat-two','two quads: mat1 (red) on the first, mat2 (green) on the second, typed after mat2 was made',lambda:(mprop(*fld(808,323,100),'k Tab'),newmat(),mprop(*fld(808,295,120),*fld(808,323,100),'k Tab'),quad(((100,0,0),(200,0,0),(200,100,0),(100,100,0)))),'mat','mat')
D('flat','Primitive > flat at 0,0,0 with defaults (has UV)',flat,'quad')
D('flat-mat','flat with a material',lambda:(newmat(),attach()),'flat','flat')
M('tex','texture check.bmp',*fld(432,520,'check.bmp'),'k Tab',pair='flat-mat',base='flat-mat')
M('tex-alpha','alpha map check.bmp',*fld(432,548,'check.bmp'),'k Tab',pair='flat-mat',base='flat-mat')
M('tex-bump','bump map check.bmp',*fld(432,576,'check.bmp'),'k Tab',pair='flat-mat',base='flat-mat')
M('tex-all','texture, alpha map and bump map, all check.bmp',*fld(432,520,'check.bmp'),*fld(432,548,'check.bmp'),*fld(432,576,'check.bmp'),'k Tab',pair='tex',base='flat-mat')
D('cube-placed','Primitive > cube at X 100 Y 200 Z 300',lambda:prim((727,88),(100,200,300)),'empty')
def sphere32():
    act(*tool(*PRIM),'c 755 88','c 726 174','w 1',*fld(590,314,32),*fld(590,342,32),'k Tab','c 680 233','w 0.6',*fld(727,197,0),*fld(727,225,0),*fld(727,253,0),'c 726 283','w 1.5')
D('many-faces','sphere with U 32, V 32, radius 100 (1024 faces)',sphere32,'empty')
D('many-objects','quad cloned 30 times (31 objects, all in the same place)',lambda:clone(30,0,0,5),'object-clone','quad')
def blob(icon,*pts):
    a=[*tool(*BLOB),'c %d %d'%icon]
    for p in pts: a+=['c %d %d'%p,'w 0.8']
    act(*a)
for n,icon in [('sphere',(698,88)),('cylinder',(725,88)),('cube',(752,88)),('torus',(698,115)),('cone',(725,115)),('pyramid',(752,115)),('shape7',(698,142)),('shape8',(725,142)),('shape9',(752,142))]:
    D('blob-'+n,'one blob, icon %s, clicked at screen (450,450)'%n,(lambda i: lambda:blob(i,(450,450)))(icon),None if n=='sphere' else 'blob-sphere')
def mixed():
    quad(); line((0,0,100),(100,100,100)); newmat(); mprop(*fld(808,323,100),'k Tab'); attach()
    act(*OP,'c 424 578','w 0.6'); create(TRI,(-100,0,0),(-200,0,0),(-100,100,0)); prop('c 408 336',*fld(470,199,'patch')); 
    act(*OP,'c 424 578','w 0.6'); line((50,0,0),(100,100,0)); prop('c 634 406',*fld(470,199,'turned'))
D('mixed','three objects: red quad and a line; a triangle with Spline Type2; a lathed profile',mixed,'quad')
def view(k): act(*tool(*SELECT),'c 400 600','w 0.3','k %s'%k,'w 1')
def setview(): menu_v(); 
def menu_v(): act('c 244 36','w 0.4','c 300 74','w 1',*fld(492,281,45),*fld(492,308,15),*fld(492,336,10),*fld(492,374,1),'k Tab','c 427 523','w 1')


D('view-top','quad saved while the top view (F2, ortho) was showing: the file is the same as quad',lambda:view('F2'),'quad','quad')

D('view-set','quad saved with View > Set View: Head 45, Pich 15, Bank 10, Zoom 1',menu_v,'quad','quad')
def make(names=None):
    for name,desc,pair,base,f in L:
        if names and name not in names: continue
        if not names and os.path.exists('%s/%s.mqo'%(D_,name)): continue
        try:
            if base: op(r'C:\d\%s.mqo'%base)
            else: new()
            f(); sv(name); act('s m_%s'%name)
            print('ok',name,flush=True)
        except SystemExit as e:
            print('FAIL',name,e,flush=True); return False
        except Exception as e:
            print('FAIL',name,repr(e),flush=True); return False
    return True
if __name__=='__main__':
    make(sys.argv[1:] or None)
