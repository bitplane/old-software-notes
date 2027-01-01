import sys,math; sys.path.insert(0,__file__.rsplit('/',1)[0])
from drv import *
def arc(a,b,c=None):
    key('a'); pt(*a); pt(*b); esc()
    if c: drag(*S((a[0]+b[0])/2,(a[1]+b[1])/2),*S(*c)); esc()
def points(*p):
    for q in p: key('p'); pt(*q)
    esc()
hexa=[(20,0),(10,17.4),(-10,17.4),(-20,0),(-10,-17.4),(10,-17.4)]
items=[
 ('empty',lambda:None),
 ('base-line',lambda:line((-20,10),(30,20))),
 ('polyline-open',lambda:poly([(-30,-10),(-10,20),(10,-10),(30,20)])),
 ('polyline-closed',lambda:poly([(-20,-10),(20,-10),(0,20)],True)),
 ('polygon-hexagon',lambda:poly(hexa,True)),
 ('circle-r10',lambda:circle((10,6),10)),
 ('circle-r16',lambda:circle((10,6),16)),
 ('arc-semi-ab',lambda:arc((20,10),(-10,10))),
 ('arc-semi-ba',lambda:arc((-10,10),(20,10))),
 ('arc-across-0',lambda:arc((14,-16),(14,16))),
 ('arc-quarter',lambda:arc((24,0),(0,24),(0,0))),
 ('points-3',lambda:points((-12.2,-7.4),(4.2,6.4),(33.4,21.6))),
]
run(items); sheet([n for n,f in items],'s1')
