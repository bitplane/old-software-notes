import sys; sys.path.insert(0,__file__.rsplit('/',1)[0])
from drv import *
A,B=(-20,10),(30,20)
def base(): line(A,B)
def pts():
    for q in ((-12.2,-7.4),(4.2,6.4),(33.4,21.6)): key('p'); pt(*q)
    esc()
def snapped():
    pts(); pt(-12.2,-7.4); pt(4.2,6.4); pt(33.4,21.6); click(47,11,after=.8); click(95,94,after=1); esc()
def two(): line((-30,10),(-5,25)); line((5,-25),(30,-10))
def deleted(): two(); pt(17.5,-17.5); key('Delete',after=1); esc()
def moved(): base(); drag(*S(5,15),*S(5,-25)); esc()
def endmoved(): base(); move(600,600); w(1); drag(*S(30,20),*S(20,-20)); esc()
def pm(**k):
    line((6,4),(30,8)); line((30,8),(30,24)); pt(18,6); pt(30,16); paste_t(**k)
items=[
 ('line-dist-frac',lambda:(base(),dist(A,B,'33.333'))),
 ('line-dist-inches-view',lambda:(base(),dist(A,B,'33.333'),None)),
 ('line-dist-huge',lambda:(base(),dist(A,B,'500000'))),
 ('line-dist-tiny',lambda:(base(),dist(A,B,'0.001'))),
 ('points-3',pts),
 ('points-3-snapped',snapped),
 ('two-lines',two),
 ('two-lines-one-deleted',deleted),
 ('line-moved',moved),
 ('line-end-moved',endmoved),
 ('paste-none',lambda:(line((6,4),(30,8)),line((30,8),(30,24)),esc())),
 ('paste-mirrored',lambda:pm(scale=-1)),
 ('paste-scaled-half',lambda:pm(scale=0.5)),
]
import drv
def inch(): 
    click(80,11,after=.8); click(134,254,after=1); move(395,720); shot('d-line-dist-inches-view','800x730+0+0')
items[1]=('line-dist-inches-view',lambda:(base(),dist(A,B,'33.333'),inch()))
def mm(): click(80,11,after=.8); click(139,271,after=1)
drv.AFTER={'line-dist-inches-view':mm}
run(items); sheet([n for n,f in items],'s2')
