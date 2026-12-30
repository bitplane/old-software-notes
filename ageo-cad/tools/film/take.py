#!/usr/bin/python3
"""take.py SECTION...  : drive AGeo-CAD on display :311 and keep a clean still of every state.
Writes cap/SECTION.json (the pointer's moves, clicks and the pictures) for edit.py.
The Amiga pointer is taken out of each still (second grab with it moved aside), so edit.py can draw it moving.
All positions are what xdotool is asked for; the pointer tip lands 7 left and 2 above."""
import json, os, subprocess, sys, time
from PIL import Image, ImageChops
os.environ["DISPLAY"] = ":311"
W = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); CAP = W + "/cap"
ops = []; here = [500, 650]; counter = [0]; section = ""

def x(*a): subprocess.run(["xdotool", *map(str, a)], check=True, timeout=60)
def raw(px, py): x("mousemove", px, py)
def grab():
    d = subprocess.run(["import", "-window", "root", "-depth", "8", "rgb:-"], capture_output=True, check=True, timeout=120).stdout
    return Image.frombytes("RGB", (1024, 768), d)
def same(a, b): return ImageChops.difference(a, b).getbbox() is None
def settle(wait=1.0, limit=60):
    time.sleep(wait); a = grab(); t = time.time()
    while time.time() - t < limit:
        time.sleep(1.2); b = grab()
        if same(a, b): return b
        a = b
    return a
def box(p): return (max(0, p[0]-12), max(0, p[1]-7), min(1024, p[0]+32), min(768, p[1]+40))
def save(img, tag):
    counter[0] += 1; n = f"{section}-{counter[0]:03}-{tag}.png"; img.save(f"{CAP}/{n}", compress_level=1); return n

# ---- operations that go into the log
def cue(name): ops.append(["cue", name]); print("cue", name, flush=True)
def view(name): ops.append(["view", name])
def move(px, py):
    raw(px, py); here[:] = [px, py]; ops.append(["move", px, py]); time.sleep(.3)
def st(tag, wait=1.0, hold=0.0, away=None, sprite=True):
    """clean still of the present state"""
    a = settle(wait); p = tuple(here)
    q = away or ((p[0]+48, p[1]) if p[0] < 900 else (p[0]-48, p[1]))
    raw(*q); time.sleep(.8); b = grab(); raw(*p); time.sleep(.3)
    a.paste(b.crop(box(p)), box(p)[:2])
    n = save(a, tag); ops.append(["img" if sprite else "baked", n, hold]); return n
def baked(tag, hold=.15):
    a = settle(.5, 8); n = save(a, tag); ops.append(["baked", n, hold])
def press(b=1): x("mousedown", b); ops.append(["press"]); time.sleep(.25)
def release(b=1): x("mouseup", b); time.sleep(.25)
def click(px, py, tag="click", wait=2.0, after=True):
    if (px, py) != tuple(here): move(px, py)
    x("mousedown", 1); time.sleep(.5); x("mouseup", 1); ops.append(["press"])
    if after: st(tag, wait)
def key(k):
    x("keydown", k); time.sleep(.15); x("keyup", k); time.sleep(.2)
def amiga(k):
    x("keydown", "Super_R"); time.sleep(.3); key(k); time.sleep(.3); x("keyup", "Super_R"); time.sleep(.3)
NAMES = {" ": "space", "-": "minus", ".": "period", ":": "colon"}
def typ(text, tag="type", every=1):
    for i, c in enumerate(text):
        if c == ":": x("keydown", "Shift_L"); time.sleep(.1); key("semicolon"); x("keyup", "Shift_L")
        elif c.isupper(): x("keydown", "Shift_L"); time.sleep(.1); key(c.lower()); x("keyup", "Shift_L")
        else: key(NAMES.get(c, c))
        time.sleep(.4)
        if (i+1) % every == 0 or i == len(text)-1: st(tag, .8, .12)
def menu(title, item, sub=None, tag="menu"):
    move(title, 53); x("mousedown", 3); ops.append(["press"]); time.sleep(1.5)
    st(tag+"-title", 1.0, .5, away=(700, 620))
    move(*item); st(tag+"-item", 1.0, .6)
    if sub:
        move(sub[0], item[1]); move(*sub); st(tag+"-sub", 1.0, .6)
    x("mouseup", 3); ops.append(["press"]); st(tag+"-after", 3.0)

def M(xm, ym): return (round(147 + 4/3*xm), round(133 + 4/3*ym))
def sprite():
    raw(707, 602); a = settle(2); raw(207, 602); b = settle(2)
    bx = box((707, 602)); a, b = a.crop(bx), b.crop(bx)
    mask = ImageChops.difference(a, b).convert("L").point(lambda v: 255 if v else 0)
    s = a.convert("RGBA"); s.putalpha(mask); s.save(CAP + "/sprite.png"); print("sprite", mask.getbbox())
def intro():
    cue("map"); view("full"); move(500, 650); st("empty", 1)
    view("map"); move(*M(0, 0)); st("corner", 1.5, 1.0); move(*M(400, 0)); st("east", 1.5, .5); move(*M(400, 300)); st("far", 1.5, .8); move(*M(200, 150)); st("mid", 1.5, .5)
def settings():
    cue("settings"); view("menu"); menu(345, (355, 88), tag="set")
    view("prj"); st("prj", 4.0, .6)
    click(627, 381, "max", 2.0); amiga("x"); st("max-clear", 1.0, .3); typ("60", "max-type"); key("Return"); st("max-ret", 2.0, .6)
    click(602, 302, "com", 2.0); typ("Wind charger", "com-type", 3); key("Return"); st("com-ret", 2.0, .8)
    click(439, 489, after=False); time.sleep(8); view("map"); st("set-ok", 2.0, .5)
def point(xm, ym, z, tag, zoom=False):
    cx, cy = M(xm, ym)
    if zoom:
        VIEWS["z"+tag] = (max(84, min(330, cx-270)), 225, 640, 360); VIEWS["l"+tag] = (cx-110, cy-62, 240, 135)
    move(cx, cy); st(tag+"-at", .8, .2)
    bare = grab().crop((cx-26, 536, cx+26, 556))
    closed = lambda: same(grab().crop((cx-26, 536, cx+26, 556)), bare)
    click(cx, cy, tag+"-zwin", 3.0)
    assert not closed(), "no Z window"
    if zoom: view("z"+tag)
    click(cx+9, 545, tag+"-field", 1.5)
    amiga("x"); st(tag+"-clear", 1.0, .2)
    typ(str(z), tag+"-num")
    key("Return"); st(tag+"-ret", 1.5, .25)
    click(cx-16, 235, after=False)
    for i in range(4):
        time.sleep(3)
        if closed(): break
        print("close again", tag); x("mousedown", 1); time.sleep(.6); x("mouseup", 1)
    assert closed(), "Z window stays"
    if zoom: view("l"+tag)
    st(tag+"-closed", 2.0, 1.0 if zoom else 0)
    if zoom: view("map")

def first():
    cue("addpoint"); view("menu"); menu(209, (245, 71), tag="add")
    cue("house"); view("map"); point(60, 150, 20, "house", True)
def pts_a():
    cue("draw"); view("map")
    point(170,150,12,"draw",True); point(250,150,36,"rise")
    cue("knob"); point(320,150,58,"knob",True); point(295,122,46,"kn1"); point(350,172,50,"kn2")
def pts_b():
    cue("north"); view("map")
    for q in ((60,50,28,"p5"), (170,50,18,"p6"), (300,50,38,"p7"), (370,80,32,"p8"), (110,100,22,"p13")): point(*q)
def pts_c():
    cue("south"); view("map")
    for q in ((370,210,36,"p9"), (300,250,30,"p10"), (180,260,8,"p11"), (60,250,22,"p12")): point(*q)
    st("all", 3, 1.5)
def marker(xm, ym, name, tag):
    cx, cy = M(xm, ym)
    move(cx, cy); st(tag+"-at", .8, .2)
    was = grab().crop((cx-20, 300, cx+90, 380))
    click(cx, cy, tag+"-win", 4.0)
    assert not same(grab().crop((cx-20, 300, cx+90, 380)), was), "no Marker window"
    click(cx+37, 340, tag+"-field", 2.0)
    amiga("x"); st(tag+"-clear", 1.0, .2)
    typ(name, tag+"-name")
    key("Return"); st(tag+"-ret", 4.0, .4)
def busywait(gap=20, limit=900):
    t = time.time(); a = grab()
    while time.time() - t < limit:
        time.sleep(gap); b = grab()
        if same(a, b): return
        a = b

# ---- sections
def markers():
    cue("markers"); view("menu"); menu(209, (245, 125), tag="marker")
    view("map"); marker(30, 175, "House", "house"); marker(322, 180, "Charger", "chg")
def save_():
    cue("save"); view("menu"); menu(118, (118, 106), tag="save")
    view("req"); busywait(4, 60); st("req", 2.0, .5)
    click(347, 230, "drawer", 2.0); amiga("x"); st("drawer-clear", 1.0, .2); typ("Results:", "drawer-type", 2)
    key("Return"); st("drawer-ret", 4.0, .2)
    click(347, 256, "file", 2.0); amiga("x"); st("file-clear", 1.0, .2); typ("charger.Taq", "file-type", 2)
    key("Return"); st("file-ret", 3.0, .3)
    view("req"); click(136, 283, "ok", 6.0)
    view("full"); st("saved", 2.0, 1.0)
def interp():
    cue("interp"); view("menu"); move(271, 53); x("mousedown", 3); ops.append(["press"]); time.sleep(1.5)
    st("interp-title", 1.0, .3, away=(700, 620)); move(287, 72); st("interp-item", 1.0, .5)
    x("mouseup", 3); ops.append(["press"]); view("full"); move(700, 600)
    for i in range(12):
        ops.append(["baked", save(grab(), "count"), .35]); time.sleep(.7)
    prev = grab(); t = time.time(); k = 0
    while time.time()-t < 900:
        time.sleep(5); cur = grab()
        if same(cur, prev):
            time.sleep(15)
            if same(grab(), cur): break
        if k < 40: ops.append(["baked", save(cur, "running"), .4]); k += 1
        prev = cur
    st("interp-done", 2.0, 1.0)
def appear(before, stable=8, limit=600):
    """wait until the screen has changed from before and then stayed the same"""
    t = time.time()
    while time.time()-t < limit and same(grab(), before): time.sleep(2)
    a = grab()
    while time.time()-t < limit:
        time.sleep(stable); b = grab()
        if same(a, b): return
        a = b
def go(px, py, stable=8):
    move(px, py); before = grab(); click(px, py, after=False); appear(before, stable)
def chart():
    cue("chart"); view("menu"); menu(271, (287, 90), tag="chart")
    view("opt"); st("opt", 4.0, .6)
    for i in range(15):
        click(335, 175, after=False); time.sleep(.6)
        if i % 3 == 2: st("less", .8, 0)
    st("opt5", 1.5, .8)
    view("full"); go(168, 279); move(900, 700); n = st("contour-clean", 4.0, 0, sprite=False); open(CAP+"/contour.name", "w").write(n); move(600, 520); st("contour", 4.0, 1.5)
    view("contour"); move(*(600, 360)); st("point1", 2.0, 2.0); move(330, 300); st("point2", 2.0, 2.0)
    view("full"); move(400, 500); st("point3", 2.0, 1.0)
    click(105, 68, after=False); time.sleep(8); st("chart-closed", 2.0, .2)
def colour():
    cue("colour"); view("menu"); menu(271, (287, 90), tag="col")
    view("opt"); st("opt", 4.0, .3); click(219, 213, "radio", 2.0)
    go(168, 279); view("opt"); st("palette", 3.0, .6)
    view("full"); go(168, 279, 12); move(900, 700); st("colour", 6.0, 3.0, sprite=False)
    view("knobc"); st("colour-near", 1.0, 3.0, sprite=False)
    view("full"); click(105, 68, after=False); time.sleep(8); st("col-closed", 2.0, .2)
def iso():
    cue("iso"); view("menu"); menu(271, (287, 107), sub=(437, 107), tag="iso")
    view("opt"); st("aspect", 4.0, .5)
    go(167, 277); view("opt"); st("palette", 3.0, .3)
    go(168, 279, 15); view("full"); move(900, 700); n = st("iso", 8.0, 3.0, sprite=False)
    open(CAP+"/iso.name", "w").write(n)
    view("knobi"); st("iso-near", 1.0, 3.0, sprite=False)
    view("full"); click(104, 53, after=False); time.sleep(10); st("iso-closed", 2.0, .2)
def profile():
    cue("area"); view("menu"); menu(172, (197, 194), tag="area")
    view("map"); a, b = M(45, 130), M(335, 180)
    move(*a); st("start", 1.0, .5)
    x("mousedown", 1); ops.append(["press"]); time.sleep(.6)
    for i in range(1, 9):
        q = (a[0]+(b[0]-a[0])*i//8, a[1]+(b[1]-a[1])*i//8); move(*q); time.sleep(.5); baked("drag", .2)
    x("mouseup", 1); time.sleep(2); st("selected", 2.0, 1.2)
    cue("profile"); view("menu"); menu(271, (287, 124), tag="prof")
    view("asp"); st("aspect", 4.0, .4)
    for i in range(3): click(266, 108, "vex", 1.5)
    for i in range(2): click(421, 108, "hsc", 1.5)
    go(167, 414); view("full"); move(500, 400); st("profile", 6.0, 1.0)
    view("prof"); move(155, 640); st("p-house", 1.5, 1.0); move(520, 672); st("p-draw", 1.5, 2.5); move(800, 560); st("p-top", 1.5, 1.0)
    cue("sums"); move(150, 645); st("s-house", 1.5, 4.0); move(850, 550); st("s-top", 1.5, 3.0); move(500, 520); st("s-mid", 1.5, 2.0)
VIEWS = {"prj": (200, 205, 640, 360), "req": (84, 57, 640, 360), "opt": (60, 40, 640, 360), "contour": (84, 80, 854, 560),
         "knobc": (330, 150, 608, 342), "knobi": (330, 180, 640, 360), "asp": (84, 42, 720, 405), "prof": (84, 290, 854, 450)}

def replay():
    """the same fifteen points again after a restart, not for the film"""
    first(); pts_a(); pts_b(); pts_c()
def settings2(): settings()

for section in sys.argv[1:]:
    ops.clear(); counter[0] = 0
    p = subprocess.run(["xdotool", "getmouselocation", "--shell"], capture_output=True, text=True).stdout.split()
    here[:] = [int(p[0][2:]), int(p[1][2:])]
    ops.append(["start", *here])
    globals()[section]()
    json.dump(ops, open(f"{CAP}/{section}.json", "w"))
    try: old = json.load(open(f"{CAP}/views.json"))
    except FileNotFoundError: old = {}
    json.dump({**old, **VIEWS}, open(f"{CAP}/views.json", "w"))
    print(section, "done:", len(ops), "ops", flush=True)
