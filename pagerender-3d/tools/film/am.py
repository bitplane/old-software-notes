# am.py : drive PageRender3D on a hidden display and log every picture for the edit.
import os, subprocess, sys, time, json, hashlib
from PIL import Image, ImageChops, ImageGrab
D = ":" + sys.argv[1]
if D in (":0", ":1"): sys.exit("refusing a real desktop")
os.environ["DISPLAY"] = D
W = os.path.dirname(os.path.abspath(__file__))
PARK = (986, 740)
CMD = (566, 655, 934, 724)
KEYS = dict(zip(' `-=[]\\;\',./', 'space grave minus equal bracketleft bracketright backslash semicolon apostrophe comma period slash'.split()))
SHIFT = dict(zip('~!@#$%^&*()_+{}|:"<>?', '`1234567890-=[]\\;\',./'))

def x(*a): subprocess.run(["xdotool", *map(str, a)], check=True, timeout=30)
def nap(s): time.sleep(s)
def req(p): return (p[0] + 5, p[1] + 2)           # asked position that puts the Amiga's hot spot on p

class Rec:
    def __init__(s, name):
        s.dir = f"{W}/takes/{name}"; os.makedirs(s.dir, exist_ok=True)
        s.log = []; s.n = 0; s.last = None
    def grab(s): return ImageGrab.grab(xdisplay=D).convert("RGB")
    def save(s, im):
        h = hashlib.md5(im.tobytes()).hexdigest()
        if s.last and s.last[0] == h: return s.last[1]
        s.n += 1; f = f"{s.n:04d}.png"; im.save(f"{s.dir}/{f}", compress_level=1); s.last = (h, f); return f
    def add(s, **k): s.log.append(k)
    def plate(s, im=None, own=False, **k):
        f = s.save(im or s.grab()); s.add(plate=f, own=own, **k); return f
    def cue(s, name): s.add(cue=name); print("cue", name, flush=True)
    def done(s): json.dump(s.log, open(f"{s.dir}/log.json", "w"), indent=0)

    def around(s, p): return s.grab().crop((p[0]-24, p[1]-24, p[0]+32, p[1]+32)).tobytes()
    def moveto(s, p, limit=12):
        """move the Amiga's pointer to p and wait until it is seen there"""
        x("mousemove", *req((p[0]-60, p[1]-60))); nap(.35)
        before = s.around(p); x("mousemove", *req(p)); t = time.time()
        while time.time() - t < limit and s.around(p) == before: nap(.1)
        nap(.3)
    def press(s, button=1): x("mousedown", button); nap(1.0); x("mouseup", button); nap(.8)
    def park(s):
        x("mousemove", *PARK); nap(.8)
    def watch(s, quiet=4.0, limit=90, keep=True, **k):
        """grab until nothing has changed for `quiet` seconds, logging every different picture"""
        t0 = time.time(); prev = None; since = t0
        while True:
            im = s.grab(); b = im.tobytes()
            if b != prev:
                prev = b; since = time.time()
                if keep: s.plate(im, live=round(time.time() - t0, 2), **k)
            elif time.time() - since > quiet: return im
            if time.time() - t0 > limit: print("watch: limit", flush=True); return im
            nap(.15)
    def glide(s, p, **k): s.add(move=list(p), **k)
    def click(s, p, quiet=4.0, limit=90, button=1, move=True, settle=10):
        if move: s.glide(p)
        s.moveto(p)
        def rest():                                  # the screen without what is under the pointer
            im = s.grab(); im.paste((0, 0, 0), (p[0]-30, p[1]-30, p[0]+34, p[1]+34)); return im.tobytes()
        before = rest(); s.press(button); t = time.time()
        while rest() == before and time.time() - t < settle: nap(.2)
        nap(1.0)                                     # the program reads the pointer when it gets round to it
        s.add(click=button); s.park()
        return s.watch(quiet, limit)
    def menu(s, points, quiet=4.0, limit=90, pick=True):
        """points: title, then the way to the item; the Amiga's own pointer stays in these pictures"""
        s.glide(points[0])
        x("mousemove", *req(points[0])); nap(.6); x("mousedown", 3); nap(1.2)
        im = s.grab(); s.plate(im, own=True, at=list(points[0]))
        cur = points[0]
        for p in points[1:]:
            d = max(1, int(((p[0]-cur[0])**2 + (p[1]-cur[1])**2) ** .5 // 22))
            for i in range(1, d + 1):
                q = (cur[0] + (p[0]-cur[0])*i//d, cur[1] + (p[1]-cur[1])*i//d)
                x("mousemove", *req(q)); nap(.45)
                s.plate(own=True, at=list(q), menu=True)
            cur = p; nap(.8); s.plate(own=True, at=list(p), menu=True, hold=.45)
        if not pick: x("mousemove", *req((700, 620))); nap(.5)
        x("mouseup", 3); nap(.6); s.park()
        return s.watch(quiet, limit)

    def key(s, k, shift=False):
        if shift: x("keydown", "Shift_L"); nap(.12)
        x("keydown", k); nap(.14); x("keyup", k)
        if shift: nap(.08); x("keyup", "Shift_L")
    def cmdimg(s): return s.grab().crop(CMD).tobytes()
    def typ(s, text):
        for c in text:
            before = s.cmdimg(); sh = False; k = c
            if c in SHIFT: k, sh = SHIFT[c], True
            elif c.isupper(): sh = True
            for go in range(3):
                s.key(KEYS.get(k, k.lower()), sh); t = time.time()
                while time.time() - t < 6 and s.cmdimg() == before: nap(.1)
                if s.cmdimg() != before: break
                print("retype", repr(c), flush=True)
            nap(.2); s.plate(typed=c)
    def enter(s, quiet=4.0, limit=90):
        s.key("Return"); s.add(enter=True); nap(.3); return s.watch(quiet, limit)
    def line(s, text, **k):
        s.typ(text); return s.enter(**k)
    def shot(s, name): s.grab().save(f"{W}/shots/{name}.png")

def ready(r, limit=150):
    t = time.time()
    while r.grab().getpixel((300, 300)) != (170, 153, 136) and time.time() - t < limit: nap(1)
    print("ready after", round(time.time() - t), r.grab().getpixel((300, 300)), flush=True)
    nap(2)

class Film(Rec):
    pos = (700, 300)
    def step_to(s, q):
        before = s.grab().tobytes(); x("mousemove", *req(q)); t = time.time()
        while s.grab().tobytes() == before and time.time() - t < 3: nap(.08)
        nap(.15); s.pos = q
    def walk(s, p, px=20):
        """the Amiga's own pointer goes to p, a picture at every step"""
        a = s.pos; d = max(1, int(((p[0]-a[0])**2 + (p[1]-a[1])**2) ** .5 // px))
        for i in range(1, d + 1):
            u = i / d; u = u*u*(3-2*u)
            s.step_to((round(a[0] + (p[0]-a[0])*u), round(a[1] + (p[1]-a[1])*u)))
            s.plate(own=True, at=list(s.pos), walk=True)
    def arrive(s, p):
        """start showing the Amiga's own pointer where the drawn one was left"""
        s.glide(p); s.moveto(p); s.pos = p; s.plate(own=True, at=list(p))
    def dot(s, p):
        """a click that leaves the pointer where it is (outline mode has a rubber band)"""
        s.walk(p); nap(.5)
        def rest():
            im = s.grab(); im.paste((0, 0, 0), (p[0]-30, p[1]-30, p[0]+34, p[1]+34)); return im.tobytes()
        before = rest(); s.press(1); s.add(click=1); t = time.time()
        while rest() == before and time.time() - t < 6: nap(.2)
        nap(1.2); s.plate(own=True, at=list(p))
    def sprite(s, at=(250, 300)):
        s.moveto(at); a = s.grab(); s.park(); nap(1); b = s.grab()
        box = (at[0]-10, at[1]-6, at[0]+40, at[1]+40)
        A, B = a.crop(box), b.crop(box); S = Image.new("RGBA", A.size, (0, 0, 0, 0))
        for i in range(A.width):
            for j in range(A.height):
                if A.getpixel((i, j)) != B.getpixel((i, j)): S.putpixel((i, j), A.getpixel((i, j)) + (255,))
        s.n += 1; f = f"sprite{s.n:04d}.png"; S.save(f"{s.dir}/{f}"); s.add(sprite=f, origin=[10, 6])
        s.park()
    def busy(s): r, g, b = s.grab().getpixel((534, 684)); return r > 150 and g < 60 and b < 60
