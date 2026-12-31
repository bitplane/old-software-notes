from vc import *
def rect(): draw("b",(40,100),(100,130))
def pick(*p): click(*scr(*p),after=1); click(287,55,1)
def hatch(kind,*vals,holes=()):
    menu(275,330,219,.5,1.3); shot("j0"); click(287,71,1.3); shot("j1"); pick(70,100)
    for q in holes: pick(*q)
    shot("j2"); click(287,87,1.2); click(287,87,1.2); shot("j3")
    click(*(kind),after=1.6); shot("j4")
    for v in vals:
        if isinstance(v,tuple): click(*v,after=.4)
        else:
            if v is not None: t(v)
            key("Tab",.25)
    shot("j5"); key("Return",2.5); shot("j6"); click(257,33,.6); click(257,33,.8)
LINES=(351,55)
@doc
def hatch_lines(): rect(); hatch(LINES,3,0,45,1)
@doc
def hatch_lines_30deg(): rect(); hatch(LINES,3,0,30,1)
@doc
def hatch_lines_5mm(): rect(); hatch(LINES,5,0,45,1)
@doc
def hatch_lines_offset1(): rect(); hatch(LINES,3,1,45,1)
@doc
def hatch_lines_number2(): rect(); hatch(LINES,3,0,45,2)
@doc
def hatch_hole(): rect(); draw("c",(70,115),(80,115)); hatch(LINES,3,0,45,1,holes=[(70,125)])
@doc
def hatch_pattern_sand(): rect(); hatch((351,71),(240,79),5,0,1)
@doc
def hatch_pattern_brick(): rect(); hatch((351,71),(240,127),5,0,1)
@doc
def hatch_pattern_brick_30deg(): rect(); hatch((351,71),(240,127),5,30,1)
@doc
def hatch_pattern_concrete(): rect(); hatch((351,71),(240,95),5,0,1)
if __name__=="__main__": run()
