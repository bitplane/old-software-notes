#!/usr/bin/env python3
"""Do the drawing on :316 and keep a still (and the real pointer shape) for every step.
usage (in the box): python3 -I take.py OUTDIR     writes OUTDIR/events.json, f*.png, c*.png"""
import ctypes as C, hashlib, json, os, subprocess, sys, time
from PIL import Image
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True); os.environ["DISPLAY"] = ":316"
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
    p = X.XGetImage(dpy, root, 0, 0, 960, 540, 0xffffffff, 2); i = p.contents
    d = C.string_at(i.data, i.bpl * i.height); X.XFree(C.c_void_p(i.data)); X.XFree(C.cast(p, C.c_void_p)); return d
frames, cursors, events = {}, {}, []
def save_frame(d):
    h = hashlib.md5(d).hexdigest()
    if h not in frames:
        frames[h] = f"f{len(frames):04d}.png"
        Image.frombuffer("RGB", (960, 540), d, "raw", "BGRX", 960 * 4, 1).save(f"{OUT}/{frames[h]}", compress_level=1)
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
pos = [480, 300]
def rec(kind, least=0.6, **kw):
    d = settle(least)
    events.append(dict(t=kind, img=save_frame(d), cur=cursor(), pos=list(pos), **kw))
def line(i): events.append(dict(t="line", id=i))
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

FULL = [0, 0, 960]; HOUSE = [227, 156, 480]; DLG = [192, 108, 576]; TOPH = [200, 0, 640]
LIBV = [55, 135, 640]; DRAGV = [0, 160, 660]; ROOMV = [272, 164, 400]
def menu(x, item_y, item_x): click(x, 11); click(item_x, item_y, least=1.6)

def newroom(name, w, wi, h, col_y):
    click(491, 35, least=1.8); view(DLG)
    typ(name); field(499, 216, w)
    if wi: field(532, 216, wi)
    field(499, 242, h); click(372, col_y); click(373, 408, least=1.8)

def door(swing, p, first=False):
    click(435, 35, least=1.8); view(DLG)
    if first: click(405, 229)
    click(381, 411, least=1.6); click(swing, 246); click(399, 382, least=1.6)
    view(HOUSE, 0.7); move(*p); key("Return", 1.8)

def window(p, size=None):
    click(415, 35, least=1.8); view(DLG)
    if size: field(529, 195, size[0]); field(529, 222, size[1])
    click(381, 402, least=1.6); view(HOUSE, 0.7); move(*p); key("Return", 1.8)

def place(menu_y, item, ref, dest, v=True):
    view(FULL, 0.6); menu(482, menu_y, 497); view(DLG, 0.5); click(*item); click(394, 354, least=1.6)
    view(LIBV if v else FULL, 0.7); click(*ref); click(*dest); key("Return", 1.6)

xdo("mousemove", *pos); rec("move")
line("01"); view(FULL, 0); at(.55); move(600, 330); at(.8); move(300, 200)
line("02"); at(.6); move(120, 80); at(.82); click(15, 11)
line("03"); at(.0); click(34, 31, least=2.0); view(DLG); at(.75); key("Return", 1.8)
line("04"); view(DLG); at(.05); typ("bunkhouse"); at(.3); click(429, 292); at(.62); click(429, 357); at(.85); click(391, 396, least=1.8)
line("05"); view(DLG); at(.05); click(403, 295); at(.6); click(398, 376, least=1.8)
line("06"); view(DLG); at(.33); key("Return", 1.8); view(FULL); at(.62); move(299, 186); at(.85); key("Return", 1.4)
line("07"); view(HOUSE); at(.45); key("Right", 1.4); view(DLG, 0.6); at(.7); typ("28"); at(.9); key("Return", 1.6); view(HOUSE, 0.6)
line("08"); at(.0); key("Down", 1.4); typ("16"); at(.25); key("Return", 1.6); at(.5); key("Left", 1.4); typ("28"); at(.8); key("Return", 1.6)
line("09"); at(.1); key("Up", 1.4); at(.65); key("Return", 2.2)
line("10"); view(DLG, 0.8); at(.7); key("Return", 2.0); view(HOUSE, 0.8)
line("11"); view(FULL); at(.3); move(491, 35); at(.62); click(least=2.0); view(DLG); at(.9); key("Return", 2.0)
line("12"); view(DLG); at(.05); typ("bunks"); at(.3); field(499, 216, "9"); at(.5); field(499, 242, "15"); at(.75); click(372, 343); at(.9); click(373, 408, least=2.0)
line("13"); view(DRAGV); at(.25); move(20, 330); at(.45); drag((20, 330), (324, 208)); view(HOUSE, 0.8)
line("14"); view(FULL, 0.7); at(.0); newroom("bunks", "9", None, "15", 343); view(DRAGV, 0.7); at(.6); drag((20, 330), (536, 203)); view(HOUSE, 0.8)
line("15"); view(FULL, 0.7); newroom("wash", "8", "4", "6", 324)
line("16"); view(DRAGV, 0.7); at(.1); drag((15, 435), (427, 203)); view(HOUSE, 0.8)
line("17"); view(TOPH); at(.15); move(511, 35, 1.5); at(.35); click(least=2.5); view(HOUSE, 1.2); at(.75); move(467, 320)
line("18"); view(FULL, 0.7); at(.05); click(435, 35, least=1.8); view(DLG); click(405, 229); at(.45); field(577, 163, "36"); at(.9); click(381, 411, least=1.8)
line("19"); view(DLG); at(.2); click(486, 246); click(399, 382, least=1.6); at(.45); view(HOUSE, 0.8); at(.6); move(467, 375); at(.85); key("Return", 2.0)
line("20"); view(FULL, 0.6); door(381, (415, 334)); view(FULL, 0.6); door(432, (519, 334))
line("21"); view(FULL, 0.6); door(486, (450, 266))
line("22"); view(FULL, 0.6); at(.0); window((359, 189), ("48", "36"))
line("23"); view(FULL, 0.6); window((575, 189))
line("24"); view(FULL, 0.6); window((467, 189), ("24", "24"))
line("25"); view(FULL, 0.6); at(.35); click(482, 11); at(.7); click(497, 65, least=1.6); view(DLG); at(.85); click(396, 251); click(394, 354, least=1.6)
line("26"); view(LIBV); at(.3); click(80, 409); at(.55); click(308, 214); at(.85); key("Return", 1.8)
line("27"); place(65, (396, 251), (80, 409), (308, 330))
line("28"); place(65, (396, 251), (80, 409), (523, 214)); place(65, (396, 251), (80, 409), (523, 296))
line("29"); place(82, (397, 251), (95, 405), (476, 213)); view(HOUSE, 0.8)
line("30"); place(82, (379, 290), (110, 416), (433, 210), False); place(82, (399, 277), (110, 421), (422, 244), False); view(ROOMV, 0.8)
line("31"); place(65, (399, 212), (97, 414), (439, 293)); view(HOUSE, 0.8)
line("32"); view(HOUSE); at(.2); move(348, 232); at(.4); move(395, 232); at(.7); move(467, 315); at(.9); move(600, 420)
line("33"); view(FULL, 0.8); at(.05); click(52, 11); click(76, 176, least=2.0); view(DLG, 0.8); at(.85); key("Return", 2.0)
line("34"); view(FULL, 0.6); at(.05); click(52, 11); click(87, 31, least=2.0); view(DLG, 0.8); at(.5); click(441, 266); at(.85); click(416, 359, least=2.5)
line("35"); view(HOUSE, 1.0); at(.1); move(700, 440); hold(3.0)
json.dump(events, open(f"{OUT}/events.json", "w"))
import shutil
last = [e for e in events if "img" in e][-1]; shutil.copy(f"{OUT}/{last['img']}", f"{OUT}/final.png")
print("done", len(events), len(frames), len(cursors))
