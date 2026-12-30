"""The drawing, in scenes. scenes.py NAME... runs them in the running session; each ends with a memory snapshot."""
import sys, dfx
from dfx import *
F5 = .4437
R, Bb, Fh = (-20, -7), (-2, -7), (22, -7)
def full(): SC[:] = [F5, 140.23, 79.55]

def setup():
    full(); cue("tour"); M("Draw"); M("Draw", "Shape"); M("Draw", "ArcCir"); M("Draw", "Line")
    cue("scale"); goto(46, 132); goto(236, 132); goto(140, 80); M("Params", "Scale"); press(1); typ("1\n"); typ("5\n")
    cue("lock"); M("Params", "Grids", "Lock"); typ("0.5\n")
    M("Params", "Grids", "Hilite"); typ("5\n"); shot("s2")
def spokes():
    full(); cue("spokes"); M("Draw", "Line", "Single")
    x, y = R
    for a, b in ((11.5, 0), (8, 8), (0, 11.5), (-8, 8)):
        P(x - a, y - b, 2); P(x + a, y + b, 1)
        if a == 11.5: cue("spokes2")
    shot("p1"); cancel()
    cue("rotate"); M("Copy", "Rotate"); shot("p2"); P(*R); typ("0\n"); typ("22.5\n"); shot("p3"); scope("All"); shot("p4"); press(1, "Copy"); shot("p5")
def rims():
    full(); cue("tire"); circle(13, R); shot("r1")
    cue("rim"); M("Draw", "ArcCir", "Offset"); press(2, "Setoff"); shot("r2"); typ("1.5\n")
    P(R[0] + 9, R[1] + 9.5); shot("r3"); shot("r4"); press(1, "Accept"); cancel(); shot("r5")
    cue("hub"); circle(1, R)
    cue("copywheel"); M("Copy", "Move"); P(*R); P(*Fh); scope("All"); shot("r6"); press(1, "Copy"); shot("r7")
def frame():
    full(); cue("double"); M("Draw", "Line", "Double"); shot("f1"); typ("1\n"); shot("f2"); press(3, "Okay"); shot("f3")
    S, H = (-6.5, 8), (15, 6)
    cue("tubes"); P(*S, 2)
    for q in (R, Bb, S, H, Bb): P(*q)
    shot("f4"); cancel(); shot("f5")
def bars():
    full(); cue("fork"); M("Draw", "Line", "Double"); press(3, "Okay"); press(3, "Okay")
    P(*Fh, 2)
    for q in ((15.5, 5), (13, 13.5), (8, 13.5)): P(*q)
    P(-6.5, 8, 2); P(-7.5, 11.5); P(*Bb, 2); P(1.5, -12.5); P(-0.5, -13, 2); P(3.5, -13); shot("g1"); cancel()
    cue("saddle"); M("Draw", "Shape", "Ellipse"); P(-12, 12); P(-3, 12); P(-7.5, 13); shot("g3"); press(2, "Filled"); shot("g4"); cancel()
def basket():
    full(); cue("basket"); M("Draw", "Shape", "Box"); P(18, 7); P(32, 16); press(1, "Open"); cancel()
    cue("hatch"); M("Group", "Region"); P(17.5, 6.5); P(33, 17); press(1, "All"); cancel(); shot("h2")
    cue("pattern"); M("Draw", "Hatch", "Pattrn"); row(11, "Square grid"); shot("h4")
    M("Draw", "Hatch", "Build"); settle(60); shot("h5"); press(1, "Accept"); shot("h6"); M("Group", "Clear"); shot("h7")
def zoom():
    full(); cue("layer"); goto(16, 33, "Layer"); press(1, "Layer"); row(0, "0-15"); row(1, "1"); shot("z3")
    cue("zoom"); M("Display", "Zoom"); goto(140, 80); P(-10.5, -6.5); P(7.5, 4); shot("z7")
def near(): SC[:] = [.2467, 183.4, 53.6]
def tan2(a, b):
    M("Draw", "Line", "Tanto")
    for q, r in zip(a, b): P(*q); P(*r); press(1, "Accept")
    cancel()
def chain():
    near(); cue("sprockets"); circle(3.5, Bb); circle(1.5, R)
    cue("chain"); tan2(((-2, -3.5), (-2, -10.5)), ((-20, -5.5), (-20, -8.5))); shot("k1")
def guard():
    near(); cue("clear"); M("Draw", "ArcCir", "Offset"); press(2, "Setoff"); typ("1\n")
    P(.6, -4.4); shot("k2"); press(1, "Accept"); P(-21.2, -5.8); shot("k3"); press(1, "Accept"); cancel()
    cue("outline"); tan2(((-2, -2.5), (-2, -11.5)), ((-20, -4.5), (-20, -9.5))); shot("k4")
def mask():
    near(); cue("mask"); M("Mask", "Layer"); row(0, "0-15"); row(0, "0"); shot("k5"); press(1, "Mask"); shot("k6"); M("Display", "Redraw"); shot("k7")
def side(sy, w): goto(16, round(sy / 2.5), w); press(1, w)
def ends():
    near(); cue("ends"); M("Draw", "ArcCir", "Cen2pt"); shot("l1"); P(*Bb); shot("l2"); goto(16, 49); shot("l3"); press(1, "Endpt"); shot("l4")
    P(-8, -10.76); shot("l5"); P(-8, -3.24); shot("l6"); press(1, "Accept"); shot("l7")
    side(113, "Gridpt"); P(*R); side(123, "Endpt"); P(-19.5, -4.7); P(-19.5, -9.3); shot("l8"); press(1, "Accept"); cancel(); shot("l9")
def rub():
    near(); cue("erase"); M("Erase"); menu(250, 16, "Item"); shot("l10"); P(-6.5, -7); P(-17.5, -7); shot("l11"); cancel(); M("Display", "Redraw"); shot("l12")
def dims():
    near(); cue("dimsize"); M("Params", "Dimens", "Txtsize"); shot("m1"); typ("0.3\n")
    cue("length"); M("Draw", "Dimen", "Horiz"); side(113, "Gridpt"); P(-22.5, -7); shot("m3"); P(2.5, -7); shot("m4"); P(-10, -17.5); shot("m5"); typ("\n"); shot("m6"); typ("\n"); settle(60); shot("m7"); press(1, "Accept"); cancel(); shot("m8")
    cue("height"); M("Draw", "Dimen", "Vert"); P(-2, -11.5); P(-2, -2.5); P(5.5, -7); shot("m9"); typ("\n"); typ("\n"); settle(60); press(1, "Accept"); cancel(); shot("m10")
def title():
    near(); cue("title"); M("Draw", "Note", "Height"); typ("0.5\n"); M("Draw", "Note", "Enter"); shot("n1"); typ("CHAIN GUARD\n"); shot("n2"); typ("\n"); shot("n3")
    P(-20, -22.5); shot("n4"); press(1, "Okay"); shot("n5"); typ("\n"); shot("n6")
def unmask():
    near(); cue("unmask"); M("Mask", "Clear"); shot("u1"); M("Display", "Redraw"); shot("u2")
    cue("whole"); M("Display", "Reset"); full(); settle(60); shot("u3")
def save():
    cue("save"); ROW["File"] = dict(Drawing=72); M("File", "Drawing"); OPEN[1] = "Drawing"; menu(138, 26, "Save"); shot("v2"); press(1, "Yes"); shot("v3")
    clear(14); typ("GUARD\n"); settle(80); shot("v4")
def load():
    cue("load"); ROW["File"] = dict(Drawing=72); M("File", "Drawing"); OPEN[1] = "Drawing"; menu(82, 26, "Load"); shot("w1"); typ("\n"); shot("w2"); row(0, "GUARD.DWG"); settle(200); shot("w3")
SC_ = dict(setup=setup, spokes=spokes, rims=rims, frame=frame, bars=bars, basket=basket, zoom=zoom, chain=chain, guard=guard, mask=mask, ends=ends, rub=rub, dims=dims, title=title, unmask=unmask, save=save, load=load)
if __name__ == "__main__":
    for n in sys.argv[1:]:
        dfx.frames.clear(); dfx.events.clear(); dfx._last = None; t = time.time()
        ev("begin", n)
        try: SC_[n]()
        finally: shot("end-" + n)
        dump(n); savestate(n); print(n, round(time.time() - t), "s", len(dfx.frames), "pictures", raw())
