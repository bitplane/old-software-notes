# code, final name, view, steps. p: takes X,height,depth
def P(a): return 'p:'+','.join('%s'%v for v in a)
def poly(pts, gaps=()):   # gaps: numbers (from 0) of points reached without a line
    o=[]
    for i,q in enumerate(pts): o+=[P(q), 'k:Home' if i==0 or i in gaps else 'k:Insert']
    return o
def circ(start, centre, key='o'): return [P(start),'k:Home',P(centre),'k:'+key]
def centre(a): return [P(a),'k:c']
BASE=[(100,50,50),(180,50,50),(180,90,50),(180,90,90)]
BLK=[(100,50,50),(140,50,50),(140,90,50),(180,90,90),(180,50,90)]
def blk(*ops): return poly(BLK)+centre((140,70,70))+[P(BLK[1]),'k:F6',P(BLK[3]),'k:Shift_L+F6']+list(ops)
SQ=[(100,50,50),(180,50,50),(180,50,130),(100,50,130)]
def box(x0,x1,h0,h1,d0,d1):
    f=[(x0,h0,d0),(x1,h0,d0),(x1,h1,d0),(x0,h1,d0),(x0,h0,d0)]; b=[(x,h,d1) for x,h,_ in f]
    o=poly(f)+poly(b)
    for x,h,_ in f[:4]: o+=poly([(x,h,d0),(x,h,d1)])
    return o
C=(140,50,90); S=(180,50,90)
D=[
 ('LINEX','line-x','p',poly([(100,50,50),(180,50,50)])),
 ('LINEH','line-height','e',poly([(100,40,50),(100,120,50)])),
 ('LINED','line-depth','p',poly([(100,50,40),(100,50,120)])),
 ('LINE3D','line-3d','p',poly([(60,30,40),(200,150,170)])),
 ('LINEFR','line-fraction','p',poly([('100.12345678','50.5','50.25'),('180.87654321','50.5','50.25')])),
 ('LINENEG','line-negative','p',poly([(-100,-50,-40),(-20,-10,-5)])),
 ('LINEBIG','line-large','p',poly([(0,0,0),('9999.99999999',9999,'1234.5')])),
 ('LINETINY','line-tiny','p',poly([('0.00000001','0.00000002','0.00000003'),('0.0001','0.0002','0.0003')])),
 ('LINEZERO','line-zero-length','p',poly([(100,50,50),(100,50,50)])),
 ('POINT','point','p',[P((100,50,50)),'k:Home']),
 ('POINT0','point-origin','p',[P((0,0,0)),'k:Home']),
 ('OPEN','polyline-open','p',poly(SQ)),
 ('CLOSED','polyline-closed','p',poly(SQ+SQ[:1])),
 ('GAP','polyline-gap','p',poly(SQ+SQ[:1],(2,))),
 ('SEC90','circle-sector-90','p',['v:,,90,']+circ((180,50,50),(140,50,50))),
 ('SEC120','circle-sector-120','p',['v:,,120,']+circ((180,50,50),(140,50,50))),
 ('SECNEG','circle-sector-minus30','p',['v:,,-30,']+circ((180,50,50),(140,50,50))),
 ('SEC7','circle-sector-7','p',['v:,,7,']+circ((180,50,50),(140,50,50))),
 ('SEC100','circle-sector-100','p',['v:,,100,']+circ((180,50,50),(140,50,50))),
 ('SEC1','circle-sector-1','p',['v:,,1,']+circ(S,C)+['w:20']),
 ('RAD0','circle-radius-0','p',['v:,,30,']+circ((140,50,50),(140,50,50))),
 ('OFFPLANE','circle-start-off-plane','p',['v:,,30,']+circ((180,80,50),(140,50,50))),
 ('ARCNEG','arc-minus30','p',['v:,,-30,']+circ(S,C,'a')),
 ('ARC0','arc-across-zero','p',['v:,,60,']+circ(('174.64101615',50,110),C,'a')),
 ('ARC180','arc-180','p',['v:,,180,']+circ(S,C,'a')),
 ('YAW30','yaw-30','p',poly(BASE)+centre((140,70,70))+['v:,30,,','k:y']),
 ('YAWNEG','yaw-minus90','p',poly(BASE)+centre((140,70,70))+['v:,-90,,','k:y']),
 ('ROLL30','roll-30','e',poly(BASE)+centre((140,70,70))+['v:,30,,','k:r']),
 ('PITCH30','pitch-30','l',poly(BASE)+centre((140,70,70))+['v:,30,,','k:t']),
 ('EXP09','expand-0.9','p',poly(BASE)+centre((140,70,70))+['v:,,,0.9','k:x']),
 ('EXP0','expand-0','p',poly(BASE)+centre((140,70,70))+['v:,,,0','k:x']),
 ('EXP3RD','expand-0.3333333','p',poly(BASE)+centre((140,70,70))+['v:,,,0.3333333','k:x']),
 ('MOVENEG','move-negative','p',poly(BASE)+[P((100,80,80)),'k:m',P((80,70,60)),'k:m']),
 ('CPYTURN','copy-turned','p',poly(BASE)+centre((140,70,70))+['v:,90,,',P((100,50,50)),'k:F10',P((100,50,130)),'k:F10','k:y','k:F10']),
 ('BLKBASE','block-base','p',blk()),
 ('BLKMOVE','block-move','p',blk(P((100,50,50)),'k:Alt_L+m',P((120,50,70)),'k:Alt_L+m')),
 ('BLKYAW','block-yaw-90','p',blk('v:,90,,','k:Alt_L+y')),
 ('BLKROLL','block-roll-90','e',blk('v:,90,,','k:Alt_L+r')),
 ('BLKRPLAN','block-reflect-plan','l',blk('k:Shift_L+F5')),
 ('BLKRELEV','block-reflect-elevation','e',blk('k:Shift_L+F4')),
 ('BOX','box','p',box(100,180,60,120,40,80)),
 ('PYRAMID','pyramid','p',poly([(100,50,50),(180,50,50),(180,50,130),(100,50,130),(100,50,50),(140,130,90),(180,50,50)])+poly([(180,50,130),(140,130,90),(100,50,130)])),
 ('DRUM','drum-8-sided','p',['v:,,45,']+circ(S,C)+['w:3',P((140,50,90)),'k:F10',P((140,120,90)),'k:F10','k:F10','w:2']+poly([(180,50,90),(180,120,90)])+poly([(100,50,90),(100,120,90)])),
 ('GLOBE','three-circles','p',['v:,,15,']+circ((180,100,100),(140,100,100))+['w:3','k:e']+circ((180,100,100),(140,100,100))+['w:3','k:l']+circ((140,100,140),(140,100,100))+['w:3','k:p']),
 ('HOLE','square-with-hole','p',['v:,,15,']+poly([(80,50,30),(200,50,30),(200,50,150),(80,50,150),(80,50,30)])+circ((170,50,90),(140,50,90))+['w:4']),
 ('MIXED','mixed','p',['v:,,30,']+poly([(-20,20,20),(60,20,20),(60,90,20)])+[P((90,40,60)),'k:Home']+circ((130,50,90),(100,50,90))+['w:3','k:e','v:,,45,']+circ((220,80,60),(190,80,60),'a')+['k:a','k:a','k:p']+poly([('200.5',30,'150.25'),(260,130,40)])),
]
