from dp import *
from b4 import E, box
def moved(x=None, y=None, w=None, h=None):
    def f():
        tool(1); C(20, 20); D(80, 60, wait=2)
        E(302); box((10, 10), (100, 70))
        if x is not None: field(182, 232, x)
        if y is not None: field(373, 232, y)
        if w is not None: field(182, 259, w)
        if h is not None: field(373, 259, h)
        at(125, 330, 1, 6)
    return f
def bigsheet():
    M(460, 273, wait=3); field(185, 232, "-1000"); field(384, 232, "-500"); field(194, 258, "100000"); field(384, 258, "60000"); field(194, 286, "48")
    at(124, 332, 1, 8)
def layers(hide):
    def f():
        tool(1); C(20, 20); D(80, 20, wait=1.5)
        M(570, 61, wait=2.5); at(315, 158, 1, .8); at(327, 386, 1, 3)
        tool(1); C(20, 50); D(80, 50, wait=1.5)
        M(570, 61, wait=2.5); at(299, 158, 1, .8); at(327, 386, 1, 3)
        if hide:
            M(320, 248, wait=2.5); at(315, 158, 1, .8); at(327, 386, 1, 4)
            def back():
                M(320, 248, wait=2.5); at(315, 158, 1, .8); at(327, 386, 1, 4)
            return back
    return f
D_ = {"num-negative": moved("-500", "-250"), "num-far": moved("1000000", "-2000000"), "num-huge": moved("123456789", "10"),
      "num-fraction": moved("12.3456789", "9.87654321"), "num-tiny": moved(w="0.09", h="0.06"),
      "format-big-sheet": bigsheet, "layers-two": layers(False), "layers-two-b0-hidden": layers(True)}
def million():
    M(460, 273, wait=3); field(194, 258, "1000000"); field(384, 258, "2000000"); at(124, 332, 1, 8)
D_["format-million"] = million
