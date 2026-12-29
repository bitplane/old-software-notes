#!/usr/bin/python3 -I
# drive.py DISPLAY STEP... : keys, mouse and pictures for FS-UAE on a hidden display, run in the box.
#   @text      type the text          Return, Escape, F1 ... one key by its X name     ctrl+x etc.
#   X,Y        move there             X,Y,1 click   X,Y,1,1 double-click   X,Y,3 right click
#   drag:B:X1,Y1:X2,Y2  press button B, move in steps, release (B=3 chooses from Amiga menus)
#   down:B up:B  press / release a button (down:3, move, shot, up:3 pictures a menu)
#   sleep:N    wait                   shot:NAME     picture to shots/NAME.png
import os, subprocess, sys, time
D = ":" + str(int(sys.argv.pop(1))); W = os.path.dirname(os.path.abspath(__file__))
if D in (":0", ":1"): sys.exit("refusing a real desktop")
os.environ["DISPLAY"] = D
KEYS = dict(zip(' `-=[]\\;\',./', 'space grave minus equal bracketleft bracketright backslash semicolon apostrophe comma period slash'.split()))
SHIFT = dict(zip('~!@#$%^&*()_+{}|:"<>?', '`1234567890-=[]\\;\',./'))
def x(*a): subprocess.run(["xdotool", *map(str, a)], check=True, timeout=30)
def nap(s=.08): time.sleep(s if s >= 1 else s * float(os.environ.get("SLOW", "2.5")))
def key(k, shift=False):
    if shift: x("keydown", "Shift_L"); nap(.05)
    x("keydown", k); nap(); x("keyup", k)
    if shift: x("keyup", "Shift_L")
    nap(.06)
def move(px, py): x("mousemove", px, py); time.sleep(.9)
def grab(r="920x680+50+40"):
    return subprocess.run(["import","-window","root","-crop",r,"-depth","8","rgb:-"],check=True,capture_output=True,timeout=60).stdout
MARK = {}
def stable(limit=60):
    t=time.time(); last=grab(); same=0
    while time.time()-t<limit and same<2:
        time.sleep(1.5); cur=grab(); same = same+1 if cur==last else 0; last=cur
for s in sys.argv[1:]:
    if s == "stable": stable(); continue
    if s.startswith("mark:"):
        MARK["r"]="%sx%s+%s+%s"%tuple(s[5:].split(",")[i] for i in (2,3,0,1)); MARK["p"]=grab(MARK["r"]); continue
    if s == "wait":
        t=time.time()
        while time.time()-t<60 and grab(MARK["r"])==MARK["p"]: time.sleep(1)
        if time.time()-t>=60: print("WAIT TIMED OUT", file=sys.stderr)
        time.sleep(1.5); continue
    if s.startswith("@"):
        for c in s[1:]:
            if c in SHIFT: c, sh = SHIFT[c], True
            else: sh = c.isupper()
            key(KEYS.get(c, c.lower()), sh)
    elif s.startswith("sleep:"): nap(float(s[6:]))
    elif s.startswith("down:"): x("mousedown", s[5:]); nap(.3)
    elif s.startswith("up:"): x("mouseup", s[3:]); nap(.3)
    elif s.startswith("shot:"):
        nap(.6); subprocess.run(["import", "-window", "root", f"{W}/shots/{s[5:]}.png"], check=True)
    elif s.startswith("drag:"):
        _, b, a, z = s.split(":"); x1, y1 = map(int, a.split(",")); x2, y2 = map(int, z.split(","))
        move(x1, y1); x("mousedown", b); time.sleep(1.0)
        for i in range(1, 9): x("mousemove", x1 + (x2 - x1) * i // 8, y1 + (y2 - y1) * i // 8); time.sleep(.3)
        time.sleep(1.0)
        time.sleep(1.0); x("mouseup", b); nap(.3)
    elif "," in s:
        px, py, *btn = s.split(","); move(px, py)
        for b in btn: x("mousedown", b); time.sleep(1.0); x("mouseup", b); nap(.15)
    else: key(s)
