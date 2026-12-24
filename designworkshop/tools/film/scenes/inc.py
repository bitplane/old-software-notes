# names used by all scenes. Sizes are in inches here and typed as feet and inches
def fi(v): s='-' if v<0 else ''; v=abs(v); a,b=divmod(v,12); return f"{s}{int(a)}'{b:g}\""
def ft(p): return [v/12 for v in p]
def P3(p): return px(*ft(p))
def tool(x_,y_,after=.3): click(x_,y_,after=after)
ARROW,BLOCK,OPEN,EYE,LOOK=(22,108),(27,202),(22,237),(22,353),(49,353)
def B(p,s,m=None,gap=.05,keep=False):
    """a block with typed corner and typed size"""
    tool(*BLOCK); a,b=P3(p); move(a,b)
    key('x',after=.2); nums([fi(v) for v in p],gap); key('Return',after=.3)
    if m: mark(m)
    x('mousedown 1'); time.sleep(.2); move(*P3((p[0]+min(s[0],12)/2,p[1]+min(s[1],12)/2,p[2])),.15); move(*P3((p[0]+min(s[0],36),p[1]+min(s[1],36),p[2])),.2); time.sleep(.1)
    key('e',after=.2); nums([fi(v) for v in s],gap); key('Return',after=.3); x('mouseup 1'); time.sleep(.35)
    if not keep: tool(*BLOCK,after=.2)
def none(): click(700,725,after=.3)
def lift(p,h,after=.35,mk=None,at=None):
    """hold Alt and drag the handle at p up by h"""
    a=at or P3(p); b=P3((p[0],p[1],p[2]+h)); move(*a); wait(.15); key('space',after=.6)
    if mk: mark(mk)
    x('keydown alt'); time.sleep(.2); x('mousedown 1'); time.sleep(.25); move((a[0]+b[0])/2,(a[1]+b[1])/2,.35); move(*b,.35); time.sleep(.3); x('mouseup 1'); time.sleep(.15); x('keyup alt'); time.sleep(after)
def row(n,e,s,v,mk=None):
    key('ctrl+shift+d',after=.9)
    if mk: mark(mk)
    nums([n,fi(e),fi(s),fi(v)]); wait(.25); key('Return',after=.8)
def pick(p,after=.6): click(*P3(p),after=after)
def eye(p): tool(*EYE); move(420,460); key('x',after=.2); nums([fi(v) for v in p]); key('Return',after=.9)
def look(p): tool(*LOOK); move(420,460); key('x',after=.2); nums([fi(v) for v in p]); key('Return',after=.9)
def save(n): key('ctrl+shift+s',after=1.3); key('Home','shift+End'); typ(n); wait(.2); key('Return',after=1.5)
def phase(y): click(875,y,after=.4)
cam('main')
import math
SOUTH,EAST,PLAN,ROT=(49,295),(49,313),(49,277),(22,277)
def turn(q,n,plane=SOUTH,tag=None,mk=None):
    """turn what is selected, half a degree for each pixel sideways. q is a point on it. SOUTH: a minus lifts the east end"""
    tool(*plane,after=.45); tool(*ROT,after=.45); a,b=P3(q); move(a,b); wait(.2)
    if mk: mark(mk)
    x('mousedown 1'); time.sleep(.25); move(a+n,b,max(.6,abs(n)/60)); time.sleep(.35)
    if tag: shot(tag)
    x('mouseup 1'); wait(.45); tool(*PLAN,after=.3)
def cut(p,q,first):
    """an opening dragged on a face from p to q, with a small first step"""
    tool(*OPEN); move(*P3(p)); wait(.15); x('mousedown 1'); time.sleep(.2); move(*P3([a+b for a,b in zip(p,first)]),.25); move(*P3(q),.7); time.sleep(.35)
IX,IY,IZ,IA,IE,IN_,IV,INM=107,121,134,147,172,185,198,227
def info(y,s): drag(1012,y,936,y); typ(s); wait(.2); key('Return',after=.8)      # type over a number in Object Info
def hide(*rows):
    for y in rows: click(915,y,after=.3)
    click(990,527,after=.9)
def main(): tool(*ARROW); eye((168,192,120)); tool(*ARROW); look((72,36,66)); tool(*ARROW)
def seat(): tool(*ARROW); eye((48,42,96)); tool(*ARROW); tool(*LOOK); move(420,300); key('x',after=.2); nums([fi(v) for v in (48,600,96)]); key('Return',after=.9); tool(*ARROW)
def mat(k,n,m=None):
    """a material from the list in Object Info: a letter, then so many times Down"""
    click(990,270,after=.5); key(k,after=.3); key(*['Down']*n,after=.09)
    if m: mark(m)
    wait(.3); key('Return',after=.6)
