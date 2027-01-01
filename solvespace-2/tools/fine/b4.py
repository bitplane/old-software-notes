import sys; sys.path.insert(0,__file__.rsplit('/',1)[0])
from drv import *
def text(h=15,a=None,b=(-20,0)):
    key('t'); pt(*(a or (-20,h))); pt(*b); esc(); esc()
def seltext(): pt(-3.6,7); w(.8)
def chtext(s):
    text(); seltext(); click(977,142,after=.8); key('ctrl+a'); key('Delete')
    if s: typ(s)
    key('Return',after=1.2); esc()
def page(g,*clicks):          # open group page g002/g003 from home, click things
    key('Escape'); click(831,12,after=.8); click(986,{2:141,3:161}[g],after=1)
    for c in clicks: click(*c,after=1)
def rc(): rect((-20,-10),(20,10))
def pts(*p):
    for q in p: key('p'); pt(*q)
    esc()
def P(*p): 
    for q in p: pt(*q)
def twolines(): line((-30,-5),(0,-5)); line((-30,0),(-10,20))
items=[
 ('text-abc',lambda:text()),
 ('text-hello',lambda:chtext('Hello World 123')),
 ('text-accents',lambda:chtext('Café Ångström Øre ß')),
 ('text-empty',lambda:chtext('')),
 ('text-long',lambda:chtext('The quick brown fox jumps over the lazy dog 0123456789 again and again')),
 ('text-height-30',lambda:text(h=30)),
 ('text-angle-30',lambda:text(a=(-30,17.4),b=(-20,0))),
 ('text-serif',lambda:(text(),seltext(),click(913,212,after=1.5),esc())),
 ('text-construction',lambda:(text(),seltext(),key('g',after=1),esc())),
 ('group-base',rc),
 ('group-renamed',lambda:(rc(),page(2,(1116,81)),typ('outline'),key('Return',after=1))),
 ('group-hidden',lambda:(rc(),key('Escape'),click(831,12,after=.8),click(862,141,after=1))),
 ('group-relaxed',lambda:(rc(),page(2,(820,201)))),
 ('two-groups',lambda:(rc(),P((0,0)),key('shift+w',after=2),circle((10,5),4))),
 ('group-sketch-3d',lambda:(key('shift+3',after=2),line((-20,-10),(30,20)))),
 ('c-vertical',lambda:(line((5,-10),(7,20)),P((6,5)),key('v',after=1),esc())),
 ('c-points-horizontal',lambda:(pts((-20,10),(20,14)),P((-20,10),(20,14)),key('h',after=1),esc())),
 ('c-points-vertical',lambda:(pts((-20,10),(-16,-14)),P((-20,10),(-16,-14)),key('v',after=1),esc())),
 ('c-points-distance',lambda:(pts((-20,10),(20,14)),P((-20,10),(20,14)),key('d',after=1),esc())),
 ('c-point-line-distance',lambda:(line((-30,-10),(30,-10)),pts((0,15)),P((0,15),(15,-10)),key('d',after=1),esc())),
 ('c-projected-distance',lambda:(line((-30,-20),(30,-20)),pts((-20,0),(20,16)),P((-20,0),(20,16),(15,-20)),key('d',after=1),esc())),
 ('c-point-on-circle',lambda:(circle((0,0),15),pts((20,20)),P((20,20),(-15,0)),key('o',after=1),esc())),
 ('c-equal-angle',lambda:(twolines(),line((5,-20),(35,-20)),line((5,-15),(35,0)),P((-15,-5),(-20,10),(20,-20),(21,-7)),key('q',after=1.5),esc())),
 ('c-equal-line-arc',lambda:(line((-35,-15),(0,-15)),key('a'),pt(20,0),pt(0,0),esc(),P((-17,-15),(10,10)),key('q',after=1.5),esc())),
 ('c-symmetric-horizontal',lambda:(line((10,-14),(12,18)),P((11,2)),key('y',after=1.5),esc())),
 ('c-symmetric-about-line',lambda:(line((0,-20),(4,20)),pts((-20,0),(15,8)),P((-20,0),(15,8),(2,0)),key('y',after=1.5),esc())),
 ('c-angle',lambda:(twolines(),P((-15,-5),(-20,10)),key('n',after=1),esc())),
 ('c-diameter-25',lambda:(circle((0,0),10),P((-7,7.2)),key('d',after=1),dbl(*S(0,0)),typ('25'),key('Return',after=1),esc())),
]
only=sys.argv[1:]
run(items); sheet([n for n,f in items],'s8')
