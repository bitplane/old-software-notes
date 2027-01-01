import math
menu('Generate','Spin'); alt('s'); alt('a'); idle()
tool('Extrude',10,1)
new(); block('SEG10',-8,-4,8,4); sv('SEG10')
tool('Extrude',1,1)
new(); star=[]
for i in range(50):
    r=14.4 if i%2==0 else 10.4; a=math.pi/2-2*math.pi*i/50
    star.append((round(r*math.cos(a)/0.8)*0.8, round(r*math.sin(a)/0.8)*0.8))
poly('STAR50',*star); print('star',[(round(x,1),round(y,1)) for x,y in star]); sv('STAR50')
menu('Generate','Extrude'); alt('s'); alt('a'); idle()
new(); poly('OFFGRID',(-7.3,-3.7),(1.3,8.9),(9.1,-5.1)); sv('OFFGRID')
new(); poly('TINY',(0,0),(0,0.3),(0.3,0)); sv('TINY')
menu('Generate','Extrude'); alt('s'); alt('a'); idle()
tool('Spin',12,3); new(); turn('CONE',(0,8),(6.4,-4),(0,-4)); sv('CONE')
tool('Spin',3,3); new(); turn('SPIN3',(4,4),(8,4),(8,-4),(4,-4)); sv('SPIN3')
tool('Spin',32,3); new(); turn('SPIN32',(4,4),(8,4),(8,-4),(4,-4)); sv('SPIN32')
