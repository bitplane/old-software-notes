from drv import *
def text(s, x=0, y=0, h=25):
    if h: height(h)
    textbox(s); paste(x, y)
def turned(s, a):
    def f():
        height(25); textbox(s); menu("c","t","r"); field("Orientation", a); paste(0,0)
    return f
def clipscaled(s, k):
    def f():
        height(25); textbox(s); menu("c","t","s"); field("Scale", k); paste(0,0)
    return f
def poly(n, size, flat=False):
    def f():
        menu("d","o"); wait("olygon"); time.sleep(.2); grab("poly"); key("End","shift+Home"); typ(n); key("Tab","End","shift+Home"); typ(size)
        if flat: click(*FLAT)
        key("Return"); main(); paste(0,0)
    return f
J = {
 "text-base": lambda: text("Shelf"), "text-other-word": lambda: text("Plate"), "text-moved": lambda: text("Shelf", 50, 30),
 "text-height-10": lambda: text("Shelf", h=10), "text-height-100": lambda: text("Shelf", h=100), "text-height-2.5": lambda: text("Shelf", h=2.5),
 "text-45deg": turned("Shelf", 45), "text-90deg": turned("Shelf", 90), "text-180deg": turned("Shelf", 180), "text-minus-30deg": turned("Shelf", -30), "text-scaled-2": clipscaled("Shelf", 2),
 "text-one-letter": lambda: text("A"), "text-spaces": lambda: text("  two  spaces  "),
 "text-symbols": lambda: text("!\"#$%&'()*+,-./:;<=>?@[\\]^_`{|}~"), "text-digits": lambda: text("0123456789"),
 "text-accents": lambda: text("äöüß éèç ñ ø å °±²½"), "text-euro": lambda: text("€ 5 – “ab”"),
 "text-long": lambda: text("The quick brown fox jumps over the lazy dog. "*5+"END", h=5),
 "text-two": lambda: (text("Shelf"), text("Plate", 0, 60, None)),
 "polygon-3": poly(3,100), "polygon-5": poly(5,100), "polygon-12": poly(12,100),
}
if __name__ == "__main__": run(J)
