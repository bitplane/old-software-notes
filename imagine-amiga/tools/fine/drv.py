# helpers, run inside the box with python3 -B -I; imports the step runner of amiga/drive.py
import os, subprocess, sys, time, hashlib
W = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "amiga")
D = "493"; R = W + "/results"
def d(*steps):
    subprocess.run(["python3", "-B", "-I", W + "/drive.py", D, *steps], check=True, timeout=300)
def grab():
    return hashlib.md5(subprocess.run(["import", "-display", ":" + D, "-window", "root", "-crop", "888x492+68+99", "rgb:-"], capture_output=True, check=True, timeout=60).stdout).hexdigest()
def wait(mn=1.5, quiet=1.6, mx=60):
    t = time.time(); last = grab(); since = time.time()
    while time.time() - t < mx:
        time.sleep(.35); g = grab()
        if g != last: last, since = g, time.time()
        elif time.time() - since >= quiet and time.time() - t >= mn: return
def menu(mx, y, x=None, mn=1.5):
    x = x if x is not None else mx + 23
    d(f"drag:3:{mx},104:{x},{y}"); wait(mn)
def click(p, mn=1.0, quiet=1.2): d(p + ",1"); wait(mn, quiet)
def field(p, v): d(p + ",1", "amiga:x", "@" + v, "Return"); wait(.6, .8)
def pickall(): d("amiga:a"); wait(1.5)
def clear(): pickall(); d("amiga:d"); wait(2)
def filereq(name, drawer="Results:"):
    field("535,274", "Results:") if False else None
    d("535,274,1", "amiga:x", "@" + drawer, "Return"); wait(1.5)
    d("500,385,1", "amiga:x", "@" + name, "Return"); wait(1)
    click("367,406", 2, 2)
def load(name, pick=True):
    d("amiga:l"); wait(2); filereq(name)
    if pick: pickall()
def crop(args):
    return subprocess.run(["convert", *args, "-crop", "190x14+132+123", "+repage", "-depth", "8", "rgb:-"], capture_output=True, check=True, timeout=60).stdout
def overwrite_asked():
    now = subprocess.run(["import", "-display", ":" + D, "-window", "root", "-crop", "190x14+132+123", "+repage", "-depth", "8", "rgb:-"], capture_output=True, check=True, timeout=60).stdout
    return now == crop([W + "/../scripts/overwrite.png"])
def save(name, pick=True):
    p = f"{R}/{name}"
    if pick: pickall()
    d("amiga:s"); wait(2); filereq(name)
    if overwrite_asked(): print("overwrite: yes"); d("121,164,1"); wait(3)
    print("SAVED", name, os.path.getsize(p) if os.path.exists(p) else "MISSING", flush=True)
    if not os.path.exists(p): shot("fail-" + name); sys.exit("stopped: not saved")
def shot(n): d("shot:" + n)
def transform(box, x, y, z, extra=()):
    pickall()
    menu(297, 222, 320)
    for b in box.split(): click(B[b])
    for p, v in zip(("597,279", "597,294", "597,309"), (x, y, z)):
        if v is not None: field(p, v)
    for e in extra: click(e)
    click("437,371", 3, 2)
B = dict(rot="373,279", scale="373,290", trans="373,302", align="373,313", size="373,324", pos="373,336")
def attrib(): menu(447, 119, 470, 2.5)
def attr_ok(): click("282,481", 2.5, 2)
BOX = dict(color="239,273", reflect="239,285", filter="239,296", specular="239,308", hardness="386,273", roughness="386,285", shine="386,296", bright="386,308")
def value(box, *v):
    click(BOX[box])
    for p, s in zip(("311,204", "311,219", "311,234"), v):
        if s is not None: field(p, s)
def single(box, v):
    click(BOX[box]); field("311,254", v)
def job(n, fn, base="plane.iob", att=False):
    clear(); load(base)
    if att: attrib()
    fn()
    if att: attr_ok()
    save(n + ".iob"); shot("m-" + n)
def texture(name, *edits):
    click("473,341", 2, 2); click("516,322", 2, 2)
    field("535,274", "SYS:Imagine/textures"); field("500,385", name); click("367,406", 4, 3)
    for p, v in edits: field(p, v)
    click("354,479", 3, 2)
def sub(parent_y, sub_y, mx=447, sx=600, mn=2.5):
    d(f"{mx},104", "down:3", f"{mx},{parent_y}", "sleep:1", f"{sx},{parent_y}", "sleep:1", f"{sx},{sub_y}", "sleep:1", "up:3"); wait(mn)
def mode(k): d(k); wait(1.5)
def M(y): menu(364, y, 425)
def add_axis():
    d("297,103", "down:3", "310,209", "460,209", "up:3"); wait(3)
def obj_add(y):
    d("297,103", "down:3", "310,209", "460,209", f"460,{y}", "up:3"); wait(3)
def primitive(x, y, *fields, ok="437,384", clicks=()):
    d("297,103", "down:3", "310,209", "460,209", "460,241", "up:3"); wait(3); click(f"{x},{y}", 3, 2)
    for p, v in fields: field(p, v)
    for c in clicks: click(c)
    click(ok, 4, 3)
def dxf(name, src, opts=(), field_=()):
    clear(); load(src + ".iob"); menu(297, 335, 320, 2.5)
    for c in opts: click(c)
    for p, v in field_: field(p, v)
    click("436,406", 3, 2); filereq(name)
    p = f"{R}/{name}"
    print("SAVED", name, os.path.getsize(p) if os.path.exists(p) else "MISSING", flush=True)
    if not os.path.exists(p): shot("fail-" + name); sys.exit("stopped: not saved")
