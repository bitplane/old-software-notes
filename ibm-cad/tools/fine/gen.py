# macro word helpers
def P(x,y): return '" %s %s " XY-INPUT'%(x,y)
def N(v): return '" %s " NUMBER-INPUT'%v
def T(s): return '" %s " TEXT-INPUT'%s
def S(n): return '%d >RELATIVE-SHAPE ?SHAPE-PICK'%n
def MK(a,b): return '%d %d >RELATIVE-MARKER ?MARKER-PICK'%(a,b)
NEW=['Files','New_Drawing','YES','Color','Lines','White','Draw','Shape']
def line(*pts):   # first absolute, then absolute converted to offsets
    out=['Line',P(*pts[0])]
    for a,b in zip(pts,pts[1:]): out.append(P(r(b[0]-a[0]),r(b[1]-a[1])))
    return out
def box(x0,y0,x1,y1): return ['Box',P(x0,y0),P(r(x1-x0),r(y1-y0))]
def circle(x,y,rad): return ['Arcs',P(x,y),P(rad,0)]
def r(v): return round(v,9)
