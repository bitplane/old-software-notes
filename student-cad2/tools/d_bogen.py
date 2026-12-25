from cad import *
new('BOGEN')
for i,(a,b) in enumerate(((0,90),(30,120),(90,270),(200,310),(270,45),(10,350))):
    angles(a,b)
    for t,y,h in (('arc',400,0),('earc',1100,200),('pie',1900,0),('epie',2600,150)): tool(t); put(500+1000*i,y,800+1000*i,y+h); none()
save(); shot('bogen')
do('k:Return','w:1','k:Control_L+s','w:2','s:e1','k:Return','w:1'); none(); all_(); msave('BOGENM'); shot('e2')
