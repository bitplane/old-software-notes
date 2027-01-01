from d import *
DEFS={}
def add(name,step,what,tog='D'): DEFS[name]=(step,tog,what)
A=(1,1000,2000); B=(2,1000,2100); C=(3,1100,2100)
# points
add('point',lambda:pts(A),'point 1 at N 1000, E 2000; no height, no description')
add('pthgt',lambda:pts(A+(12.5,'')),'as point, height 12.5')
add('ptdesc',lambda:pts(A+('','POST')),'as point, description POST')
add('ptdesc12',lambda:pts(A+('','ABCDEFGHIJKLMN')),'as point, description typed as ABCDEFGHIJKLMN (14 characters)')
add('ptpunct',lambda:pts(A+('','a,b;"c" d')),'as point, description typed as a,b;"c" d')
add('ptlower',lambda:pts(A+('','post')),'as point, description post in lower case')
add('ptnum99',lambda:pts((99,1000,2000)),'point number 99 instead of 1')
add('ptneg',lambda:pts((1,-1000.5,-2000.25,-3.25,'NEG')),'point 1 at N -1000.5, E -2000.25, height -3.25, NEG')
add('ptlarge',lambda:pts((1,9999999.12345678,8888888.5,9999.999,'LARGE')),'point 1 typed as N 9999999.12345678, E 8888888.5, height 9999.999, LARGE')
add('ptsmall',lambda:pts((1,0.00000001,0.5,0.001,'SMALL')),'point 1 typed as N 0.00000001, E 0.5, height 0.001, SMALL')
add('pthzero',lambda:pts(A+(0,'ZERO')),'point 1, height typed as 0, ZERO')
add('ptorder',lambda:pts((3,1100,2100),(1,1000,2000),(2,1000,2100)),'points entered in the order 3, 1, 2')
add('ptagain',lambda:(pts(A+(5,'OLD')),pts((1,1050,2050,6,'NEW'))),'point 1 at 1000,2000 height 5 OLD, then entered again at 1050,2050 height 6 NEW')
add('ptdel',lambda:(pts(A,B,C),delete(2,2)),'points 1 2 3, then point 2 deleted')
def delete(a,b):
    s.menu('e','Delete'); s.say(a,b); s.esc(4)
add('ptsmall',lambda:pts((1,'0.00000001',0.5,0.001,'SMALL')),'point 1 typed as N 0.00000001, E 0.5, height 0.001, SMALL')
D4=(4,1060,2000)
def lines_(P,*L): 
    pts(*P); s.draw(*L)
add('twopts',lambda:pts(A,B),'points 1 (1000,2000) and 2 (1000,2100), no line')
add('line',lambda:lines_((A,B),[1,2]),'as twopts, plus line 1 2')
add('linerev',lambda:lines_((A,B),[2,1]),'as line, drawn from 2 to 1')
add('linetwic',lambda:lines_((A,B),[1,2],[1,2]),'as line, drawn twice')
add('lineeras',lambda:(lines_((A,B),[1,2]),s.draw([1,2],cmd='Erase')),'line 1 2 drawn, then erased')
add('linepdel',lambda:(lines_((A,B),[1,2]),delete(2,2)),'line 1 2 drawn, then point 2 deleted')
add('polyopen',lambda:lines_((A,B,C),[1,2,3]),'open chain 1 2 3: (1000,2000) (1000,2100) (1100,2100)')
add('triangle',lambda:lines_((A,B,C),[1,2,3,1]),'closed chain 1 2 3 1')
add('rectangl',lambda:lines_((A,(2,1000,2100),(3,1060,2100),(4,1060,2000)),[1,2,3,4,1]),'rectangle 60 north by 100 east: 1 (1000,2000), 2 (1000,2100), 3 (1060,2100), 4 (1060,2000)')
add('twolines',lambda:lines_((A,B,(3,1060,2000),(4,1060,2100)),[1,2],[3,4]),'two separate lines 1 2 and 3 4')
# curves: centre is point 3 at (1000,2000), radius 50
O=(3,1000,2000)
add('curvecw',lambda:lines_(((1,1050,2000),(2,1000,2050),O),[1,'-3',2]),'quarter curve from 1 (north of centre) to 2 (east of it), centre 3: clockwise')
add('curveccw',lambda:lines_(((1,1050,2000),(2,1000,2050),O),[2,'-3',1]),'the same arc drawn from 2 to 1: anticlockwise')
k='35.35533906'
add('curvenor',lambda:lines_(((1,'1035.35533906','1964.64466094'),(2,'1035.35533906','2035.35533906'),O),[1,'-3',2]),'90 degree curve across north of the centre, from bearing 315 to 45')
add('curveeas',lambda:lines_(((1,'1035.35533906','2035.35533906'),(2,'964.64466094','2035.35533906'),O),[1,'-3',2]),'90 degree curve across east of the centre, from bearing 45 to 135')
add('curve170',lambda:lines_(((1,1050,2000),(2,'950.75961235','2008.68240888'),O),[1,'-3',2]),'170 degree curve clockwise from north of the centre')
add('circle3',lambda:lines_(((1,1050,2000),(2,975,'2043.30127019'),(4,975,'1956.69872981'),O),[1,'-3',2],[2,'-3',4],[4,'-3',1]),'full circle of radius 50 as three 120 degree curves 1-2, 2-4, 4-1')
add('curveune',lambda:lines_(((1,1050,2000),(2,1000,2080),O),[1,'-3',2]),'curve 1 to 2 round 3 where the two radii differ: 50 and 80')
add('dshape',lambda:lines_(((1,1050,2000),(2,950,2000),O),[1,2],[2,'-3',1]),'line 1 2 and curve from 2 to 1 round 3 (half circle, 180 degrees)')
add('hole',lambda:lines_(((1,1050,2000),(2,975,'2043.30127019'),(4,975,'1956.69872981'),O,(11,900,1900),(12,900,2100),(13,1100,2100),(14,1100,1900)),[11,12,13,14,11],[1,'-3',2],[2,'-3',4],[4,'-3',1]),'square of side 200 (points 11 to 14) with the circle of circle3 inside')

def rot(bearing,n,e,k,sure=False):
    s.menu('e','Rotate'); s.say(1,2,1,bearing,9,n,e,k)
    if sure: s.key('y'); s.quiet(.3)
    s.say(1,2); s.key('n'); s.quiet(.4); s.esc(4)
L12=lambda:lines_((A,B),[1,2])
add('moved',lambda:(L12(),rot('90',1050,2050,1)),'line 1 2 moved 50 north and 50 east with Rotate/translate: now (1050,2050)-(1050,2150)')
add('turned',lambda:(L12(),rot('60',1000,2000,1)),'line 1 2 turned about point 1 from bearing N90E to N60E')
add('scaled',lambda:(L12(),rot('90',1000,2000,2,True)),'line 1 2 scaled by 2 about point 1')
add('layer3',lambda:(L12(),s.layer(3,1,2)),'line, both points changed to layer 3 (BOUNDARY)')
add('lay2nd',lambda:(L12(),s.layer(3,2,2)),'line, only point 2 on layer 3')
add('lay1st',lambda:(L12(),s.layer(3,1,1)),'line, only point 1 on layer 3')
add('layer7',lambda:(L12(),s.layer(7,1,2)),'line on layer 7 (UTILITY)')
def cur(k):
    s.menu('s','Set cur')
    for _ in range(k-1): s.key('Down')
    s.key('Return'); s.quiet(.2); s.esc(2)
add('curlay4',lambda:(cur(4),L12()),'current layer set to 4 (EASEMENT) before the points were entered')
add('laydash',lambda:(L12(),s.linetype(1,2)),'line, linetype of layer 1 changed to 2 (dashed)')
def rename(name):
    s.menu('s','reName'); s.key('Return'); s.quiet(.2); s.key('Alt_L+c'); s.quiet(.2); s.say(name); s.esc(3)
add('layname',lambda:(L12(),rename('FENCE')),'line, layer 1 renamed from CONTROL to FENCE')
add('laylong',lambda:(L12(),rename('Ab c,d-123456')),'line, layer 1 renamed, typed "Ab c,d-123456"')
add('altlayer',lambda:(pts(*[(i,1000,2000+20*i) for i in range(1,8)]),[s.layer(2,i,i) for i in (2,4,6)],s.draw([1,2,3,4,5,6,7])),'points 1 to 7 in a row, 2 4 6 moved to layer 2, chain 1 to 7')
add('linetwir',lambda:(lines_((A,B),[1,2],[2,1])),'line 1 2 drawn, then drawn again from 2 to 1')
def accent():
    s.menu('e','edit/enter'); s.say(1,1000,2000,'')
    s.type('caf'); s.raw('Alt_L',1); time.sleep(.1)
    for k in ('KP_1','KP_3','KP_0'): s.key(k); time.sleep(.1)
    s.raw('Alt_L',0); time.sleep(.3); sh('accent'); s.key('Return'); s.quiet(.3); s.esc(3)
add('ptaccent',accent,'point 1, description typed as caf and Alt+130 on the number pad (é in code page 437)')
def quick(*t):
    for a in t:
        s.type(str(a)); time.sleep(.03); s.key('Return'); s.quiet(.06)
def many():
    P=[(i*11+j+1,1000+20*i,2000+20*j,(i*11+j+1)/10,'R%dC%d'%(i+1,j+1)) for i in range(9) for j in range(11)]
    pts(*P); s.draw(*[[i*11+j+1 for j in range(11)] for i in range(9)],*[[i*11+j+1 for i in range(9)] for j in range(11)])
add('many99',many,'99 points in 9 rows of 11, 20 apart from (1000,2000), heights 0.1 to 9.9, descriptions R1C1 to R9C11; 178 lines along the rows and columns')
def every():
    pts((1,1000,2000,10,'IP1'),(2,1000,2200,11.5,'IP2'),(3,1120,2200,12.25,''),(4,1120,2000,'','PEG'),(5,1060,2100,-2,'CENTRE'),(6,1060,2140,'',''),(7,1100,2100,'',''),(8,1030,2040,13,'TREE'),(9,1090,2060,'','MH'))
    s.draw([1,2,3,4,1]); s.draw([6,'-5',7]); s.layer(3,1,4); s.layer(2,8,8); s.layer(7,9,9); s.linetype(3,5); s.linetype(1,3)
add('every',every,'a bit of everything: 9 points, boundary 1-2-3-4-1 on layer 3 (line type 5), curve 6 to 7 round 5 on layer 1 (line type 3), one point on layer 2 and one on layer 7, heights and descriptions')
def grid():
    s.menu('f','Import'); s.key('Return'); s.quiet(.4); s.pick('GRID'); s.quiet(.6); s.key('Return'); s.quiet(.6); s.esc(4)
    s.draw(*[[i*11+j+1 for j in range(11)] for i in range(9)])
add('many99',grid,'99 points in 9 rows of 11, 20 apart from (1000,2000), heights 0.1 to 9.9, descriptions R1C1 to R9C11; 90 lines along the rows. The points were read in with File > Import, the lines typed')
