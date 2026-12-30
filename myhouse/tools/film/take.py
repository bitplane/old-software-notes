#!/usr/bin/env python3
"""Do the drawing on :368 and keep a still (and the real pointer shape) for every step.
usage (in the box): python3 -I take.py OUTDIR     writes OUTDIR/events.json, f*.png, c*.png"""
import ctypes as C, hashlib, json, os, subprocess, sys, time
from PIL import Image
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True); os.environ["DISPLAY"] = ":368"
X = C.CDLL("libX11.so.6"); XF = C.CDLL("libXfixes.so.3")
class XImage(C.Structure):
    _fields_ = [("width", C.c_int), ("height", C.c_int), ("xoffset", C.c_int), ("format", C.c_int), ("data", C.c_void_p),
                ("byte_order", C.c_int), ("unit", C.c_int), ("bit_order", C.c_int), ("pad", C.c_int), ("depth", C.c_int),
                ("bpl", C.c_int), ("bpp", C.c_int)]
class Cur(C.Structure):
    _fields_ = [("x", C.c_short), ("y", C.c_short), ("width", C.c_ushort), ("height", C.c_ushort), ("xhot", C.c_ushort),
                ("yhot", C.c_ushort), ("serial", C.c_ulong), ("pixels", C.POINTER(C.c_ulong))]
X.XOpenDisplay.restype = C.c_void_p; X.XDefaultRootWindow.restype = C.c_ulong; X.XDefaultRootWindow.argtypes = [C.c_void_p]
X.XGetImage.restype = C.POINTER(XImage)
X.XGetImage.argtypes = [C.c_void_p, C.c_ulong, C.c_int, C.c_int, C.c_uint, C.c_uint, C.c_ulong, C.c_int]
XF.XFixesGetCursorImage.restype = C.POINTER(Cur); XF.XFixesGetCursorImage.argtypes = [C.c_void_p]
dpy = X.XOpenDisplay(None); root = X.XDefaultRootWindow(dpy)
def raw():
    p = X.XGetImage(dpy, root, 0, 0, 1152, 648, 0xffffffff, 2); i = p.contents
    d = C.string_at(i.data, i.bpl * i.height); X.XFree(C.c_void_p(i.data)); X.XFree(C.cast(p, C.c_void_p)); return d
frames, cursors, events = {}, {}, []
def save_frame(d):
    h = hashlib.md5(d).hexdigest()
    if h not in frames:
        frames[h] = f"f{len(frames):04d}.png"
        Image.frombuffer("RGB", (1152, 648), d, "raw", "BGRX", 1152 * 4, 1).save(f"{OUT}/{frames[h]}", compress_level=1)
    return frames[h]
def cursor():
    c = XF.XFixesGetCursorImage(dpy).contents; n = c.width * c.height
    b = bytearray()
    for k in range(n): b += (c.pixels[k] & 0xffffffff).to_bytes(4, "little")
    h = hashlib.md5(bytes(b)).hexdigest()
    if h not in cursors:
        name = f"c{len(cursors):02d}.png"
        Image.frombuffer("RGBa", (c.width, c.height), bytes(b), "raw", "BGRa", 0, 1).convert("RGBA").save(f"{OUT}/{name}")
        cursors[h] = [name, c.xhot, c.yhot]
    X.XFree(C.cast(C.pointer(c), C.c_void_p)) if False else None
    return cursors[h]
def settle(least=0.6, most=8.0):
    t = time.time(); time.sleep(least); a = raw()
    while time.time() - t < most:
        time.sleep(0.4); b = raw()
        if a == b: return a
        a = b
    return a
def xdo(*a): subprocess.run(["xdotool", *map(str, a)], check=True, timeout=30)
pos = [576, 400]
def rec(kind, least=0.6, **kw):
    d = settle(least)
    events.append(dict(t=kind, img=save_frame(d), cur=cursor(), pos=list(pos), **kw))
def line(i): events.append(dict(t="line", id=i, img=save_frame(settle(0.3)), cur=cursor(), pos=list(pos)))
def at(f): events.append(dict(t="at", f=f))
def view(r, over=0.9): events.append(dict(t="view", r=r, over=over))
def hold(s): events.append(dict(t="hold", s=s))
def move(x, y, least=0.5): pos[:] = [x, y]; xdo("mousemove", x, y); rec("move", least)
def click(x=None, y=None, b=1, least=1.0):
    if x is not None: move(x, y)
    xdo("click", b); rec("click", least)
def dbl(x, y): move(x, y); xdo("click", "--repeat", 2, "--delay", 80, 1); rec("click", 0.7)
def key(k, least=0.9, show=None): xdo("key", k); rec("key", least, label=show or k)
def typ(s):
    for ch in s: xdo("type", "--delay", 30, ch); rec("type", 0.25)
def field(x, y, s): dbl(x, y); typ(s)
def drag(a, b, n=14):
    move(*a); xdo("mousedown", 1); rec("down", 0.6)
    for k in range(1, n + 1):
        u = k / n; u = u * u * (3 - 2 * u)
        x, y = round(a[0] + (b[0] - a[0]) * u), round(a[1] + (b[1] - a[1]) * u)
        pos[:] = [x, y]; xdo("mousemove", x, y); rec("drag", 0.35)
    for dx in (-1, 0): xdo("mousemove", b[0] + dx, b[1]); time.sleep(0.6)
    pos[:] = list(b); xdo("mouseup", 1); rec("click", 1.6)


def redraw(): xdo("key", "F6"); time.sleep(1.2); rec("key", 0.6, label="redraw")
def wait(s): time.sleep(s)
def palwin():
    return subprocess.run(["xdotool", "search", "--onlyvisible", "--name", "Biblio"], capture_output=True, text=True).stdout.split()
def pal(x, y):
    for w in palwin(): xdo("windowmove", w, x, y)
    time.sleep(1.5)
def still(): rec("key", 0.8, label="still")
FULL=[0,0,1152]; BIG=[106,62,1040]; PLAN=[240,168,700]; MENU=[0,22,900]; SIZE=[150,190,800]; DOORS=[432,243,720]; TABS=[0,243,720]; TOP=[180,0,800]
def conc(y): click(145, 36, least=1.2); click(170, y, least=1.2) if y in (159, 182, 421) else move(170, y, 1.0)
def sub(y, x, y2): click(145, 36, least=1.2); move(170, y, 1.2); move(x, y, 0.8); click(x, y2, least=1.8)
def size(x, y, s): dbl(x, y); typ(s); key("Return", 1.0, "Return")
def spot(a, b): click(*a, least=1.4); move(*b, least=0.8); click(least=2.0)
def turn(n, dx, dy=0, x=420, y=400):
    for k in range(n):
        xdo("mousemove", x, y); xdo("mousedown", 1); time.sleep(0.15); xdo("mousemove", x + dx, y + dy); time.sleep(0.25); xdo("mouseup", 1)
        pos[:] = [x + dx, y + dy]; rec("turn", 0.35); LOWS.append(low())
        x += dx; y += dy
LOWS = []
def low():
    d = raw(); sky = d[(100*1152+20)*4:(100*1152+20)*4+3]
    for y in range(641, 200, -1):
        row = d[(y*1152+60)*4:(y*1152+1090)*4]
        if row[0::4] != sky[0:1]*1030 or row[1::4] != sky[1:2]*1030 or row[2::4] != sky[2:3]*1030: return y
    return 0
def pan(dy):
    move(600, 450, 0.8); xdo("mousedown", 1); time.sleep(0.3)
    for k in (1, 2): xdo("mousemove", 600, 450 + dy * k // 2); time.sleep(0.4)
    xdo("mouseup", 1); pos[:] = [600, 450 + dy]; rec("key", 3.0, label="pan"); print("bottom after pan", low())
def drawing():
    line("04"); view(FULL, 0); at(.12); move(600, 330); view(MENU); at(.3); click(145, 36, least=1.2); at(.45); move(170, 113, 1.2); at(.6); move(345, 113); at(.7); click(345, 137, least=2.0)
    line("05"); view(FULL); at(.02); click(200, 230); move(470, 430); at(.3); key("x", 1.0, "X"); view(TABS); at(.45); typ("800"); at(.62); key("Tab", 0.8, "Tab"); typ("-600"); at(.82); key("Return", 2.5, "Return"); key("Escape", 1.0, "Esc")
    line("06"); view(FULL); at(.2); key("ctrl+e", 2.5, "Ctrl+E"); redraw(); view(PLAN, 1.2); move(580, 370)
    line("07"); view(MENU); at(.25); click(145, 36, least=1.2); at(.35); move(170, 514, 1.0); move(343, 514, 0.8); move(343, 538, 1.0); move(500, 538, 0.8); click(least=1.8); view(PLAN, 0.8); at(.65); click(342, 191); click(823, 191); move(700, 460, 0.8); click(least=1.8)
    line("08"); view(PLAN); at(.05); key("Escape", 0.8, "Esc"); sub(514, 343, 538) if False else None; click(145, 36, least=1.2); move(170, 514, 1.0); move(343, 514, 0.6); move(343, 538, 0.8); move(500, 538, 0.6); click(500, 561, least=1.6); click(823, 191); click(823, 553); move(760, 370, 0.8); click(least=1.8); key("Escape", 0.8, "Esc"); redraw()
    line("09"); view(MENU); at(.02); sub(113, 345, 113); view(PLAN, 0.8); at(.45); click(638, 194); at(.7); click(638, 550, least=2.0); key("Escape", 0.8, "Esc"); redraw()
    line("10"); view(MENU); at(.02); click(145, 36, least=1.2); click(170, 182, least=1.5); pal(940, 200); still(); view(DOORS); at(.45); click(980, 449, least=1.8); at(.65); size(1013, 540, "100"); size(1013, 560, "210")
    line("11"); view(PLAN); at(.02); click(480, 550, least=1.2); move(490, 550); click(least=2.0); at(.62); click(638, 300, least=1.2); move(638, 430); click(least=2.0); key("Escape", 0.8, "Esc"); redraw()
    line("12"); view(MENU); at(.02); click(145, 36, least=1.2); click(170, 159, least=2.0); view(DOORS); at(.25); click(1058, 249, least=1.5); at(.4); size(1013, 540, "100"); at(.6); size(1013, 560, "120"); view(PLAN, 0.8); spot((390, 550), (400, 550))
    line("13"); view(PLAN); at(.0); spot((570, 550), (578, 550)); spot((720, 550), (730, 550)); at(.3); spot((345, 360), (345, 370)); spot((820, 360), (820, 370)); at(.55); spot((720, 194), (730, 194)); spot((450, 194), (460, 194)); key("Escape", 0.8, "Esc"); redraw()
    line("14"); view(FULL); at(.2); click(481, 61, least=3.0); at(.55); click(836, 280, least=2.0); view([270,120,610], 0.8); at(.68); click(415, 301); at(.85); click(706, 267, least=2.5); view(FULL, 0.8); click(836, 71, least=2.5)
    line("15"); view(PLAN); at(.3); view(TABS); click(128, 595, least=2.5); key("ctrl+e", 2.5, "Ctrl+E"); redraw(); view(PLAN, 0.8); at(.5); click(490, 550, least=1.5); at(.65); key("Delete", 2.0, "Del"); redraw(); at(.78); click(145, 36, least=1.2); click(170, 159, least=1.8); view(DOORS, 0.8); size(1013, 540, "100"); size(1013, 560, "120"); view(PLAN, 0.8); spot((480, 550), (490, 550)); key("Escape", 0.8, "Esc"); redraw()
    line("16"); view(TABS); at(.0); click(72, 595, least=2.5); view(MENU, 0.8); at(.45); click(145, 36, least=1.2); move(170, 205, 1.2); move(343, 205, 0.6); move(461, 205, 0.8); move(461, 229, 1.0); move(685, 229, 0.6); click(685, 252, least=1.8); view(PLAN, 0.8); at(.75); click(348, 197); move(600, 400); click(817, 547, least=2.0); key("Escape", 0.8, "Esc"); redraw()
    line("17"); view(MENU); at(.05); click(145, 36, least=1.2); move(170, 313, 1.2); click(345, 313, least=2.5); view(PLAN, 0.8); at(.45); move(560, 330); at(.6); move(500, 260); at(.75); click(480, 235, least=2.5); key("Escape", 0.8, "Esc"); redraw()
    line("18"); view(MENU); at(.02); click(145, 36, least=1.2); move(170, 229, 1.2); move(343, 229, 0.6); move(354, 252, 1.0); move(580, 252, 0.6); click(580, 275, least=1.8); view(PLAN, 0.8); at(.45); click(410, 203); move(500, 240); click(552, 268, least=2.0); key("Escape", 0.8, "Esc"); redraw()
    line("19"); view(MENU); at(.02); click(145, 36, least=1.2); move(170, 367, 1.2); click(345, 367, least=3.0); view(DOORS, 0.8); at(.35); click(1111, 480); click(1111, 480); click(1111, 480); at(.6); click(1111, 516); click(1111, 516); click(1111, 516, least=1.6); at(.85); click(980, 349, least=2.5)
    line("20"); view(DOORS); at(.05); size(1013, 600, "600"); at(.55); view(PLAN, 0.8); move(570, 365); move(582, 371); click(least=2.5); key("Escape", 0.8, "Esc"); redraw()
    line("21"); view(FULL); at(.2); view([0,0,700]); at(.4); move(25, 126, 1.0); at(.65); click(least=3.0); view(FULL, 1.0); wait(12); still()
    line("22"); view(FULL); at(.02); click(660, 19, least=6.0); at(.45); click(505, 43, least=3.0); at(.7); click(471, 166); click(394, 416, least=5.0)
    line("23"); view(FULL); at(.1); move(400, 420); click(74, 43, least=1.5); pan(-10); click(18, 43, least=2.0); move(400, 420); turn(14, 3, 0); 
    line("01"); view(BIG, 0); move(700, 470); turn(30, -3, 0, 700, 470)
    line("02"); view(FULL); turn(22, 3, 0, 340, 470); 
    line("03"); view(FULL); turn(16, 3, 0, 500, 470)
    line("26"); view(BIG); turn(12, -3, 0, 640, 470); move(900, 500); hold(3.0)
    line("24"); view(FULL); at(.0); click(1137, 19, least=3.0); key("Escape", 0.8, "Esc"); redraw(); view([0,0,760], 0.8); at(.45); click(38, 36, least=2.0)
    line("25"); view(FULL); at(.02); click(60, NOMY, least=4.0); view([140,60,880], 0.8); at(.75); key("Return", 4.0, "Return"); redraw()
NOMY = int(os.environ.get("NOMY", "314"))
xdo("mousemove", *pos); time.sleep(0.5)
drawing()
json.dump(events, open(f"{OUT}/events.json", "w"))
print("house bottom while turning: max", max(LOWS)); print("done", len(events), len(frames), len(cursors))
