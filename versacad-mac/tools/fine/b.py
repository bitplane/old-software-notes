from vc import *
def lineopt(cont): tool("l",(258,109) if cont else (258,91))
@doc
def polyline_open():
    lineopt(1); pts((40,100),(80,160),(120,100),(150,140))
@doc
def polyline_closed():
    lineopt(1); pts((40,100),(80,160),(120,100),(40,100)); lineopt(0)
@doc
def rectangle_reversed(): draw("b",B,A)
@doc
def polygon3():
    opt("p",1.2); t(3); key("Return",.8); pts((90,130),(90,160))
@doc
def polygon6():
    opt("p",1.2); t(6); key("Return",.8); pts((90,130),(90,160))
@doc
def polygon6_inscribed():
    opt("p",1.2); t(6); click(305,135,.3); shot("opt_p"); key("Return",.8); pts((90,130),(90,160)); opt("p",1.2); click(145,135,.3); key("Return",.8)
@doc
def circle_diameter():
    tool("c",(148,111)); pts((60,130),(120,130)); tool("c",(148,86))
@doc
def ellipse(): draw("j",(90,120),(90,140),(130,130))
@doc
def ellipse_30deg(): draw("j",(95,121.3397),(85,138.6603),(124.6410,150))
@doc
def ellipse_centre():
    tool("j",(253,103)); pts((90,130),(90,140),(130,130)); tool("j",(253,86))
@doc
def arc_3pt(): draw("a",(120,130),(90,160),(60,130))
@doc
def arc_ccw():
    tool("a",(158,111),(372,110)); pts((90,130),(120,130),(90,160))
@doc
def arc_cw():
    tool("a",(158,111),(372,87)); pts((90,130),(120,130),(90,160))
@doc
def arc_across0():
    tool("a",(158,111),(372,110)); pts((90,130),(90,100),(90,160)); tool("a",(159,86),(372,87))
@doc
def bezier_1control(): draw("s",(40,100),(140,100),(90,160))
@doc
def bezier_2control():
    tool("s",(204,166)); pts((40,100),(140,100),(60,160),(120,60)); tool("s",(204,150))
@doc
def spline():
    tool("s",(307,85)); pts((40,100),(70,150),(100,110),(140,160)); tool("s",(182,85))
@doc
def points3(): draw("w",(40,100),(90,130),(140,160))
@doc
def point_marker():
    attrs(marker=1); draw("w",(90,130)); unattr(marker=1)
@doc
def point_arrow():
    attrs(arrow=1); draw("w",(90,130)); unattr(arrow=1)
def mopt(w,n):
    opt("m",1.5); t(w); key("Tab",.2); t(n); shot("opt_m"); key("Return",1.2)
@doc
def multiline2_10mm(): mopt(10,2); pts(A,B); click(95,46,.6)
@doc
def multiline4_5mm(): mopt(5,4); pts(A,B); click(95,46,.6); shot("opt_m3")
if __name__=="__main__": run()
