# helpers to drive DRAW 2000 in FS-UAE on :474 (run in the box, python3 -B -I)
import os, subprocess, time
os.environ["DISPLAY"] = ":474"
J = os.path.expanduser("~/work/aegis-draw-2000")
SYS = J + "/amiga/sys"; DR = SYS + "/Drawings"; SH = J + "/amiga/shots"
nap = time.sleep
def x(*a): subprocess.run(["xdotool", *map(str, a)], check=True, timeout=30)
def mv(px, py): x("mousemove", px, py); nap(.12)
def at(px, py, n=1, wait=.3, b=1):
    mv(px, py)
    for i in range(n): x("mousedown", b); nap(.12); x("mouseup", b); nap(.15)
    nap(wait)
def sp(X, Y): return round(129 + 4.4 * X), round(517 - 4.03 * Y)
def C(X, Y, wait=.7): at(*sp(X, Y), 1, wait)
def DB(X, Y, wait=1.2): at(*sp(X, Y), 2, wait)
def M(tx, ty, sx=None, sy=None, wait=.9, mid=None):
    mv(tx, 49); x("mousedown", 3); nap(.35); mv(tx, ty); nap(.2)
    if sx is not None:
        mv(mid or (tx + 30), ty); mv(sx, ty); mv(sx, sy); nap(.2)
    x("mouseup", 3); nap(wait)
PUNCT = dict(zip(' `-=[]\\;\',./', 'space grave minus equal bracketleft bracketright backslash semicolon apostrophe comma period slash'.split()))
SHIFT = dict(zip('~!@#$%^&*()_+{}|:"<>?', '`1234567890-=[]\\;\',./'))
def key(k, shift=False, wait=.1):
    if shift: x("keydown", "Shift_L"); nap(.06)
    x("keydown", k); nap(.08); x("keyup", k)
    if shift: x("keyup", "Shift_L")
    nap(wait)
def typ(s):
    for c in s:
        sh = False
        if c in SHIFT: c, sh = SHIFT[c], True
        elif c.isupper(): sh = True
        key(PUNCT.get(c, c.lower()), sh, .03)
def amiga(k): x("keydown", "Super_R"); nap(.1); key(k); x("keyup", "Super_R"); nap(.2)
def clear(): amiga("x")
def ret(w=.6): key("Return", wait=w)
def shot(n): nap(.3); subprocess.run(["import", "-window", "root", f"{SH}/{n}.png"], check=True)
FK = [67, 68, 69, 70, 71, 72, 73, 74, 75, 76]
def tool(n): mv(500, 300); key(str(FK[n-1]), wait=.6)
def edit(n): mv(500, 300); key(str(FK[n-1]), True, .6); key("Shift_L", wait=.2)
def field(px, py, val, w=.2): at(px, py, 1, .2); clear(); typ(val); nap(w)
def num(s, w=1.0):
    mv(500, 300); key("Escape", wait=.8); field(500, 67, s, .1); ret(w)
LINE, RECT, POLY, FREE, ARC, CIRC, ELL, TEXT, DIM, PART = range(1, 11)
def draw(t, s): tool(t); num(s)
# menus
def pattern(i): M(520, 64, 660, round(61 + 6.7 * i))
def weight(i): M(520, 77, 640, [76, 82, 88, 95][i])
def fillpat(i): M(520, 90, 600 + 27 * (i % 4), 94 + 16 * (i // 4))
def units(i): M(520, 130, 648, 131 + 13 * i, mid=560)
def pref(y, on): M(650, y, 694, y if on else y + 13, mid=670)
def filled(on): pref(80, on)
def gridsnap(on): pref(106, on)
def datasnap(on): pref(119, on)
def smooth(on): pref(145, on)
def color(i): M(770, 69 + 21 * (i // 4) + (1 if i // 4 > 1 else 0), None, None) if False else M(770, 30, 730 + 43 * (i % 4), [69, 91, 112, 133][i // 4], mid=770)
def wait_file(p, tries=60, end=None):
    last = -1
    for i in range(tries):
        s = os.path.getsize(p) if os.path.exists(p) else -1
        if s > 0 and s == last and (end is None or open(p, "rb").read().rstrip().endswith(end)): return
        last = s; nap(.7)
    shot("fail"); raise SystemExit("no file " + p)
def reqname(name): field(600, 200, name); at(355, 258, 1, .8)
def save(name):
    M(120, 107, 240, 107); reqname(name); wait_file(DR + "/" + name, end=b"-1")
def plot(name):
    nap(1.5); M(120, 107, 240, 160, wait=2.2); at(378, 148, 1, 1.8); reqname(name + ".hpgl"); wait_file(SYS + "/" + name + ".hpgl")
def fresh(): M(120, 175, wait=1.2); at(127, 145, 1, 2.0)
def gridtoggle(): M(420, 94)
def color(i):
    mv(770, 49); x("mousedown", 3); nap(.4); mv(770, 69); mv(730 + 43 * (i % 4), [69, 91, 112, 133][i // 4]); nap(.3); x("mouseup", 3); nap(.6)
def cell(c, r): return round(327 + 16.1 * c), round(110 + 10.7 * r)
def layer(c, r): M(650, 66, wait=1.2); at(*cell(c, r), 1, .4); at(335, 225, 1, 1.0)
def fmt(X=None, Y=None, W=None, H=None, S=None):
    M(520, 170, wait=1.5)
    for v, (px, py) in zip((X, Y, W, H, S), [(217, 147), (408, 147), (213, 160), (408, 160), (225, 173)]):
        if v is not None: field(px, py, str(v)); ret(.5)
    shot("fmt"); at(155, 197, 1, 3)
def font(W, H):
    M(520, 183, wait=1.5); field(222, 160, str(W)); ret(.4); field(422, 160, str(H)); ret(.4); at(155, 196, 1, 1.2)
def text(X, Y, s): tool(TEXT); C(X, Y); typ(s); ret(1.5)
def partname(name="BOX"):   # Tools > Part, type the name, OK: the part is then on the pointer
    M(320, 187, wait=2); at(325, 113, 1, .8); shot("stock"); at(355, 222, 1, 1.0)
def box(x0, y0, x1, y1, wait=2.5): C(x0, y0, .8); DB(x1, y1, wait)
def group(name, x0, y0, x1, y1):
    M(220, 145, wait=1); box(x0, y0, x1, y1); at(250, 122, 1, .5); clear(); typ(name); ret(2)
def array(bx, dx, dy, n):
    M(220, 171, wait=1); box(*bx)
    field(213, 160, str(dx)); ret(.4); field(408, 160, str(dy)); ret(.4); field(453, 173, str(n)); ret(.4)
    shot("array"); at(155, 197, 1, 5)
