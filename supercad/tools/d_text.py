from cad import *
new()
Y=40
for i,(n,t) in enumerate((('Tor 4',0),('Dach 5',1),('Holz 6',1),('Blech 9',1),('Rohr 1',1),('Glas 3',1))):
    text((),t); tok(); write(n,30,45+30*i)
text((),1); tok()
for i,t in enumerate(('Fett','Hell','Schief','Strich','Hohl','Schatten')):
    text((i,)+((i-1,) if i else ())); tok(); write(t,180,45+30*i)
text((5,0,2)); tok(); write('Beides',180,230); text((0,2))
do('c:320,223','w:.3'); tok(); write('W90',340,120)
text((),0,1); tok(); write('W180',460,60); text((),0,1); tok(); write('W270',540,60); text((),0,1); tok()
for i,t in enumerate(('A','AB','ABC','A B C D E F','Tor 12 mm breit')): write(t,30,260+20*i)
save('TEXT.ZNG'); off(); shot('text')
