# cam.py : drive Real 3D on the hidden display and photograph every step of the pointer (stop motion).
# A scene is a list of steps. Each pointer step waits until the Amiga has redrawn, so a busy machine cannot make it stutter.
import ctypes as C, json, math, os, subprocess, sys, time
from PIL import ImageGrab, Image, ImageChops
W = os.path.dirname(os.path.abspath(__file__)); D = ":345"
os.environ["DISPLAY"] = D
X = C.CDLL("libX11.so.6"); T = C.CDLL("libXtst.so.6")
X.XOpenDisplay.restype = C.c_void_p; X.XStringToKeysym.restype = C.c_ulong
X.XKeysymToKeycode.argtypes = [C.c_void_p, C.c_ulong]; X.XSync.argtypes = [C.c_void_p, C.c_int]
T.XTestFakeMotionEvent.argtypes = [C.c_void_p, C.c_int, C.c_int, C.c_int, C.c_ulong]
T.XTestFakeButtonEvent.argtypes = [C.c_void_p, C.c_uint, C.c_int, C.c_ulong]
T.XTestFakeKeyEvent.argtypes = [C.c_void_p, C.c_uint, C.c_int, C.c_ulong]
dp = X.XOpenDisplay(D.encode())
import mmap, struct
import numpy as np
class Fb:                                  # Xvfb -fbdir: its picture is a file in memory, so a look at it costs next to nothing
    def __init__(s):
        s.f = open(W + "/fb/Xvfb_screen0", "rb"); s.m = mmap.mmap(s.f.fileno(), 0, prot=mmap.PROT_READ); h = struct.unpack(">25I", s.m[:100])
        s.a = np.ndarray((h[5], h[12] // 4, 4), np.uint8, s.m, h[0] + h[19] * 12)
fb = None
class Pic:
    def __init__(s, a): s.a = a; s.b = a.tobytes()
    def tobytes(s): return s.b
    def rgb(s): return s.a[:, :, 2::-1].tobytes()
    def save(s, p): Image.frombytes("RGB", (1024, 768), s.rgb()).save(p)
def grab():
    global fb
    if fb is None: fb = Fb()
    return Pic(fb.a[:768, :1024].copy())
NAMES = {" ": "space", "-": "minus", ".": "period", ",": "comma"}
class Cam:
    def __init__(s, name=None, film=False):
        s.film = film; s.pos = [500, 380]; s.last = None; s.ev = []; s.n = 0; s.name = name; s.p = None
        if film:
            os.makedirs(W + "/takes", exist_ok=True)
            s.p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr0", "-s", "1024x768", "-r", "30", "-i", "-",
                "-c:v", "libx264rgb", "-preset", "ultrafast", "-crf", "0", "-g", "30", "-threads", "2", f"{W}/takes/{name}.mkv"], stdin=subprocess.PIPE)
    def put(s, im, kind="f", v=1):          # f: one picture; h: a hold of weight v (stretched to the words)
        if s.film:
            s.p.stdin.write(im.b); s.ev.append([kind, s.n, v]); s.n += 1
        s.last = im
    def seg(s, i): print(i, s.n, time.strftime("%T"), flush=True); s.ev.append(["seg", s.n, i]); s.film and json.dump(s.ev, open(f"{W}/takes/{s.name}.json", "w"))
    def hold(s, v=1): s.put(grab(), "h", v)
    def xy(s, x, y): T.XTestFakeMotionEvent(dp, -1, int(round(x)), int(round(y)), 0); X.XSync(dp, 0)
    def to(s, x, y, pace=1.0):
        x0, y0 = s.pos; L = math.hypot(x - x0, y - y0)
        if not s.film:
            for i in range(1, 7): s.xy(x0 + (x - x0) * i / 6, y0 + (y - y0) * i / 6); time.sleep(.02)
            time.sleep(.08)
        elif L > .5:
            n = max(5, int((6 + 1.75 * math.sqrt(L)) * pace))
            for i in range(1, n + 1):
                t = i / n; e = t * t * (3 - 2 * t); s.xy(x0 + (x - x0) * e, y0 + (y - y0) * e)
                t0 = time.time(); im = grab()
                while time.time() - t0 < .07 and s.last and im.tobytes() == s.last.tobytes(): time.sleep(.008); im = grab()
                time.sleep(.015); s.put(grab())
        s.pos = [x, y]
    def btn(s, b, down): T.XTestFakeButtonEvent(dp, b, int(down), 0); X.XSync(dp, 0)
    def settle(s, quiet=.5, most=6, first=.25):
        time.sleep(first); a = grab(); t0 = tq = time.time()
        while time.time() - t0 < most and time.time() - tq < quiet:
            time.sleep(.08); b = grab()
            if b.tobytes() != a.tobytes(): a = b; tq = time.time(); s.film and s.put(b)
        return a
    def click(s, x=None, y=None, b=1, w=1, pace=1.0, most=2.5):
        if x is not None: s.to(x, y, pace)
        if s.film:
            for _ in range(3): s.put(grab())
        time.sleep(.3); s.btn(b, 1); time.sleep(.2); s.btn(b, 0); s.settle(.45, most); s.hold(w)
    def menu(s, *pts, w=1):                 # hold the right button through the points; let go on the last
        s.to(*pts[0]); time.sleep(.3); s.btn(3, 1); time.sleep(.8); s.film and s.hold(.5)
        for p in pts[1:]: s.to(*p, 1.2); time.sleep(.35); s.film and s.hold(.4)
        time.sleep(.3); s.btn(3, 0); s.settle(.6, 4); s.hold(w)
    def k1(s, ks, down): T.XTestFakeKeyEvent(dp, X.XKeysymToKeycode(dp, X.XStringToKeysym(ks.encode())), int(down), 0); X.XSync(dp, 0)
    def key(s, c, w=1, most=2.5):
        k = NAMES.get(c, c.lower() if len(c) == 1 else c); up = len(c) == 1 and c.isupper()
        if up: s.k1("Shift_L", 1); time.sleep(.05)
        s.k1(k, 1); time.sleep(.09); s.k1(k, 0)
        if up: s.k1("Shift_L", 0)
        s.settle(.35, most, .15); s.hold(w)
    def shot(s, n): grab().save(f"{W}/shots/{n}.png")
    def wait_change(s, until, every=.4, most=300, w=.1):   # photograph a render as it grows; stop when still for `until` s
        t0 = tq = time.time(); a = grab()
        while time.time() - t0 < most and time.time() - tq < until:
            time.sleep(every); b = grab()
            if b.tobytes() != a.tobytes(): a = b; tq = time.time(); s.put(b, "f")
        s.hold(1); return time.time() - t0
    def end(s):
        if s.film:
            s.p.stdin.close(); s.p.wait(); json.dump(s.ev, open(f"{W}/takes/{s.name}.json", "w"))
