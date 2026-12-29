"""the bell: a twelve-sided figure, sized plane by plane"""
from vu import *
def first_screen():
    mark('first'); time.sleep(2)
def create():
    mark('create'); press('1'); press('Return',after=4); mark('open'); press('o',after=3)
R0=12
PROFILE=[('stud',8,1.1),('shoulder',10,2.0),('round1',14,2.3),('round2',20,2.5),('waist',50,2.7),('flare1',66,3.1),('flare2',76,3.7),('lip',80,4.0)]
def outline():
    pts=ngon(R0)
    mark('to_start'); move(*pts[0]); mark('start'); press('s',after=1.0)
    for i,p in enumerate(pts[1:]):
        mark('side%d'%(i+1)); move(*p); press('l',after=0.8)
    mark('end'); press('e',after=4)
def profile():
    for name,z,m in PROFILE:
        mark(name); plane(z); mark(name+'_size'); magto(m,R0); time.sleep(0.5); shot(name)
def close():
    mark('close'); press('c',after=3); mark('open_top'); press('y',after=4); mark('quit'); press('q',after=5)
