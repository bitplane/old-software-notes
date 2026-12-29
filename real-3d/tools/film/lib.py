from cam import *
ic=dict(tri=(774,462),rect=(808,462),circ=(841,462),prism=(875,462),cube=(909,462),pyr=(774,496),sph=(808,496),cone=(841,496),cyl=(875,496),lamp=(808,530),lathe=(774,565))
# model units to screen positions in the three views
def F(x,y): return 302+x*1.333+1, 235-y*1.333+0
def S(z,y): return 728+z*1.333+1, 235-y*1.333+0
def T(x,z): return 302+x*1.333+1, 563+z*1.333+0
COL=dict(blue=(437,92),pale=(470,92),navy=(504,92),deep=(538,92),yellow=(437,119),orange=(470,119),red=(504,119),white=(538,119))
def R(i): return 572,447+24*i
class R3(Cam):
    def I(s,n,**k): s.click(*ic[n],**k)
    def color(s,n): s.menu((449,57),(449,75),COL[n])
    def at(s,v): s.click(*v)
