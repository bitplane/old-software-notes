"""practice.py - the practice piece, a birdhouse at half size, drawn at a person's speed with the time of every step"""
import sys
from icad import *
awake(1); h=Icad(speed=float(sys.argv[1]) if len(sys.argv)>1 else 1.2); log=[]
def step(name,f):
    t=time.time(); f(); d=time.time()-t; log.append((name,d)); time.sleep(.3); grab().crop((OX,OY,OX+640,OY+400)).save(f'{D}/shots/pr-{len(log):02}.png'); print(f'{len(log):2} {d:5.1f} {name}',flush=True); time.sleep(.7)
def many(*fs): return lambda: [f() for f in fs]
try:
    h.restore(); time.sleep(1)
    step('positions, half-inch grid, snap to it',many(lambda: h.menu('options',9),lambda: h.menu('options',8,0),lambda: h.menu('options',7,0),lambda: time.sleep(.4),h.view))
    step('front: walls and gable, joined-up line',many(lambda: h.tool('line'),lambda: h.line((1,1.5),(4,1.5),(4,4.5),(2.5,6),(1,4.5),(1,1.5))))
    step('thick brown line for the roof',many(lambda: h.color(8),lambda: h.ltype(7),lambda: h.tool('line'),lambda: h.line((.5,4),(2.5,6),(4.5,4))))
    step('entrance hole',many(lambda: h.color(4),lambda: h.ltype(7),lambda: h.tool('circle'),lambda: h.two((2.5,3.5),(3,3.5))))
    step('side: wall',many(lambda: h.tool('box'),lambda: h.two((6,1.5),(9,4.5))))
    step('side: roof, thick',many(lambda: h.color(8),lambda: h.ltype(7),lambda: h.tool('box'),lambda: h.two((5.5,4),(9.5,6))))
    step('dashed line for the floor, thin',many(lambda: h.color(4),lambda: h.ltype(7),lambda: h.ltype(2),lambda: h.tool('line'),lambda: h.line((6,2),(9,2)),lambda: h.line((1,2),(4,2))))
    step('red centre line',many(lambda: h.color(6),lambda: h.ltype(4),lambda: h.tool('line'),lambda: h.line((2.5,1),(2.5,6.5))))
    step('one dimension line',many(lambda: h.color(12),lambda: h.ltype(0),lambda: h.tool('line'),lambda: h.line((1,1),(4,1))))
    step('zoom in on its left end, finer grid',many(lambda: h.zoom((.5,.5),(1.7,1.4)),lambda: h.finer(1)))
    step('arrowhead',many(lambda: h.tool('line'),lambda: h.line((1,1),(1.125,1.0625),(1.125,.9375),(1,1))))
    step('clone it',many(lambda: h.tool('clone'),lambda: h.pick(1.125,.94),lambda: h.at(1.5,.9375,False),h.pause,h.click_))
    step('turn the copy round, twice 90 degrees',many(lambda: h.edit('rotate',1),lambda: h.pick(1.5,.94),lambda: h.pick(1.5,.94)))
    grab().save(D+'/shots/pr-arrow.png'); print(h.bar())
    step('whole drawing again',many(lambda: h.menu('options',3),lambda: time.sleep(.6),lambda: h.menu('options',8,1),lambda: time.sleep(.6),lambda: h.menu('options',8,1),lambda: h.menu('options',8,0),lambda: time.sleep(.4),h.view))
    print(h.bar())
    step('move the copy to the right end',many(lambda: h.edit('move'),lambda: h.pick(1.5,.95,None),lambda: (time.sleep(.3),h.click_(3),time.sleep(.3),h.click_()),lambda: h.at(4,1,False),h.click_))
    step('group the dimension',lambda: h.group((.5,.6),(4.5,1.3)))
    step('clone it for the side view',many(lambda: h.tool('clone'),lambda: h.pick(3,1),lambda: h.c(8,1)))
    step('and for the height, then turn it',many(lambda: h.c(3,1,1,False),lambda: (time.sleep(.3),h.click_()),lambda: h.c(5.5,3),lambda: h.edit('rotate',1),lambda: h.pick(5.5,3)))
    step('title and sizes',many(lambda: h.color(4),lambda: h.text(5.5,6.5,'BIRDHOUSE  1:2'),lambda: h.text(2,.5,'6 IN'),lambda: h.text(7,.5,'6 IN'),lambda: h.text(4.5,3,'6 IN')))
    step('save',lambda: h.saveas('birdhouse.cad'))
    step('rulers off, everything in view',many(lambda: h.menu('options',4),lambda: h.menu('options',3),lambda: time.sleep(.8)))
    h.adraw('birdhouse.adraw'); h.plot('birdhouse.hpgl'); h.prnt('birdhouse.prn')
except (Problem,AssertionError) as e: print('PROBLEM',repr(e)); grab().save(D+'/shots/pr-problem.png')
finally: print('total',round(sum(d for _,d in log)),'s'); h.close(); awake(0)
