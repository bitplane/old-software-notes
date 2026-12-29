#!/usr/bin/python3 -I
# d.py SCRIPT : steps for ATcad Max on display :218, window at 80,90 (1280x720). One step a line.
import os, subprocess, sys, time
os.environ["DISPLAY"] = ":218"
W = os.path.dirname(os.path.abspath(__file__)); R = W + "/amiga/results/ATcadMAX"
def x(*a): subprocess.run(["xdotool", *map(str, a)], check=True, timeout=30)
nap = time.sleep
def move(a, b): x("mousemove", int(a) + 80, int(b) + 90); nap(.2)
def click(a, b): move(a, b); x("mousedown", 1); nap(.14); x("mouseup", 1); nap(.3)
KEYS = dict(zip(' `-=[]\\;\',./', 'space grave minus equal bracketleft bracketright backslash semicolon apostrophe comma period slash'.split()))
SHIFT = dict(zip('~!@#$%^&*()_+{}|:"<>?', '`1234567890-=[]\\;\',./'))
def key(k, sh=False):
    if sh: x("keydown", "Shift_L"); nap(.05)
    x("keydown", k); nap(.08); x("keyup", k)
    if sh: x("keyup", "Shift_L")
    nap(.07)
def text(s):
    for c in s:
        if c in SHIFT: key(KEYS.get(SHIFT[c], SHIFT[c]), True)
        else: key(KEYS.get(c, c.lower()), c.isupper())
def choose(a, b): move(115, 23); nap(.2); click(a, b)
TOOL = dict(line=(10,46), poly=(10,66), rect=(10,86), circle=(10,106), text=(10,126), dimh=(10,146), dimv=(10,166), explode=(10,186),
 move=(1268,46), copy=(1268,66), mirror=(1268,86), scale=(1268,106), rotate=(1268,126), chlayer=(1268,146), stretch=(1268,166),
 clearall=(1268,206), deltype=(1268,226), delbox=(1268,246), dellayer=(1268,266), gridon=(1268,306), gridoff=(1268,326),
 open=(10,22), save=(31,22), syminsert=(70,22), symsave=(91,22), normal=(128,22), autozoom=(150,22), winzoom=(190,22), redraw=(211,22),
 textfmt=(491,22), dimfmt=(511,22))
def fname(n):
    click(128, 127); x("keydown", "Super_R"); nap(.1); key("x"); x("keyup", "Super_R"); nap(.2); text(n); click(68, 143); nap(1.2)
for line in open(sys.argv[1]):
    c, _, a = line.strip().partition(" ")
    if not c or c.startswith("#"): continue
    if c in TOOL and c not in ("save", "open", "symsave", "syminsert"): choose(*TOOL[c]); nap(.3)
    elif c == "rmenu": X, Y = a.split(); move(X, Y); x("mousedown", 3); nap(1.0); subprocess.run(["import", "-window", "root", "-crop", "1280x720+80+90", "+repage", f"{W}/amiga/shots/menu.png"], check=True); x("mouseup", 3); nap(.5)
    elif c == "menu":
        a1, b1, a2, b2 = map(int, a.split()); move(a1, b1); x("mousedown", 3); nap(.8); move(a1, b2); move(a2, b2); nap(.4); x("mouseup", 3); nap(.6)
    elif c == "clear": choose(*TOOL["clearall"]); nap(.6); click(584, 367); nap(.6)
    elif c == "base": choose(*TOOL["line"]); nap(.3); [(click(1187,695), text(X), key("Return"), nap(.15), text(Y), key("Return"), nap(.25)) for X,Y in (("100","100"),("200","150"))]
    elif c == "layer": choose(250 + 20 * int(a), 22)
    elif c == "p":
        click(1187, 695); X, Y = a.split(); text(X); key("Return"); nap(.15); text(Y); key("Return"); nap(.25)
    elif c == "c": click(*a.split())
    elif c == "t": text(a); key("Return"); nap(.3)
    elif c == "type": text(a)
    elif c == "key": key(a)
    elif c == "save":
        t0 = time.time(); choose(*TOOL["save"]); nap(1); fname(a); nap(1.5)
        ok = os.path.exists(f"{R}/{a}") and os.path.getmtime(f"{R}/{a}") > t0 - 1
        print(a, "saved" if ok else "NOT SAVED")
        if not ok: subprocess.run(["import", "-window", "root", "-crop", "1280x720+80+90", "+repage", f"{W}/amiga/shots/fail.png"]); sys.exit(1)
    elif c == "open": choose(*TOOL["open"]); nap(1); fname(a); nap(1.5)
    elif c == "symsave": choose(*TOOL["symsave"]); nap(.4)
    elif c == "syminsert": choose(*TOOL["syminsert"]); nap(.4)
    elif c == "fname": nap(.8); fname(a)
    elif c == "s": nap(float(a))
    elif c == "shot":
        nap(.8); subprocess.run(["import", "-window", "root", "-crop", "1280x720+80+90", "+repage", f"{W}/amiga/shots/{a}.png"], check=True, timeout=30)
    else: sys.exit("unknown step " + line)
