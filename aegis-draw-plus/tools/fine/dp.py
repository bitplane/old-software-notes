# helpers to drive DRAW Plus in FS-UAE on :473 (run in the box, python3 -B -I)
import os, subprocess, time, sys
os.environ["DISPLAY"] = ":473"
J = os.path.expanduser("~/work/aegis-draw-plus")
R = J + "/amiga/results"; SH = J + "/amiga/shots"
def x(*a): subprocess.run(["xdotool", *map(str, a)], check=True, timeout=30)
nap = time.sleep
def mv(px, py): x("mousemove", px, py); nap(.12)
def px(X, Y): return round(110 + 4.3 * X), round(421.6 - 3.89 * Y)
def btn(b=1): x("mousedown", b); nap(.12); x("mouseup", b); nap(.15)
def at(px_, py_, n=1, wait=.3):
    mv(px_, py_); nap(.15)
    for i in range(n): btn()
    nap(wait)
def C(X, Y, wait=.6): at(*px(X, Y), 1, wait)
def D(X, Y, wait=1.2): at(*px(X, Y), 2, wait)
def M(tx, ty, sx=None, sy=None, wait=.8):
    mv(tx, 30); x("mousedown", 3); nap(.35); mv(tx, ty); nap(.15)
    if sx is not None: mv(sx, sy); nap(.15)
    x("mouseup", 3); nap(wait)
def key(code, shift=False, wait=.1):
    if shift: x("keydown", 50); nap(.05)
    x("keydown", code); nap(.08); x("keyup", code)
    if shift: x("keyup", 50)
    nap(wait)
FK = [67, 68, 69, 70, 71, 72, 73, 74, 75, 76]
def tool(n): key(FK[n-1], wait=.6)
def edit(n): key(FK[n-1], True, wait=.6)
PUNCT = dict(zip(' `-=[]\\;\',./', 'space grave minus equal bracketleft bracketright backslash semicolon apostrophe comma period slash'.split()))
SHIFT = dict(zip('~!@#$%^&*()_+{}|:"<>?', '`1234567890-=[]\\;\',./'))
def typ(s):
    for c in s:
        sh = False
        if c in SHIFT: c, sh = SHIFT[c], True
        elif c.isupper(): sh = True
        k = PUNCT.get(c, c.lower())
        if sh: x("keydown", "Shift_L"); nap(.04)
        x("keydown", k); nap(.06); x("keyup", k)
        if sh: x("keyup", "Shift_L")
        nap(.05)
def ret(w=.6): x("keydown", "Return"); nap(.08); x("keyup", "Return"); nap(w)
def bs(n):
    for i in range(n): x("keydown", "BackSpace"); nap(.03); x("keyup", "BackSpace"); nap(.03)
def field(px_, py_, val):   # string gadget in a requester: click past the end, erase, type
    at(px_, py_, 1, .2)
    x("keydown", "Super_R"); nap(.05); x("keydown", "x"); nap(.08); x("keyup", "x"); x("keyup", "Super_R"); nap(.15)
    typ(val)
def reqname(name):
    field(605, 160, ""); ret(1.0); field(640, 335, name); at(326, 379, 1, .5)
def shot(n): nap(.3); subprocess.run(["import", "-window", "root", f"{SH}/{n}.png"], check=True)
def wait_file(p, tries=60, end=None):
    last = -1
    for i in range(tries):
        s = os.path.getsize(p) if os.path.exists(p) else -1
        if s > 0 and s == last and (end is None or open(p, "rb").read().rstrip().endswith(end)): return True
        last = s; nap(1.0)
    raise SystemExit("no file " + p)
def save(name):
    M(90, 140, 207, 140, 2.5); reqname(name); wait_file(R + "/" + name, end=b"-1"); nap(.3)
def plot(name):
    M(90, 140, 207, 244, 1.2); at(342, 212, 1, 1.5); reqname(name + ".hpgl"); wait_file(R + "/" + name + ".hpgl"); nap(.5)
def bitmap(name):
    M(90, 140, 207, 193, 2.0); reqname(name); wait_file(R + "/" + name + ".hpic", 90); nap(3)
def pixel(a, b):
    return subprocess.run(["import", "-window", "root", "-crop", f"1x1+{a}+{b}", "-depth", "8", "txt:-"], capture_output=True, text=True).stdout.split()[-2][:7]
def fresh():
    nap(1.0); M(90, 273, wait=2.5)
    for i in range(12):
        at(99, 216, 1, 2.0)
        if pixel(190, 100) == "#FFFFFF" and pixel(190, 300) == "#FFFFFF": return
        nap(1.5)
    raise SystemExit("fresh failed")
def pref(y, on):
    M(570, y, 666, y if on else y + 27, .5)
def color(i):
    M(760, 74 + 42 * (i // 4), 700 + 44 * (i % 4), 74 + 42 * (i // 4), .5) if False else M(760, 30, 700 + 44 * (i % 4), 74 + 42 * (i // 4), .6)
def pattern(i): M(460, 61, 610, 58 + round(13.2 * i), .5)
def weight(i): M(460, 87, 610, 86 + 14 * i, .5)
def fillpat(i): M(460, 113, 570 + 26 * (i % 4), 122 + 30 * (i // 4), .5)
def filled(on): pref(87, on)
def smooth(on): pref(220, on)
