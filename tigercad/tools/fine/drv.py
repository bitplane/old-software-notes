"""Drive TigerCad on display :1730 (run inside tools/box). Points are absolute drawing units."""
import os, subprocess, time, sys
os.environ["DISPLAY"] = ":1730"
W = os.path.expanduser("~/work/tigercad"); D = W + "/prefix/drive_c/draw"
org = (0.0, 0.0); view = (517, 415, 0.648)
def xdo(*a): return subprocess.run(["xdotool", *map(str, a)], capture_output=True, text=True).stdout.strip()
def focus(): return xdo("getwindowfocus", "getwindowname")
def key(*k):
    for i in k: xdo("key", i); time.sleep(.13)
def typ(s): xdo("type", "--delay", "25", "--", str(s)); time.sleep(.1)
def click(x, y, b=1):
    xdo("mousemove", round(x)+4, round(y)-3); time.sleep(.1); xdo("mousemove", round(x), round(y)); time.sleep(.3); xdo("mousedown", b); time.sleep(.08); xdo("mouseup", b); time.sleep(.35)
def grab(n): subprocess.run(["import", "-window", "root", f"{W}/shots/{n}.png"])
def wait(*words, t=5):
    end = time.time() + t
    while time.time() < end:
        f = focus()
        if any(w in f for w in words): return f
        for w in words:            # sometimes a box opens without the keyboard focus
            i = "" if "TigerCad - " in w else xdo("search", "--onlyvisible", "--name", w)
            if i: time.sleep(.2); xdo("windowfocus", i.splitlines()[-1]); time.sleep(.1); return w
        time.sleep(.08)
    grab("ERR"); raise RuntimeError(f"wanted {words}, have {focus()!r}")
def main(): return wait("TigerCad - [")
def num(v): return repr(v) if isinstance(v, int) else format(v, ".12g")
def P(x, y):
    key("x")
    try: wait("Input", t=3)
    except RuntimeError: key("x"); wait("Input")
    time.sleep(.1); typ(f"{num(round(x-org[0],9))} {num(round(y-org[1],9))}"); key("Return"); main()
def O(x, y):
    global org
    P(x, y); key("o"); org = (x, y)
def L(x, y):
    global org
    P(x, y); key("l"); org = (x, y)
def scr(x, y): return view[0] + x*view[2], view[1] - y*view[2]
def rectangle(x, y):
    global org
    P(x, y); key("r"); org = (x, y)
def pick(x, y): click(*scr(x, y))
def menu(top, *subs):
    """menu('d', 5, 2): Alt+D, then item by letter (str) or by count of Downs (int), Right between levels"""
    key("alt+" + top); time.sleep(.35)
    for i, s in enumerate(subs): key(s); time.sleep(.25)
def new():
    global org
    key("Escape", "Escape", "ctrl+n"); time.sleep(.7); main(); org = (0.0, 0.0)
def save(n, shot=True):
    key("Escape", "Escape"); key("ctrl+s"); wait("Save"); key("End", "shift+Home"); typ(n + ".tgc"); key("Return")
    for i in range(50):
        if os.path.exists(f"{D}/{n}.tgc") and "TigerCad - [" in focus(): break
        time.sleep(.1)
    else: grab("ERR"); raise RuntimeError("not saved " + n)
    if shot: key("z"); time.sleep(.3); grab("d_" + n)
    menu("f", "d"); wait("Save"); key("End", "shift+Home"); typ(n + ".dxf"); key("Return")
    for i in range(50):
        if os.path.exists(f"{D}/{n}.dxf") and "TigerCad - [" in focus(): break
        time.sleep(.1)
    else: grab("ERR"); raise RuntimeError("no dxf " + n)
    time.sleep(.3); print("saved", n, os.path.getsize(f"{D}/{n}.tgc"), flush=True)
def close(): key("Escape", "Escape", "ctrl+F4"); time.sleep(.6)
ROW = (345, 369, 392)
def style(thick=1, dash=0, start=0, end=0):
    menu("s", "s", "d"); wait("Line Styles"); time.sleep(.2)
    # the box always opens with standard, continuous, plain, plain. (A click on End: Plain would also start a Region command: a slip in the program)
    for x, v, std in zip((301, 420, 542, 665), (thick, dash, start, end), (1, 0, 0, 0)):
        if v != std: click(x, ROW[v])
    click(603, 472); main()
def params(arrow=None, bullet=None):
    menu("s", "s", "p"); wait("Parameters"); time.sleep(.2)
    for y, v in ((358, arrow), (394, bullet)):
        if v is not None: click(535, y); key("End", "shift+Home"); typ(v)
    key("Return"); main()
def field(word, *vals):
    wait(word); time.sleep(.15)
    for i, v in enumerate(vals):
        if i: key("Tab")
        if v is not None: key("End", "shift+Home"); typ(v)
    key("Return"); main()
def circle(d): key("c"); field("Diameter", d)
def height(h): menu("s", "t"); field("Text Height", h)
def textbox(s):
    menu("d", "t"); wait("Text"); time.sleep(.15); 
    if s: typ(s)
    key("Return"); main()
def paste(x, y): P(x, y); key("ctrl+v"); time.sleep(.3); key("Escape", "Escape")
def dim(kind, extra="", dia=False):
    menu("d", "d", kind); wait("Dimension"); time.sleep(.2)
    if dia: click(495, 407); click(556, 345)
    if extra: typ(extra)
    key("Return"); main()
FLAT = (505, 407)
POP = dict(delete=36, copy=54, cut=71, move=87, style=104, height=122, text=139, normal=155, construction=172)
def popup(what):
    click(100, 150, 3); time.sleep(.3); click(150, 150 + POP[what]); time.sleep(.3)
def run(jobs, tries=3):
    for k in range(tries):
        for n, f in jobs.items():
            if os.path.exists(f"{D}/{n}.dxf"): continue
            try: new(); f(); save(n); close()
            except Exception as e:
                print("FAIL", n, e, flush=True); grab("E_" + n)
                for i in range(4):
                    if "TigerCad - [" in focus(): break
                    key("Escape"); time.sleep(.3)
def tick(x, y, title):
    """Click a tick box or button whose number also belongs to a menu command: close the box which that opens on top."""
    click(x, y); time.sleep(.7)
    for w in ("Command Usage Error", "Region Construction To Normal"):
        i = xdo("search", "--onlyvisible", "--name", w)
        if i: xdo("windowfocus", i.splitlines()[-1]); time.sleep(.2); key("Escape"); time.sleep(.5)
    wait(title)
def seq(*a):
    def f():
        for x in a: x()
    return f
