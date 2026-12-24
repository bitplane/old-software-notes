"""plain.py - makes our plain test drawings in IntroCAD: python3 plain.py NAME ... (or all). Each is saved as .cad and exported, plotted and printed"""
import sys,os
from icad import *
def empty(h): pass
def lines(h):
    h.tool('line'); h.line((1,1),(4,1)); h.line((1,1.5),(1,4)); h.line((2,2),(4,4)); h.line((5,1),(6,3),(7,1),(8,3)); h.line((5,4),(8,4),(6.5,6),(5,4)); h.line((1,5),(1.5,6),(2.5,6),(3,5),(2.5,4.5),(1.5,4.5),(1,5))
def boxes(h):
    h.tool('box'); h.two((1,1),(3,2)); h.two((4,4),(6,1)); h.two((9,3),(7,1)); h.two((1,6),(1.5,3)); h.two((3,5),(5,7)); h.two((3.5,5.5),(4.5,6.5))
def circles(h):
    h.tool('circle'); h.two((2,2),(3,2)); h.two((2,2),(2,2.5)); h.two((6,3),(8,3)); h.two((6,3),(7.5,4.5)); h.two((3,6),(3.5,6))
def arcs(h):
    h.tool('arc')
    for a in ((2,2),(3,2),(2,3)),((5,2),(6,2),(4,2)),((8,2),(9,2),(8,1)),((2,5),(3,5),(3,6)),((5,5),(5,6),(4,5)),((8,5),(8,4),(9,5)): h.c(*a[0]); h.c(*a[1]); h.c(*a[2])
def freehand(h):
    h.tool('free'); f=lambda pts,pace: h.path([h.px(*p) for p in pts],pace=pace)
    f([(1,1),(2,3),(3,1),(4,3)],1); f([(1+t*.02,5+math.sin(t/16)) for t in range(300)],1)
def text(h):
    h.text(1,7,'ABCDEFGHIJKLMNOPQRSTUVWXYZ'); h.text(1,6.5,'abcdefghijklmnopqrstuvwxyz'); h.text(1,6,'0123456789 +-*/=.,;:!?'); h.text(1,5.5,'"#$%&()<>@[]_'); h.text(1,5,'two'); h.key('Return'); h.type('lines')
    h.tool('textsize'); h.two((6,1),(6.5,2)); h.text(1,3,'Size 1'); h.tool('textsize'); h.two((6,1),(7,1.5)); h.text(1,2,'Wide')
def colours(h):
    for i in range(16): h.color(i); h.tool('line'); h.line((1+(i%8)*1,1 if i<8 else 4),(1+(i%8)*1,3 if i<8 else 6))
def linetypes(h):
    for i in range(7): h.ltype(i); h.tool('line'); h.line((1,1+i*.5),(4,1+i*.5)); h.tool('box'); h.two((5+(i%4)*1,1 if i<4 else 2),(5.5+(i%4)*1,1.5 if i<4 else 3))
    h.ltype(7)
    for i in range(7): h.ltype(i); h.tool('line'); h.line((1,4.5+i*.5),(4,4.5+i*.5))
    h.ltype(3); h.tool('circle'); h.two((7,6),(8,6))
def groups(h):
    h.tool('box'); h.two((1,1),(2,2)); h.two((3,1),(4,2)); h.two((5,1),(6,2)); h.two((1,4),(2,5)); h.two((3,4),(4,5)); h.two((7,4),(8,5)); h.tool('circle'); h.two((3.5,4.5),(4,4.5)); h.tool('box'); h.two((5,4),(6,5))
    h.group((.5,.5),(4.5,2.5)); h.group((2.5,3.5),(6.5,5.5)); h.group((.5,3.5),(6.5,5.5))
def ungrouped(h):
    h.tool('box'); h.two((1,1),(2,2)); h.two((3,1),(4,2)); h.two((5,1),(6,2)); h.group((.5,.5),(6.5,2.5)); h.menu('part',4); h.pick(3,1)
def parts(h):
    h.tool('box'); h.two((1,1),(2,2)); h.tool('circle'); h.two((3,1.5),(3.5,1.5)); h.tool('line'); h.line((2,1.5),(2.5,1.5)); h.group((.5,.5),(4,2.5))
    h.menu('part',1); h.pick(2,1.5); time.sleep(1); h.fileok('dumbbell.prt')
    for p in (8,1),(8,4): h.menu('part',0); h.fileok('dumbbell.prt'); h.c(*p); time.sleep(.3)
def edited(h):
    h.tool('box'); [h.two((x,1),(x+1,2)) for x in (1,3,5,7)]; [h.two((x,4),(x+1,4.5)) for x in (1,3,5,7)]
    h.edit('move'); h.pick(1,1); h.c(1,2.5); h.tool('clone'); h.pick(3,1); h.c(3,2.5)
    h.edit('erase'); h.pick(5,1); h.edit('point'); h.pick(8,2); h.c(9,3)
    h.edit('rotate',1); h.pick(1,4); h.edit('rotate',0); h.pick(3,4); h.c(4.5,5.25,1,False)
    h.edit('size',0); h.c(5,4,1,False); time.sleep(.2); h.click_(); time.sleep(.2); h.c(5,4,1,False); time.sleep(.2); h.c(4.5,3,1,False)
    h.edit('size',1); h.c(8,4.5,1,False); time.sleep(.2); h.click_(); time.sleep(.2); h.c(8,4.5,1,False); time.sleep(.2); h.c(9,5.5,1,False)
def grids(h):
    h.grid(2); h.tool('line'); h.line((1,1),(3,2),(3,4),(1,3),(1,1)); h.grid(3); h.tool('line'); h.line((5,1),(6,3),(8,3),(7,1),(5,1))
def arclong(h):
    """arcs of 270 and 330 degrees: the arc follows the pointer round"""
    h.tool('arc')
    for x,sg,end in (3,1,270),(7,-1,300):
        h.c(x,4); h.c(x+2,4)
        for a in range(20,end,20): h.goto(*h.px(x+2*math.cos(math.radians(a*sg)),4+2*math.sin(math.radians(a*sg)))); time.sleep(.12)
        h.c(*((3,2) if sg==1 else (8,5.5)))
def far(h):
    for _ in range(4): h.menu('options',8,1)
    time.sleep(.5); h.view(); h.menu('options',2); h.c(1,1,1,False); h.c(5,5,1,False); time.sleep(.8); h.view(); h.tool('line'); h.line((-3,-2),(2,2),(8,3)); h.tool('box'); h.two((-3,1),(-1,3))
def snapped(h):
    """boxes drawn off the grid; then the middle one snapped to it naively, the lower one without distortion; last a line snapped to a drawing"""
    h.menu('options',7,0); h.tool('box'); P=[h.px(*q) for q in ((1.2,1.2),(2.8,2.1),(1.2,3.2),(2.8,4.1),(1.2,5.2),(2.8,6.1),(5,5))]
    for i in (0,2,4): h.click(*P[i]); h.click(*P[i+1])
    h.menu('options',7,0); h.edit('snap',1); h.pick(1.5,1.2); h.edit('snap',0); h.pick(1.5,3.2)
    h.menu('options',7,0); h.menu('options',7,1); h.tool('line'); a=h.px(2.85,2.55); b=h.px(5,5); h.click(*h.px(2.85,6.15)); h.click(*b); h.dclick(*h.px(2.95,3.95))
if __name__=='__main__':
    A=['empty','lines','boxes','circles','arcs','freehand','text','colours','linetypes','groups','ungrouped','parts','edited','grids','far','snapped','arclong']; args=sys.argv[1:]; only='-o' in args; args=[a for a in args if a!='-o']
    awake(1); h=Icad(speed=3); S=D+'/shots/'
    try:
        for n in (A if args==['all'] else args):
            t=time.time(); h.fresh()
            try:
                globals()[n](h); time.sleep(.4); grab().crop((OX,OY,OX+640,OY+400)).save(S+'plain-'+n+'.png')
                if not only: h.rclick(320,250); h.saveas(n+'.cad'); h.adraw(n+'.adraw'); h.plot(n+'.hpgl'); h.prnt(n+'.prn'); grab().save(S+'after-'+n+'.png')
                print(n,'ok',round(time.time()-t))
            except (Problem,AssertionError) as e: grab().save(S+'plain-'+n+'.png'); print(n,'PROBLEM',repr(e)[:200])
    finally: h.close(); awake(0)
