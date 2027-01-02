import sys,shutil,os
sys.path.insert(0,'s');from lib import *
Dv={};
def spec(n,text):
    def f(fn): Dv[n]=(fn,text); return fn
    return f
def rect(d,x0,y0,x1,y1): d.main('draw',55).p(x0,y0).p(x1,y1).back()
def line(d,x0,y0,x1,y1): d.main('draw',39).p(x0,y0).p(x1,y1).back()
def poly(d,menu,row,finish,pts,pick=None):
    d.main(menu,row)
    if pick: d.pick(*pick);d('s:1')
    for q in pts+[pts[0]]: d.p(*q)
    d('s:1','menu:%d'%finish,'s:3').back()
BOX=(120,120,240,216); C=[(120,120),(240,120),(240,216),(120,216)]
def surf(row,pick=None,pts=C):
    def f(d):
        rect(d,*BOX); poly(d,'surf',row,199,pts,pick)
    return f
def siding(row,pick=(180,120),pts=C,base=None):
    def f(d):
        (base or (lambda d:rect(d,*BOX)))(d); poly(d,'siding',row,231,pts,pick)
    return f
spec('SF-BASE','rectangle only, (120,120)-(240,216)')(lambda d:rect(d,*BOX))
for n,row,pk,t in [('SF-EARTH',39,0,'Earth'),('SF-GRASS',55,0,'Grass'),('SF-CONCR',71,0,'Concrete'),('SF-BRICK',103,1,'Bricks'),('SF-DK2X4',119,1,'2 X 4 Deck'),('SF-DK2X6',135,1,'2 X 6 Deck')]:
    spec(n,'SF-BASE + SURFACES %s over it'%t+(', aligned to the bottom line' if pk else ''))(surf(row,(180,120) if pk else None))
spec('SF-BRKV','SF-BASE + SURFACES Bricks aligned to the RIGHT (upright) line')(surf(103,(240,168)))
Lp=[(120,120),(240,120),(240,168),(180,168),(180,216),(120,216)]
def sfl(d): poly(d,'surf',55,199,Lp)
spec('SF-GRSL','SURFACES Grass only, L-shaped boundary of 6 corners (no lines under it)')(sfl)
for n,row,pk,t in [('SD-WOOD1',39,1,'Wood 1'),('SD-WOOD2',55,1,'Wood 2'),('SD-BRICK',71,1,'Brick'),('SD-CINDR',87,1,'Cinder Blk'),('SD-ROCK1',103,0,'Rock 1'),('SD-ROCK2',119,0,'Rock 2'),('SD-SHAKE',167,1,'ROOFS Wood Shake'),('SD-COMPO',183,1,'ROOFS Composite')]:
    spec(n,'SF-BASE + SIDING %s over it'%t+(', aligned to the bottom line' if pk else ''))(siding(row,(180,120) if pk else None))
T=[(120,120),(240,120),(180,180)]
def tri(d):
    d('k:74')
    line(d,120,120,240,120);line(d,240,120,180,180);line(d,180,180,120,120)
spec('SD-GABLE','three lines as a gable (120,120)(240,120)(180,180) + ROOFS Wood Shake inside, aligned to the bottom')(siding(167,(180,120),T,tri))
def sym(d,cat,item,pt,size=None,wall=None,align=()):
    d.main('sym',cat); d.menu(item)
    if wall: d.pick(*wall); d('s:1')
    for r in ([size] if size else [])+list(align): d.menu(r)
    d.p(*pt); d('s:2').back(2)
C_={'door':39,'slid':55,'gar':71,'win':103,'dec':135,'evg':151,'shr':167,'irr':199,'yard':215,'games':231,'shed':247,'misc':263}
def S(cat,item,pt=(360,240),**k): return lambda d:sym(d,C_[cat],item,pt,**k)
for n,cat,row,size,t in [('TR-DEC1','dec',39,None,'DEC1 (Style A), 5 ft'),('TR-DEC1L','dec',39,119,'DEC1 picked 20 ft on the size menu'),
 ('TR-DEC2','dec',55,119,'DEC2, 20 ft'),('TR-DEC3','dec',71,119,'DEC3, 20 ft'),('TR-DEC4','dec',87,119,'DEC4, 20 ft'),('TR-EVG1','evg',39,119,'EVG1, 20 ft'),
 ('TR-EVG2','evg',55,119,'EVG2, 20 ft'),('TR-PALM','evg',103,119,'PALM, 20 ft'),('EL-DEC1','dec',183,119,'DEC1E elevation, 20 ft'),('EL-EVG1','evg',183,119,'EVG1E elevation, 20 ft'),('EL-PALM','evg',247,119,'PALME elevation, 20 ft'),
 ('SH-DEC1','shr',39,None,'DSHRUB1, 1 ft'),('SH-DEC6','shr',39,119,'DSHRUB1 picked 6 ft'),('SH-EVG6','shr',87,119,'ESHRUB1, 6 ft'),('SH-EVGE','shr',215,119,'ESHRUBE1 elevation, 6 ft'),
 ('SP-360','irr',71,None,'SP360, radius 10 ft'),('SP-360R','irr',71,119,'SP360, radius 30 ft'),('SP-180','irr',119,None,'SP180, radius 10 ft')]:
    spec(n,t+' at (360,240)')(S(cat,row,size=size))
for n,cat,row,t in [('TR-HEDGE','dec',119,'DHEDGE section'),('TR-GCOV','dec',135,'GCOVER section'),('TR-EHEDG','evg',135,'EHEDGE section'),
 ('SP-SQR','irr',183,'SQUARE sprinkler'),('SP-SIDE','irr',231,'SIDESTRP sprinkler'),('MS-FENCE','misc',55,"FENCE, 9 ft"),('MS-RRTIE','misc',87,'RRTIE, 8 ft'),('MS-BWALL','misc',103,'BWALL1 brick row'),
 ('MS-FLAG','misc',151,'FSTONE flagstone'),('MS-NORTH','misc',199,'NORTH arrow'),('YD-SPA','yard',103,'SPA'),('YD-GAZEB','yard',119,'GAZEBO'),('YD-CAR','yard',167,'CAR'),('YD-KPOOL','yard',231,'KPOOL kidney pool'),
 ('GM-TENN','games',183,'TENNIS1 court'),('SHD-PLAN','shed',39,'SHEDFP flat roof shed, plan'),('SHD-GFR','shed',135,'SHEDGF gable shed, front elevation')]:
    spec(n,t+' at (360,240)')(S(cat,row))
spec('YD-CAR45','YD-CAR with HELP ALIGN 45 per Click pressed once before placing')(S('yard',167,align=[183]))
spec('YD-CARFL','YD-CAR with HELP ALIGN Flip 180 pressed before placing')(S('yard',167,align=[55]))
spec('YD-CARSW','YD-CAR with HELP ALIGN <Swap> pressed before placing')(S('yard',167,align=[87]))
def car(d): sym(d,C_['yard'],167,(360,240))
WIN=[(240,120),(480,360)]
def chg(row,corners,acts):
    def f(d):
        car(d); d.main('change',row)
        for q in corners: d.p(*q)
        acts(d); d('s:2').back()
    return f
def txt(t): return lambda d:d('t:'+t)
spec('CH-MOVE','YD-CAR, then Area Move 120 in to the right (angle draw on)')(chg(151,WIN+[(360,240),(480,300)],lambda d:None))
spec('CH-COPY','YD-CAR, then Area Copy once by (240,0)')(chg(199,WIN+[(360,240),(600,240)],txt('1')))
spec('CH-ERASE','YD-CAR, then Area Erase over it (definition left or not)')(chg(103,WIN,lambda d:None))
spec('CH-ROT30','YD-CAR, then Area Rot 30 degrees about (360,240)')(chg(231,WIN+[(360,240)],txt('30')))
spec('EMPTY','saved with nothing drawn')(lambda d:None)
def wall(d): line(d,120,240,480,240)
spec('WL-BASE','one wall line (120,240)-(480,240)')(wall)
for n,cat,row,t in [('WL-DOOR','door',87,'36" swing door D36'),('WL-WIN','win',71,'48" window W48'),('WL-SLID','slid',119,'72" sliding door S72'),('WL-GAR','gar',103,'16 ft garage door G16')]:
    def f(d,cat=cat,row=row): wall(d); sym(d,C_[cat],row,(240,240),wall=(420,240))
    spec(n,'WL-BASE + plan %s, wall picked at (420,240), location (240,240)'%t)(f)
def floor(cat,row,key=None,srow=None):
    def f(d):
        line(d,120,120,480,120); sym(d,C_[cat],row,(240,120),wall=(420,120))
        if key: d.main('style',srow); d('s:1','kc:'+key,'s:5').back()
    return f
spec('ST-DOOR','floor line (120,120)-(480,120) + elevation 36" door DW36E, location (240,120)')(floor('door',183))
spec('ST-DGLAS','ST-DOOR + CHNG STYLE Door > Glass')(floor('door',183,'g',55))
spec('ST-DLITE','ST-DOOR + CHNG STYLE Door > Lite')(floor('door',183,'l',55))
spec('ST-GAR','floor line + elevation 16 ft garage door GP16E')(floor('gar',199))
spec('ST-GARCR','ST-GAR + CHNG STYLE Garage > Cross')(floor('gar',199,'c',103))
def many(d):
    for i,(cat,row) in enumerate([('shr',39),('shr',87),('misc',119)]):
        y=120+i*120
        sym(d,C_[cat],row,(48,y))
        d.main('change',199); d.p(36,y-12).p(60,y+12).p(48,y).p(54,y); d('t:99','s:8').back()
spec('MANY300','three rows of 100: DSHRUB1, ESHRUB1, RSTONE, each placed once and Area Copied 99 times at 6 in steps')(many)
def garden(d):
    rect(d,0,0,672,480); rect(d,156,120,516,360)
    for x,y,row in [(72,408,39),(600,408,55)]: sym(d,C_['dec'],row,(x,y),size=119)
    sym(d,C_['evg'],39,(600,72),size=103); sym(d,C_['shr'],39,(132,240),size=87); sym(d,C_['irr'],71,(72,72))
    sym(d,C_['door'],87,(300,120),wall=(480,120)); sym(d,C_['win'],71,(300,360),wall=(480,360))
    poly(d,'surf',55,199,[(12,144),(132,144),(132,336),(12,336)])
    poly(d,'surf',71,199,[(288,12),(348,12),(348,108),(288,108)])
    sym(d,C_['yard'],167,(420,60)); sym(d,C_['misc'],199,(624,240))
spec('GARDEN','plot 56x40 ft, house 30x20 ft, trees, shrub, sprinkler, door, window, grass, concrete path, car, north arrow')(garden)
if __name__=='__main__':
    names=sys.argv[1:]
    import time
    for n in names:  # a file left from an earlier run would stop the save with a question: move it aside
        for e in ('GCD','DXF','DWG','BAK'):
            f='C/LANDSCAP/%s.%s'%(n,e)
            if os.path.exists(f): os.replace(f,'out/old/%s.%d.%s'%(n,time.time(),e))
    a=[]
    for n in names:
        d=D(); Dv[n][0](d)
        a+=d.a+save(n.lower())+['shot:'+n]+restart
    run(a)
    print(len([n for n in names if os.path.exists('C/LANDSCAP/%s.GCD'%n)]),'of',len(names))
