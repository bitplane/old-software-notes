"""new.py NAME... - draws our new scenes from the clean empty one, saves and exports them"""
from mk import *
S={}
def scene(f): S[f.__name__.replace('_','-')]=f; return f
def plane(): ed.plane(*Q)
def finish(n):
    tool('select'); click(500,310); save(n); export('qrt',n+'-qrt'); export('bau',n+'-bau'); sh('m-'+n)
def rust(**k): colour(1,'Rust',smooth=k.pop('smooth',False),**k); plane(); paint(1)
@scene
def colour_diffuse(): rust(diff=(10,20,30))
@scene
def colour_mirror(): rust(mirror=(20,30,40))
@scene
def colour_transmit(): rust(trans=(81,82,83))
@scene
def colour_index(): rust(index=1.45)
@scene
def colour_smooth(): rust(smooth=True)
@scene
def colour_rename(): colour(1,'Abcdefghijklmnopqrs',smooth=False); plane(); paint(1)
@scene
def colour_new(): colour(None,'Extra',(11,22,33),smooth=False); plane()
@scene
def painted_moss(): plane(); paint(2)
@scene
def plane_far(): ed.plane((-100,-100,0),(-100,100,0),(100000,60000,0),(100,-100,0))
@scene
def plane_negative(): ed.plane((-400,-250,-300),(-390,-100,-300),(-200,-120,-300),(-210,-240,-300))
@scene
def scaled(): plane(); scale(2,0.5,1)
@scene
def scaled_fraction(): plane(); scale(1.2345,-0.5,1)
@scene
def turn_negative(): plane(); rotate(0,0,-35)
@scene
def turn_400(): plane(); rotate(0,0,400)
@scene
def two_planes(): plane(); ed.plane((-300,-200,0),(-300,-100,0),(-200,-100,0),(-200,-200,0))
@scene
def deleted():
    two_planes(); sel(0); go('k:Delete','w:.8')
@scene
def fitted():
    plane(); tool('fit'); click(135,393); coords(375,367,0,0,0); coords(375,393,0,200,0); sh('fitbox')
@scene
def extrude_circle():
    nosel(); tool('extrude'); snapgrid(0); pts=((100,0),(50,90),(-50,90),(-100,0),(-50,-90),(50,-90),(90,-30)); pt(*pts[0]); go('w:.8')
    for q in pts: pt(*q)
    click(487,394); click(191,374); click(191,398); click(375,376); go('u:80'); sh('circlebox'); click(555,375); go('w:.8')
@scene
def matrix_1x1(): matrix(1,1)
@scene
def matrix_400(): matrix(20,20); scale(0.2,0.2,1)
@scene
def sweep_default(): sweep(P2)
@scene
def sweep_spiral(): sweep(P2,720,20,shift=10)
@scene
def sweep_3faces(): sweep(P2,360,3)
@scene
def sweep_togrid(): sweep(P2,360,8); key('n')
@scene
def unmeshed(): pair(); allsel(); key('l')
@scene
def object_empty(): newobject('Empty'); edit(0)
@scene
def object_unplaced(): flag(); edit(0)
@scene
def object_name10(): newobject('Abcdefghij'); plane(); edit(0); put(1,0,0,0)
@scene
def placed_twice(): flag(); edit(0); put(1,0,0,0); put(1,-200,50,0)
@scene
def placed_turnx(): flag(); edit(0); put(1,0,0,0); rotate(0,35,0)
@scene
def make_root(): flag(); go('n:250,150','w:.6','m:256,220','w:.3','m:306,220','w:.5','m:363,220','w:.2','c:363,220','w:1'); sh('rootbox'); go('k:Return','w:.8')
def lp(kind=0,pos=(-150,120,-200),rgb_=(90,80,70),dist=800,radius=600,angle=None): lamp(pos,(20,30,40),kind,rgb_,dist,radius,angle=angle)
@scene
def lamp_colour(): lp(rgb_=(10,20,30))
@scene
def lamp_distance(): lp(dist=1234)
@scene
def lamp_radius(): lp(radius=321)
@scene
def lamp_angle(): lp(2,angle=45.7)
@scene
def lamp_moved(): lp(pos=(150,-120,200))
@scene
def lamp_two(): lp(); lp(1,(200,-100,0),(40,50,60))
@scene
def viewed_near(): plane(); tool('viewer'); coords(265,392,20,30,-2000)
@scene
def pasted(): plane(); tool("select"); key("c"); key("v"); sh("pasted-before")
if __name__=='__main__':
    for n in sys.argv[1:]: base(); S[n](); finish(n); print(n,'done',flush=True)
