# dc.py DISPLAY SCRIPT.py : drive DynamicCAD 2.10 in FS-UAE (mouse_integration=1). SCRIPT uses the functions below.
# Positions are the program's own column,row (one major division = 4 basic grids = 0.25 inch at the default view).
import os, subprocess, sys, time
D = ":" + str(int(sys.argv[1])); W = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + "/amiga"
if D in (":0", ":1"): sys.exit("refusing a real desktop")
os.environ["DISPLAY"] = D
def x(*a): subprocess.run(["xdotool", *map(str, a)], check=True, timeout=30)
def nap(s=.08): time.sleep(s)
NAMES = dict(zip(' `-=[]\\;\',./', 'space grave minus equal bracketleft bracketright backslash semicolon apostrophe comma period slash'.split()))
SHIFT = dict(zip('~!@#$%^&*()_+{}|:"<>?', '`1234567890-=[]\\;\',./'))
def key(k, shift=False, n=1):
    for i in range(n):
        if shift: x("keydown", "Shift_L"); nap(.05)
        x("keydown", k); nap(.07); x("keyup", k)
        if shift: x("keyup", "Shift_L")
        nap(.09)
def keys(s, pause=.35):          # command keys, one by one, e.g. keys("el")
    for c in s: key(NAMES.get(c, c.lower()), c.isupper()); nap(pause)
def type_(s):
    for c in s:
        if c in SHIFT: key(NAMES.get(SHIFT[c], SHIFT[c]), True)
        else: key(NAMES.get(c, c.lower()), c.isupper())
def mv(px, py): x("mousemove", int(round(px)), int(round(py))); nap(.18)
def host(c, r): return 88.9 + 22.22 * c, 44.5 + 22.22 * r
def at(c, r): mv(*host(c, r))
def press(b=1): x("mousedown", b); nap(.13); x("mouseup", b); nap(.2)
def click(c, r): at(c, r); press()
def hclick(px, py): mv(px, py); press()
TITLE = {"file": 100, "param": 210, "plot": 300}
ITEM = {"new": 0, "in": 1, "out": 2, "clear": 3, "auto": 4, "net": 5, "savesys": 6, "quit": 7,
        "window": 0, "position": 1, "level": 2, "unit": 3, "grid": 4, "linesnap": 5, "alpha": 6, "lettering": 7, "partial": 8, "offscreen": 9,
        "plotdrawing": 0, "printdrawing": 1, "plottersetup": 2, "printersetup": 3, "savescreen": 4}
def menu(t, i, wait=1.6):
    mv(100, 62); x("mousedown", 3); nap(.4); mv(TITLE[t] if t != "file" else 130, 62); nap(.25)
    mv({"file": 130, "param": 215, "plot": 340}[t], 77 + 13.25 * ITEM[i]); nap(.3); x("mouseup", 3); nap(wait)
def field(px, py, text):         # empty a string gadget and type into it
    hclick(px, py); key("Delete", True); key("BackSpace", True); type_(text); key("Return"); nap(.3)
def shot(n): nap(.5); subprocess.run(["import", "-window", "root", f"{W}/shots/{n}.png"], check=True)
def redraw(): key("n"); nap(1.0)
def clear_all(): menu("file", "clear"); hclick(121, 161); hclick(187, 195); nap(1.5)
def num(px, py, text):
    hclick(px, py); key("BackSpace", True); key("Delete", True); type_(text); key("Return"); nap(1)
def indir(): field(440, 224, "Results:"); nap(1.2)   # every time: CANCEL forgets it
def save(name, check=True):
    p = f"{W}/results/{name}.drw"
    old = os.path.getmtime(p) if os.path.exists(p) else None
    menu("file", "out"); indir(); field(300, 241, name); hclick(143, 263)
    for i in range(40):
        nap(.4)
        if os.path.exists(p) and os.path.getmtime(p) != old: nap(2.0); return True
    shot("fail-" + os.path.basename(name)); print("SAVE FAILED", name, flush=True); return False
def load(name, wait=4):
    menu("file", "in"); indir(); field(300, 241, name); hclick(143, 263); nap(wait)
def savescreen(name):
    p = f"{W}/results/{name}.pic"
    menu("plot", "savescreen"); field(320, 98, "Results:" + name); hclick(190, 125)
    for i in range(50):
        nap(.4)
        if os.path.exists(p) and os.path.getsize(p) > 96000: nap(3.5); return True
    shot("fail-pic"); print("PIC FAILED", name, flush=True); return False
def line(c1, r1, c2, r2): click(c1, r1); click(c2, r2)
def text(c, r, cmd, s): at(c, r); keys("e" + cmd, .5); type_(s); key("Return"); nap(.8); keys("x")
def sym(c, r, code): at(c, r); keys("es", .5); type_(code); nap(.8); keys("x")
def arc(s, d, c): at(*s); keys("e", .4); at(*d); keys("r", .5); at(*c); keys("r", .6); keys("x")
def group(c1, c2): at(*c1); keys("g", .6); at(*c2); keys("g", .8)
def turn(at_, sign, deg, arc_):
    at(*at_); keys("l",1); keys("f",1); type_(sign); nap(1); type_(deg); key("Return"); nap(1); (keys("a",1) if arc_ else key("Return")); nap(1.2); keys("x"); redraw()
LIBROW = {"LIB7400": 93, "MISC": 106, "ARCH1": 118}
def pseudo(c, r, name, lib=None):
    at(c, r); keys("ep",1); type_(name); key("Return"); nap(1)
    if lib: nap(6); shot("lib1"); field(300, 224, "DynCAD_libs:"); nap(6); shot("lib2"); hclick(160, LIBROW[lib]); hclick(143, 263); nap(40 if lib == "LIB7400" else 5)
    nap(1); keys("x")
exec(compile(open(sys.argv[2]).read(), sys.argv[2], "exec"))
