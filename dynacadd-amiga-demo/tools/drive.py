#!/usr/bin/python3 -I
# drive.py DISPLAY STEP... : keys, mouse and pictures for FS-UAE on a hidden display, run in the box.
#   @text      type the text          Return, Escape, F1 ... one key by its X name     ctrl+x etc.
#   X,Y        move there             X,Y,1 click   X,Y,1,1 double-click   X,Y,3 right click
#   drag:B:X1,Y1:X2,Y2  press button B, move in steps, release (B=3 chooses from Amiga menus)
#   sleep:N    wait                   shot:NAME     picture to shots/NAME.png
import os, subprocess, sys, time
D = ":" + str(int(sys.argv.pop(1))); W = os.path.dirname(os.path.abspath(__file__))
if D in (":0", ":1"): sys.exit("refusing a real desktop")
os.environ["DISPLAY"] = D
KEYS = dict(zip(' `-=[]\\;\',./', 'space grave minus equal bracketleft bracketright backslash semicolon apostrophe comma period slash'.split()))
SHIFT = dict(zip('~!@#$%^&*()_+{}|:"<>?', '`1234567890-=[]\\;\',./'))
def x(*a): subprocess.run(["xdotool", *map(str, a)], check=True, timeout=30)
def nap(s=.08): time.sleep(s)
def key(k, shift=False):
    if shift: x("keydown", "Shift_L"); nap(.05)
    x("keydown", k); nap(); x("keyup", k)
    if shift: x("keyup", "Shift_L")
    nap(.06)
def move(px, py): x("mousemove", px, py); nap(.15)
def typ(t):
    for c in t:
        if c in SHIFT: c, sh = SHIFT[c], True
        else: sh = c.isupper()
        key(KEYS.get(c, c.lower()), sh)
for s in sys.argv[1:]:
    if s.startswith("p:"): key("Return"); nap(.9); typ(s[2:]); key("Return"); nap(1)
    elif s.startswith("at:"):
        X, Y = map(float, s[3:].split(",")[:2]); b = s[3:].split(",")[2:]
        move(round(300 + 58 * X), round(693 - 56 * Y)); nap(.3)
        for q in b or ["1"]: x("mousedown", q); nap(.15); x("mouseup", q); nap(.5)
    elif s.startswith("cmd:"): typ(s[4:] + " "); nap(1)
    elif s.startswith("sheet:"):
        n, l = s[6:].split(":"); subprocess.run([W + "/sheet.sh", n, *l.split(",")], check=True, timeout=30)
    elif s.startswith("@"):
        for c in s[1:]:
            if c in SHIFT: c, sh = SHIFT[c], True
            else: sh = c.isupper()
            key(KEYS.get(c, c.lower()), sh)
    elif s.startswith("sleep:"): nap(float(s[6:]))
    elif s.startswith("shot:"):
        nap(.6); subprocess.run(["import", "-window", "root", f"{W}/shots/{s[5:]}.png"], check=True)
    elif s.startswith("amiga:"):
        x("keydown", "Super_R"); nap(.2); key(s[6:]); x("keyup", "Super_R"); nap(.2)
    elif s.startswith("down:"): x("mousedown", s[5:]); nap(.4)
    elif s.startswith("up:"): x("mouseup", s[3:]); nap(.3)
    elif s.startswith("drag:"):
        _, b, a, z = s.split(":"); x1, y1 = map(int, a.split(",")); x2, y2 = map(int, z.split(","))
        move(x1, y1); x("mousedown", b); nap(.3)
        for i in range(1, 9): move(x1 + (x2 - x1) * i // 8, y1 + (y2 - y1) * i // 8)
        nap(.3); x("mouseup", b); nap(.3)
    elif "," in s:
        px, py, *btn = s.split(","); move(px, py)
        for b in btn: x("mousedown", b); nap(.12); x("mouseup", b); nap(.15)
    else: key(s)
