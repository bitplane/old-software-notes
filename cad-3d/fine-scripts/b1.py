import math
new(); sv('EMPTY')
new(); poly('PRISM',(-8,-4),(0,8),(8,-4)); sv('PRISM')
new(); star=[]
for i in range(50):
    r=16 if i%2==0 else 12; a=math.pi/2-2*math.pi*i/50
    star.append((round(r*math.cos(a)/0.8)*0.8, round(r*math.sin(a)/0.8)*0.8))
poly('STAR50',*star); print('star',[(round(x,1),round(y,1)) for x,y in star]); sv('STAR50')
new(); block('SEG10',-8,-4,8,4,seg=(10,1)); sv('SEG10')
menu('Generate','Extrude'); alt('r',1); segs(1,10); alt('s'); alt('a'); idle()   # back to 1 segment, snap off
new(); poly('OFFGRID',(-7.3,-3.7),(1.3,8.9),(9.1,-5.1)); sv('OFFGRID')
new(); poly('TINY',(0,0),(0,0.3),(0.3,0)); sv('TINY')
menu('Generate','Extrude'); alt('s'); alt('a'); idle()   # snap on again
new(); turn('CONE',(0,8),(6.4,-4),(0,-4),seg=(12,32)); sv('CONE')
new(); turn('SPIN3',(4,4),(8,4),(8,-4),(4,-4),seg=(3,12)); sv('SPIN3')
new(); turn('SPIN32',(4,4),(8,4),(8,-4),(4,-4),seg=(32,3)); sv('SPIN32')
