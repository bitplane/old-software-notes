from dp import *
def font(w, h):
    M(460, 300, wait=2); field(195, 256, str(w)); field(385, 256, str(h)); at(123, 328, 1, 2)
def text(s, p=(20, 40), keys=None):
    def f():
        tool(8); C(*p, wait=1.0)
        if keys: keys()
        else: typ(s)
        nap(.5); ret(2.0)
    return f
def sized(f, w=10, h=20):
    def g(): font(w, h); f(); font(5, 10)
    return g
def dead(dk, ch):
    x("keydown", 108); nap(.08); x("keydown", dk); nap(.08); x("keyup", dk); x("keyup", 108); nap(.08); typ(ch)
def accents():
    typ("Caf"); dead("f", "e"); typ(" gr"); dead("g", "u"); typ("n "); dead("h", "o"); typ(" "); dead("j", "n"); typ(" "); dead("k", "a"); typ(" ")
def dim(a, b):
    def f(): tool(9); C(*a, wait=1.0); D(*b, wait=2.0)
    return f
def units(n, f):
    def g():
        M(460, 193, 600, 196 + 26 * n); nap(6); f()
        return lambda: M(460, 193, 600, 196)
    return g
H = dim((20, 30), (100, 30))
D_ = {"text-base": text("ABC abc 123"), "text-size": sized(text("ABC abc 123")),
      "text-quote": text('say "hi" now'), "text-punct": text("a;b,c.d/e\\f [g] {h} -1 #"),
      "text-accent": text("", keys=accents), "text-long": text("The quick brown fox jumps over the lazy dog 0123456789 END", (10, 40)),
      "text-empty": text(""),
      "dim-horizontal": H, "dim-vertical": dim((30, 10), (30, 70)), "dim-diagonal": dim((20, 20), (100, 80)),
      "dim-reversed": dim((100, 30), (20, 30)), "dim-size": sized(H),
      "dim-units-decimal": units(1, H), "dim-units-feet": units(2, H)}
