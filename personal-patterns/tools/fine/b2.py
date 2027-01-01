from piece import *
click(664,556); time.sleep(1.5); print(titles())
for mes, name in [('plain-a-shoulder.mes', 'sloper-front-basic-shoulder5625'), ('plain-a-armhole.mes', 'sloper-front-basic-armhole725')]:
    load(mes); click(510,278); time.sleep(2.5); sloper(name, 'front', 'basic'); click(664,556); time.sleep(1.5); print(titles())
load('plain-a.mes')
click(350,278); time.sleep(2.5)
if has('Personal Patterns'): key('Return'); time.sleep(1.5)
shot('blouses'); print(titles())
