"""Drive Drafix in the hidden Hatari, and keep every different picture of the screen, by event."""
import ctypes as C, json, mmap, os, re, struct, subprocess, sys, time
from pathlib import Path
import numpy as np
from PIL import Image
W = Path(__file__).resolve().parent.parent
os.environ["DISPLAY"] = ":330"
x11 = C.CDLL("libX11.so.6"); xt = C.CDLL("libXtst.so.6")
x11.XOpenDisplay.restype = C.c_void_p; x11.XFlush.argtypes = [C.c_void_p]; x11.XSync.argtypes = [C.c_void_p, C.c_int]
xt.XTestFakeRelativeMotionEvent.argtypes = [C.c_void_p, C.c_int, C.c_int, C.c_ulong]
xt.XTestFakeMotionEvent.argtypes = [C.c_void_p, C.c_int, C.c_int, C.c_int, C.c_ulong]
xt.XTestFakeButtonEvent.argtypes = [C.c_void_p, C.c_uint, C.c_int, C.c_ulong]
xt.XTestFakeKeyEvent.argtypes = [C.c_void_p, C.c_uint, C.c_int, C.c_ulong]
x11.XStringToKeysym.restype = C.c_ulong; x11.XKeysymToKeycode.argtypes = [C.c_void_p, C.c_ulong]
D = x11.XOpenDisplay(None)
x11.XDefaultRootWindow.argtypes = [C.c_void_p]; x11.XDefaultRootWindow.restype = C.c_ulong; R = x11.XDefaultRootWindow(D)
x11.XWarpPointer.argtypes = [C.c_void_p, C.c_ulong, C.c_ulong] + [C.c_int] * 6
_f = open(W / "fb/Xvfb_screen0", "rb"); _m = mmap.mmap(_f.fileno(), 0, prot=mmap.PROT_READ)
_h = struct.unpack(">25I", _m[:100]); _off = _h[0] + _h[19] * 12; _bpl = _h[12]
_log = open(W / "hatari.log", "rb")

def ctl(s):
    fd = os.open(W / "hatari.fifo", os.O_WRONLY | os.O_NONBLOCK); os.write(fd, (s + "\n").encode()); os.close(fd)

def peek(a, n=4, tries=400):
    """n bytes at address a, read through the emulator's debugger."""
    _log.seek(0, 2); ctl(f"hatari-debug m b ${a:X}-${a+n:X}"); buf = b""
    pat = b"%08X: ((?:[0-9A-Fa-f]{2} ){%d})" % (a, n)
    for _ in range(tries):
        time.sleep(.004); buf += _log.read(); m = re.search(pat, buf)
        if m: return bytes.fromhex(m[1].decode())
    raise RuntimeError("no answer from Hatari")

def raw(): return struct.unpack(">HH", peek(0x21EC))
def vbl(): return struct.unpack(">I", peek(0x466))[0]

def grab():
    a = np.frombuffer(_m, np.uint8, count=400 * _bpl, offset=_off).reshape(400, -1)[:, :2560]
    return a[:, 1::4] > 127

frames, events = [], []; _last = None; REC = True
def snap():
    global _last
    if not REC: return
    g = grab().copy()
    if _last is None or not np.array_equal(g, _last):
        frames.append(np.packbits(g)); _last = g
        events[-1]["f"].append([len(frames) - 1, vbl()])

def ev(kind, note=""): events.append(dict(kind=kind, note=note, f=[], v=vbl())); snap()
def wait(n):
    """n emulated frames (71 a second), keeping what changes."""
    e = vbl() + n
    while True:
        v = vbl(); snap()
        if v >= e: return
def settle(quiet=25, most=2500):
    s = t = vbl(); k = len(frames)
    while True:
        v = vbl(); snap()
        if len(frames) != k: k = len(frames); t = v
        if v - t >= quiet: return
        if v - s > most: print("  ! still busy"); return

def rel(dx, dy):
    x11.XWarpPointer(D, 0, R, 0, 0, 0, 0, 320, 200); xt.XTestFakeRelativeMotionEvent(D, dx, dy, 0); x11.XSync(D, 0)

def goto(rx, ry, note="", step=8):
    """Move the Atari pointer to raw (rx, ry) along an eased line."""
    ev("move", note); x0, y0 = x, y = raw(); d = max(abs(rx - x0), abs(ry - y0)); n = max(1, round(1.4 * d / step))
    for i in range(1, n + 1):
        u = i / n; u = u * u * (3 - 2 * u)
        dx, dy = round(x0 + (rx - x0) * u) - x, round(y0 + (ry - y0) * u) - y
        if dx or dy: rel(dx, dy)
        x, y = raw(); snap()
    for _ in range(40):
        x, y = raw(); snap()
        if (x, y) == (rx, ry): break
        rel(rx - x, ry - y); wait(2)
    else: print("  ! pointer", raw(), "wanted", rx, ry, note)
    wait(5)

def press(b=1, note="", hold=9, after=20):
    """b: 1 left, 3 right, 2 both together."""
    ev("press" + str(b), note)
    bs = (1, 3) if b == 2 else (b,)
    for q in bs: xt.XTestFakeButtonEvent(D, q, 1, 0)
    x11.XSync(D, 0); wait(hold)
    for q in bs: xt.XTestFakeButtonEvent(D, q, 0, 0)
    x11.XSync(D, 0); settle(after)

NAMES = {" ": "space", ",": "comma", ".": "period", "-": "minus", "/": "slash", "\n": "Return", "\b": "BackSpace", "'": "apostrophe"}
def typ(s, note="", gap=8):
    ev("type", note or s.strip())
    for ch in s:
        k = x11.XKeysymToKeycode(D, x11.XStringToKeysym(NAMES.get(ch, ch.lower()).encode())); sh = ch.isupper()
        shc = x11.XKeysymToKeycode(D, x11.XStringToKeysym(b"Shift_L"))
        if sh: xt.XTestFakeKeyEvent(D, shc, 1, 0); x11.XSync(D, 0); wait(2)
        xt.XTestFakeKeyEvent(D, k, 1, 0); x11.XSync(D, 0); wait(5)
        xt.XTestFakeKeyEvent(D, k, 0, 0); x11.XSync(D, 0); wait(2)
        if sh: xt.XTestFakeKeyEvent(D, shc, 0, 0); x11.XSync(D, 0)
        wait(gap if ch != "\b" else 2)
    settle(20)

def cue(name): ev("cue", name)
def shot(name): Image.fromarray(grab()).save(W / "shots" / f"{name}.png")
def menu(sx, sy, note=""): goto(sx // 2 + 1, sy // 2 + 1, note); press(1, note)
def dump(name):
    np.savez_compressed(W / "takes" / f"{name}.npz", f=np.array(frames, np.uint8)); (W / "takes" / f"{name}.json").write_text(json.dumps(events))
def savestate(name):
    p = W / "state.sav"
    if p.exists(): p.unlink()
    ctl("hatari-shortcut savemem"); s = -1
    for _ in range(200):
        time.sleep(.1)
        if p.exists():
            if p.stat().st_size == s and s > 400000: break
            s = p.stat().st_size
    (W / "takes" / f"{name}.sav").write_bytes(p.read_bytes())

TOP = dict(File=56, Params=116, Display=180, Draw=236, Erase=300, Modify=355, Group=420, Copy=476, Check=540, Mask=596)
ROW = {
 "Params": dict(Layer=78, Project=139, Units=195, Scale=255, Sheet=315, Grids=375, Font=437, Dimens=492, Color=555),
 "Draw": dict(Ptmark=68, Note=128, ArcCir=190, Line=250, Shape=316, Symbol=374, Dimen=432, Hatch=493),
 "Group": dict(Clear=75, Item=130, Region=188, Path=250, Save=310),
 "Display": dict(zip("Reset Redraw Zoom Pan Last Save Recall Full Extent".split(), (75,128,192,250,310,368,430,490,555))),
 "Modify": dict(zip("Layer Pen Lintyp Stretch Bevel Round Trim Symbol Shape".split(), (75,135,190,252,312,372,430,490,550))),
 "Mask": dict(zip("Clear Item Group Region Layer".split(), (72,130,192,250,312))),
 "Copy": dict(Align=75, Mirror=130, Move=190, Rotate=250, Scale=315),
}
SUB = {
 "Dimens": dict(zip("Lengths Termtyp Centyp Txtsize Txtang Txtloc".split(), (82,142,198,262,324,380))),
 "Trim": dict(zip("Edge Intsect Divide Break Channel".split(), (84,140,200,260,320))),
 "Hatch": dict(Build=87, Pattrn=142, Angle=206, Space=266),
 "Grids": dict(zip("On/Off Origin Aspect Lock Hilite Dot Curlock".split(), (82,142,204,262,322,386,442))),
 "ArcCir": dict(zip("3ptArc 2ptArc Cen2pt Circle 2ptCir Offset Parato".split(), (80,140,200,260,320,380,440))),
 "Line": dict(zip("Single Double Tanto Perpto Parato Offset Angto".split(), (83,143,207,264,323,383,447))),
 "Shape": dict(zip("Box Poly Ellipse Path Fill Close Undo".split(), (84,140,203,260,320,383,440))),
 "Note": dict(zip("Enter Align Angle Height Just Font".split(), (84,145,204,260,320,380))),
 "Dimen": dict(zip("Angle Horiz Vert Parlel Rotate Contin RadDia Ordin Leader Cenlin".split(), (84,135,183,235,288,339,391,447,495,547))),
}
OPEN = [None, None]
def M(a, b=None, c=None):
    """Menu words, clicked only as far as they aren't open yet."""
    if OPEN[0] != a: menu(TOP[a], 6, a); OPEN[:] = [a, None]
    if b and OPEN[1] != b: menu(ROW[a][b], 16, b); OPEN[1] = b if c or b in SUB else None
    if c: menu(SUB[b][c], 26, c)
SC = [0.0875, 140, 80]   # drawing units to a raw step, and the raw place of 0,0
def P(x, y, b=1, note=""):
    goto(round(SC[1] + x / SC[0]), round(SC[2] - y / SC[0]), note or f"{x},{y}"); press(b, note or f"{x},{y}") if b else None
def cancel(): press(3, "end", hold=22)
def row(n, note=""): goto(50, round((47 + 8 * n) / 2.5), note); press(1, note)
def clear(n=30): typ("\b" * n, "clear")

def scope(w, note=""): menu(dict(All=84, Group=144, Region=200, Item=260)[w], 26, w)
def circle(r, *at):
    M("Draw", "ArcCir", "Circle"); press(2, "SetRad"); typ(f"{r}\n")
    for p in at: P(*p); press(1, "Accept")
    cancel()
