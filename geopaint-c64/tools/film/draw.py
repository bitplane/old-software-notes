# geoPaint hand: tool, menu and page coordinates (C64 screen pixels). exec'd in the server.
T=dict(move=(20,23),box=(36,23),fill=(20,39),spray=(36,39),ruler=(20,55),line=(36,55),brush=(20,71),pencil=(36,71),
 eraser=(20,87),text=(36,87),rect=(20,103),frect=(36,103),ell=(20,119),fell=(36,119),color=(28,135),undo=(28,151),pattern=(28,178))
MX=dict(geos=18,file=42,edit=64,options=95,fonts=128)
def P(x,y): return (45+x,13+y)   # the drawing point sits 7 right, 2 below the pointer
def tool(n,gap=14): v.click(*T[n]); v.tick(gap)
def two(a,b,gap=14): v.click(*P(*a),gap=8); v.tick(30); v.move(*P(*b)); v.tick(30); v.press(5,gap)
def lines(pts):
    for a,b in zip(pts,pts[1:]): two(a,b,6)
def menu(name,wait=40):   # GEOS moves the pointer into the menu itself: let go of it
    v.move(MX[name],6); v.tick(12); v.pos=None; v.button(True); v.tick(4)
    for i in range(3): time.sleep(.012); v.tick()
    v.button(False); v.tick(wait)
def item(x,y,wait=60):   # go down inside the open menu, then click
    v.pos=v.xy(); v.click(x,y,speed=110,bow=0) if False else (v.move(x,y,speed=110,bow=0), v.tick(12), v.press()); v.pos=None; v.tick(wait)
def paint(i,gap=20): v.click(180+8*i,171); v.tick(gap)
def canvas(i,gap=20): v.click(180+8*i,187); v.tick(gap)
def pat(i): tool('pattern',30); v.click(57+16*(i%16),166+16*(i//16)); v.tick(20)
