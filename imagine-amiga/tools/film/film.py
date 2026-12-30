#!/usr/bin/python3 -I
"""Film take for Imagine 4.0: a still for every step, positions logged.
film.py DISPLAY PART...   (run inside the box; stills and PART.json go to ../take)
The pointer is parked in the bottom corner for clean stills; edit.py draws it moving."""
import json, os, subprocess, sys, time
D = ":" + str(int(sys.argv[1]))
if D in (":0", ":1"): sys.exit("refusing a real desktop")
os.environ["DISPLAY"] = D
J = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
T = J + "/take"; PARK = (991, 743)
KEYS = dict(zip(' `-=[]\\;\',./', 'space grave minus equal bracketleft bracketright backslash semicolon apostrophe comma period slash'.split()))
SHIFT = dict(zip('~!@#$%^&*()_+{}|:"<>?', '`1234567890-=[]\\;\',./'))
ev = []; part = ""; n = 0

def x(*a): subprocess.run(["xdotool", *map(str, a)], check=True, timeout=60)
nap = time.sleep
def raw_move(p): x("mousemove", *p); nap(.2)
def grab():
    global n
    n += 1; f = f"{part}/{n:04}.png"
    subprocess.run(["import", "-window", "root", "-define", "png:compression-level=1", f"{T}/{f}"], check=True, timeout=120)
    return f
def add(k, **kw): ev.append(dict(k=k, **kw))
def still(tag="", settle=.6):
    raw_move(PARK); nap(settle); add("still", f=grab(), tag=tag)
def cue(name, view): add("cue", name=name, view=view)
def view(v): add("view", view=v)
def move(px, py): add("move", to=[px, py])
def click(px, py, wait=1.2, tag="", btn=1):
    """glide, press (picture taken with the button down), release, picture of the result"""
    move(px, py); raw_move((px, py)); nap(.3); x("mousedown", btn); nap(.35)
    add("press", f=grab()); x("mouseup", btn); nap(wait); still(tag)
def point(px, py, wait=.9, tag=""):
    """a click on the drawing: no held-down picture needed"""
    move(px, py); raw_move((px, py)); nap(.2); x("mousedown", 1); nap(.3); x("mouseup", 1); nap(wait); add("tap"); still(tag, .4)
def key(k, shift=False):
    if shift: x("keydown", "Shift_L"); nap(.08)
    x("keydown", k); nap(.12); x("keyup", k)
    if shift: x("keyup", "Shift_L")
    nap(.15)
def amiga(k, wait=1.5, tag=""):
    x("keydown", "Super_R"); nap(.35); key(k); x("keyup", "Super_R"); nap(wait); still(tag)
def typ(text, ret=True, wait=1.2, tag=""):
    for c in text:
        if c in SHIFT: key(KEYS.get(SHIFT[c], SHIFT[c]), True)
        else: key(KEYS.get(c, c.lower()), c.isupper())
        nap(.15); add("type", f=grab())
    if ret: key("Return"); nap(wait); still(tag)
def field(px, py, text, tag=""):
    click(px, py, .8); amiga("x", .6); typ(text, tag=tag)
def menu(title, path, wait=2.0, tag=""):
    """title=(x,y) on the menu bar; path=points to travel with the right button held"""
    move(*title); raw_move(title); x("mousedown", 3); nap(.8); add("live", f=grab(), at=list(title), dur=.25)
    cur = title
    for p in path:
        d = max(abs(p[0]-cur[0]), abs(p[1]-cur[1])); steps = max(1, min(6, d // 18))
        for i in range(1, steps+1):
            q = (cur[0] + (p[0]-cur[0])*i//steps, cur[1] + (p[1]-cur[1])*i//steps)
            x("mousemove", *q); nap(.25); add("live", f=grab(), at=list(q), dur=.07)
        nap(.3); add("live", f=grab(), at=list(p), dur=.35); cur = p
    x("mouseup", 3); nap(wait); still(tag)
def wait(s, tag=""):
    nap(s); still(tag)

exec(open(J + "/film/parts.py").read())

for part in sys.argv[2:]:
    os.makedirs(f"{T}/{part}", exist_ok=True); ev = []; n = 0
    if part != "boot": still("start")
    PARTS[part]()
    json.dump(ev, open(f"{T}/{part}.json", "w"))
    print(part, "done:", n, "pictures", flush=True)
