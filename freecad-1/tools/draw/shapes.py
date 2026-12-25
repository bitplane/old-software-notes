from mk import *
def base(): fresh(); new(); part(); rect(.5,.25,1.25,.75); extrude(0,.4)
def a(): base(); density(0,7850); save("DENSITY")
def b(): base(); velocity((.7,.8),(1,2,3),(10,20,30)); save("VELOCITY")
def c(): base(); partpos((.7,.8),(1,2,3),(10,20,30)); shot("sh3"); save("MOVED")
def e(): base(); amarker(XY,(.25,.75,0),(0,0,30)); fmarker((.7,.8),(.5,.25),(1.125,.125,0),(90,0,0)); shot("sh4"); save("MARKERS")
def f(): base(); fm("Dynamic/Gravity","w:.6"); print(fm("dlg")); fm("k:Tab","k:Tab","k:Tab","w:.2","shot:sh5","t:1.5d","k:Tab","t:-2.5d","k:Tab","t:3.5d","k:Tab","w:.2","shot:sh6"); ok(); save("GRAVITY")
each(a,b,c,e,f)
