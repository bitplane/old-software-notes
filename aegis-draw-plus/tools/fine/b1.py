from dp import *
def line(): tool(1); C(20, 20); D(100, 60)
def col(i):
    def f(): color(i); line(); color(0)
    return f
def pat(i):
    def f(): pattern(i); line(); pattern(0)
    return f
def wt(i):
    def f(): weight(i); line(); weight(2)
    return f
def lay(c, r):
    def f():
        if r: M(320, 248, wait=2); at(299 + 16 * c, round(158 + 21.5 * r), 1, .5); at(327, 386, 1, 2)
        M(570, 61, wait=2); at(299 + 16 * c, round(158 + 21.5 * r), 1, .5); at(327, 386, 1, 2); line()
        def back():
            M(570, 61, wait=2); at(299, 158, 1, .5); at(327, 386, 1, 2)
        return back
    return f
D_ = {"line-green": col(4), "line-yellow": col(11), "line-colour-15": col(15),
      **{f"line-pattern-{i}": pat(i) for i in range(1, 9)},
      "line-weight-0": wt(0), "line-weight-1": wt(1), "line-weight-3": wt(3),
      "line-layer-b0": lay(1, 0), "line-layer-a1": lay(0, 1), "line-layer-y9": lay(24, 9)}
