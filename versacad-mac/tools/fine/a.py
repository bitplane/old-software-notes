from vc import *
@doc
def empty(): pass
@doc
def line_base(): base()
@doc
def line_reversed(): line(B,A)
@doc
def line_level2(): withattr(level=2)
@doc
def line_pen3(): withattr(pen=3)
@doc
def line_colour35(): withattr(colour=35)
@doc
def line_density3(): withattr(density=3)
@doc
def line_width3(): withattr(width=3)
@doc
def line_type2(): withattr(type=2)
@doc
def line_type5(): withattr(type=5)
@doc
def line_ztop20(): withattr(ztop=20)
@doc
def line_zbottom5(): withattr(ztop=20,zbot=5)
@doc
def line_name_wand(): withattr(name="wand")
@doc
def line_arrow(): withattr(arrow=1)
@doc
def line_marker(): withattr(marker=1)
@doc
def line_template(): withattr(template=1)
@doc
def line_fraction(): line((40.125,100.3333),(139.875,159.6667))
@doc
def line_negative(): line((-40,-100),(-140,-160))
@doc
def line_large(): line((12000,9000),(98000,54000))
@doc
def line_tiny(): line((40,100),(40.001,100.0005))
@doc
def rectangle(): draw("b",A,B)
@doc
def circle(): draw("c",(90,130),(120,130))
if "SETUP" in sys.argv:
    click(196,224,.8); click(324,224,.6); shot("h0"); click(185,290,1); cmd("q",4); launch(); shot("h1"); sys.argv.remove("SETUP")
run()
