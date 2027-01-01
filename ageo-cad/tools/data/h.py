# helpers for AGeo-CAD on FS-UAE, display :475, run inside the box
import os, subprocess, sys, time
os.environ["DISPLAY"] = ":475"
J = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); R = J + "/amiga/results"; SH = J + "/amiga/shots"
KEYS = dict(zip(' `-=[]\\;\',./', 'space grave minus equal bracketleft bracketright backslash semicolon apostrophe comma period slash'.split()))
SHIFT = dict(zip('~!@#$%^&*()_+{}|:"<>?', '`1234567890-=[]\\;\',./'))
def x(*a): subprocess.run(["xdotool", *map(str, a)], check=True, timeout=30)
def nap(s=.08): time.sleep(s)
def key(k, shift=False):
    if shift: x("keydown", "Shift_L"); nap(.05)
    x("keydown", k); nap(.07); x("keyup", k)
    if shift: x("keyup", "Shift_L")
    nap(.07)
def text(t):
    for c in t:
        if c in SHIFT: c, sh = SHIFT[c], True
        else: sh = c.isupper()
        key(KEYS.get(c, c.lower()), sh)
def amiga(k): x("keydown", "Super_R"); nap(.2); key(k); nap(.2); x("keyup", "Super_R"); nap(.2)
def move(px, py): x("mousemove", px, py); nap(.15)
def click(px, py, s=.3): move(px, py); x("mousedown", 1); nap(.13); x("mouseup", 1); nap(s)
def drag(a, z, b=1):
    move(*a); x("mousedown", b); nap(.3)
    for i in range(1, 9): move(a[0] + (z[0]-a[0])*i//8, a[1] + (z[1]-a[1])*i//8)
    nap(.3); x("mouseup", b); nap(.4)
def menu(tx, *pts):
    move(tx, 53); x("mousedown", 3); nap(.4)
    for p in pts: move(*p); nap(.2)
    nap(.2); x("mouseup", 3); nap(1.0)
def shot(name): nap(.6); subprocess.run(["import", "-window", "root", f"{SH}/{name}.png"], check=True)
def at(X, Y): return (147 + round(X*4/3), 135 + round(Y*4/3))
def new(): menu(120, (118, 71)); nap(1.5)
def tool_add(): menu(209, (239, 60)) if False else amiga("d"); nap(.4)
def zval(cx, cy, z=None, dec=None):
    if z is not None: click(cx+9, 545, .3); amiga("x"); text(str(z)); key("Return"); nap(.3)
    if dec is not None: click(cx+70, 545, .3); amiga("x"); text(str(dec)); key("Return"); nap(.3)
    click(cx-16, 235, .7)
def point(X, Y, z=None, dec=None):
    cx, cy = at(X, Y); click(cx, cy, 1.0); zval(cx, cy, z, dec)
def add(*pts):
    tool_add()
    for p in pts: point(*p)
def freq(name):
    nap(1.5); click(347, 230); amiga("x"); text("Results:"); key("Return"); nap(.3); click(347, 256); amiga("x"); text(name)
def save(name):
    p = f"{R}/{name}.Taq"
    if os.path.exists(p): os.remove(p)
    amiga("s"); freq(name + ".Taq"); click(136, 283, .5)
    for i in range(40):
        if os.path.exists(p) and os.path.getsize(p) > 20: break
        nap(.3)
    else: shot("savefail-" + name); sys.exit("save failed: " + name)
    nap(1.0); print("saved", name, os.path.getsize(p), flush=True)
def load(name):
    assert os.path.exists(f"{R}/{name}.Taq"), name
    amiga("l"); freq(name + ".Taq"); click(136, 283, 2.5)

def undo(): click(857, 362, 1)
def erase(X, Y): amiga("e"); nap(.4); click(*at(X, Y), 1.2)
def editz(X, Y, z=None, dec=None): amiga("z"); nap(.4); cx, cy = at(X, Y); click(cx, cy, 1.2); zval(cx, cy, z, dec)
def movept(a, z): menu(209, (239, 230)); drag(at(*a), at(*z)); nap(1)
def field(px, py, t): click(px, py, .3); amiga("x"); text(str(t)); key("Return"); nap(.3)
def marker(X, Y, name=None):
    menu(209, (239, 130)); cx, cy = at(X, Y); click(cx, cy, 1.5)
    if name is not None:
        click(cx+37, 340, .3); amiga("x")
        if name: text(name)
        key("Return"); nap(.8)          # Return closes the window by itself
    else: click(cx-16, 248, .8)
def drill(X, Y, samples=(), name=None, cota=None, cotadec=None):
    menu(209, (239, 164)); click(*at(X, Y), 2.0)
    if cota is not None: field(187, 93, cota)
    if cotadec is not None: field(263, 93, cotadec)
    if name is not None: field(505, 93, name)
    for s in samples: sample(**s)
    click(104, 68, 1.0)
def sample(depth=None, desc=None, tipo=0, w=None, f=None, vals=None):
    click(619, 93, 2.0)
    for i in range(tipo): click(284, 190, .4)
    if depth is not None: field(256, 149, depth)
    if desc is not None: field(777, 110, desc)
    if w: click(228, 225 + 16*(w-1), .4)
    if f: click(415, 225 + 16*(f-1), .4)
    if vals:
        for i, v in enumerate(vals): field(664, 230 + 27*i, v)
    click(850, 363, 1.5)
def projwin(): menu(345, (345, 90)); nap(.8)
def projok(): click(439, 488, 1.2)
PF = dict(place=(597,260), survey=(597,281), comment=(597,301), beginx=(439,327), beginy=(439,354), distx=(439,380),
          disty=(439,407), griddiv=(439,434), taqpts=(439,461), cols=(626,327), rows=(626,354), maxh=(626,380),
          minh=(626,407), scale=(586,461), scaledec=(674,461))
def proj(units=0, show=0, orient=0, **kw):
    projwin()
    for k, v in kw.items(): field(*PF[k], v)
    for i in range(units): click(463, 524, .4)
    for i in range(show): click(642, 520, .4)
    for i in range(orient): click(594, 434, .8)
def alt(k): x("keydown", "F9"); nap(.3); key(k); nap(.3); x("keyup", "F9"); nap(.2)

def region():
    return subprocess.run(["import", "-window", "root", "-crop", "540x400+145+135", "rgba:-"], check=True, capture_output=True).stdout
def title():
    return subprocess.run(["import", "-window", "root", "-crop", "190x14+418+296", "rgba:-"], check=True, capture_output=True).stdout
def interpolate(limit=400):
    nap(1); a = title(); t = time.time(); amiga("i"); nap(3); d = title()
    while d != a and title() == d:
        if time.time() - t > limit: sys.exit("interpolation did not finish")
        nap(2)
    print("interpolated in %.0f s" % (time.time() - t), flush=True); nap(3)
EXP = dict(asc=178, bin=196, iff=212)
def export(kind, name):
    p = f"{R}/{name}.{kind}"
    if os.path.exists(p): os.remove(p)
    menu(120, (118,174), (180,174), (270,174), (270,EXP[kind])); freq(name + "." + kind); click(136,283,1.0)
    for i in range(60):
        if os.path.exists(p) and os.path.getsize(p) > 10: break
        nap(.5)
    else: shot("expfail"); sys.exit("export failed " + name + " " + kind)
    nap(1.5); print("exported", name, kind, os.path.getsize(p), flush=True)
