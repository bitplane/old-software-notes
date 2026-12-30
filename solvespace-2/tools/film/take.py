#!/usr/bin/env python3
"""Drive SolveSpace 2.0 on a hidden display and keep a still for every step.

Run in the box:  python3 take.py WORK [--stop CUE]
Writes WORK/frames/*.png, WORK/timeline.json and WORK/shots/<cue>.png (end of each cue).
Time is virtual: each output frame (30 a second) names a still and a pointer place, so a busy machine can't stutter it.
"""
import hashlib, json, math, subprocess, sys, time, wave
from pathlib import Path
import numpy as np
from PIL import ImageGrab

DISP = ":318"
FPS = 30
W = Path(sys.argv[1])
STOP = sys.argv[sys.argv.index("--stop") + 1] if "--stop" in sys.argv else None
(W / "frames").mkdir(exist_ok=True)
(W / "shots").mkdir(exist_ok=True)

FULL = (640, 360, 1280)
frames, zooms, cues, hashes, warnings = [], [], [], {}, []
px, py = 640, 400
cur = 0          # index of the current still
zoom_now = FULL
cue_start = 0
cue_voice = 0.0
last_img = None


def xdo(*a):
    subprocess.run(["xdotool", *map(str, a)], timeout=30, check=True, env={"DISPLAY": DISP, "PATH": "/usr/bin:/bin"})


def grab():
    global cur, last_img
    img = ImageGrab.grab(xdisplay=DISP).convert("RGB")
    h = hashlib.md5(img.tobytes()).hexdigest()
    if h not in hashes:
        hashes[h] = len(hashes)
        img.save(W / "frames" / f"{hashes[h]:05d}.png", compress_level=1)
    cur = hashes[h]
    last_img = img
    return h


def emit(n=1, click=-1):
    for i in range(n):
        frames.append([cur, px, py, click + i if click >= 0 else -1])


def settle(minwait=0.5, limit=8.0):
    """Wait until the picture stops changing."""
    time.sleep(minwait)
    a = grab()
    t = time.time()
    while time.time() - t < limit:
        time.sleep(0.35)
        b = grab()
        if a == b:
            return
        a = b


def hold(sec):
    emit(max(0, round(sec * FPS)))


def t_in_cue():
    return (len(frames) - cue_start) / FPS


def at(sec):
    """Stand still until this many seconds into the cue."""
    hold(sec - t_in_cue())


def ease(u):
    return u * u * (3 - 2 * u)


def glide(x, y, dur=None, pause=0.03, skip=0.0, ghost=False):
    """Move the pointer at a human pace, taking a still at every step."""
    global px, py
    d = math.hypot(x - px, y - py)
    if d < 1:
        return
    if dur is None:
        dur = min(1.1, 0.35 + d / 900)
    n = max(2, round(dur * FPS))
    x0, y0 = px, py
    for i in range(1, n + 1):
        u = ease(skip + (1 - skip) * i / n)
        px, py = round(x0 + (x - x0) * u), round(y0 + (y - y0) * u)
        if not ghost:     # ghost: only the drawn pointer travels, the program's jumps at the click
            xdo("mousemove", px, py)
            time.sleep(pause)
            grab()
        emit()


def inside(x, y):
    cx, cy, w = zoom_now
    h = w * 9 / 16
    return abs(x - cx) < w / 2 - 6 and abs(y - cy) < h / 2 - 6


def click(x, y, dur=None, after=0.25, wait=0.5, double=False, nudge=True):
    glide(x, y, dur)
    if not inside(x, y):
        warnings.append(f"click outside the zoom in {cues[-1][0] if cues else '?'}: {x},{y} {zoom_now}")
    time.sleep(0.25)
    grab()
    hold(0.15)
    xdo("mousemove", x, y)
    xdo("click", 1)
    if double:
        time.sleep(0.12)
        xdo("click", 1)
    emit(8, click=0)
    time.sleep(wait)
    # a nudge: the program repaints under the pointer only when it moves
    if nudge:     # not after the first click of an arc: a 1 px arc won't solve
        xdo("mousemove", x + 1, y)
        xdo("mousemove", x, y)
    settle(0.35)
    hold(after)


def key(k, after=0.4):
    xdo("key", "--clearmodifiers", k)
    settle(0.5)
    hold(after)


def typed(s, after=0.5):
    for ch in s:
        xdo("type", "--delay", "50", "--", ch)
        time.sleep(0.25)
        grab()
        emit(7)
    hold(after)


def drag(x1, y1, x2, y2, button=1, dur=1.5, lead=0.3, after=0.4):
    global px, py
    glide(x1, y1)
    hold(lead)
    xdo("mousedown", button)
    time.sleep(0.25)
    try:
        glide(x2, y2, dur, pause=0.06)
        time.sleep(0.4)
        grab()
        hold(0.2)
    finally:
        xdo("mouseup", button)
    settle(0.4)
    hold(after)


def watch(sec):
    """Film something the program is doing by itself (a view turning to a new plane)."""
    for i in range(round(sec * FPS / 2)):
        grab()
        emit(2)
        time.sleep(0.04)
    settle(0.3)


def magenta():
    """The program's constraint marks on the screen now (drawing window only)."""
    img = ImageGrab.grab(xdisplay=DISP).convert("RGB").crop((0, 0, 846, 686))
    a = np.asarray(img).astype(int)
    return (a[:, :, 0] > 120) & (a[:, :, 2] > 120) & (a[:, :, 1] < 60)


def figures(before):
    """Where the figures of the dimension just added are: the densest patch of new magenta that isn't a long line."""
    new = magenta() & ~before
    new[new.sum(axis=1) > 45, :] = False
    new[:, new.sum(axis=0) > 30] = False
    s = np.zeros((new.shape[0] + 1, new.shape[1] + 1), int)
    s[1:, 1:] = new.cumsum(0).cumsum(1)
    h, w = 16, 46
    box = s[h:, w:] - s[:-h, w:] - s[h:, :-w] + s[:-h, :-w]
    if box.max() < 30:
        warnings.append(f"no new figures found in {cues[-1][0]}")
        return 422, 500
    y, x = np.unravel_index(box.argmax(), box.shape)
    ys, xs = np.nonzero(new[y:y + h, x:x + w])
    print("figures at", x + (xs.min() + xs.max()) // 2, y + (ys.min() + ys.max()) // 2, flush=True)
    return int(x + (xs.min() + xs.max()) // 2), int(y + (ys.min() + ys.max()) // 2)


def label(x0, y0, x1, y1):
    """Where the program has put a dimension's figures (magenta) inside a box."""
    img = ImageGrab.grab(xdisplay=DISP).convert("RGB")
    pts = []
    for y in range(y0, y1):
        row = [x for x in range(x0, x1) if (lambda p: p[0] > 120 and p[2] > 120 and p[1] < 60)(img.getpixel((x, y)))]
        if len(row) > 4:
            pts += [(x, y) for x in row]
    if not pts:
        warnings.append(f"no label found in {(x0, y0, x1, y1)}")
        return (x0 + x1) // 2, (y0 + y1) // 2
    xs, ys = [p[0] for p in pts], [p[1] for p in pts]
    return (min(xs) + max(xs)) // 2, (min(ys) + max(ys)) // 2


def menu(x, items_x, items_y, after=0.3):
    click(x, 35, after=0.5)
    click(items_x, items_y, after=after, wait=0.8)


def zoom(cx=None, cy=None, w=None, ramp=0.9):
    global zoom_now
    if cx is None:
        cx, cy, w = FULL
    h = w * 9 / 16
    cx = min(max(cx, w / 2), 1280 - w / 2)
    cy = min(max(cy, h / 2), 720 - h / 2)
    zoom_now = (cx, cy, w)
    zooms.append([len(frames), cx, cy, w, ramp])


def end_cue():
    if not cues:
        return
    at(cue_voice + 0.65)
    last_img.save(W / "shots" / f"{cues[-1][0]}.png")
    print(cues[-1][0], f"{t_in_cue():.1f}s voice {cue_voice:.1f}", flush=True)
    save()
    if STOP == cues[-1][0]:
        for w_ in warnings:
            print("WARN", w_)
        sys.exit(0)


def cue(cid):
    global cue_start, cue_voice
    end_cue()
    cue_start = len(frames)
    with wave.open(str(W / "voice" / f"{cid}.wav")) as w:
        cue_voice = w.getnframes() / w.getframerate()
    cues.append([cid, cue_start, cue_voice])


def save():
    (W / "timeline.json").write_text(json.dumps({"frames": frames, "zooms": zooms, "cues": cues}))


# ------------------------------------------------------------------ the film
xdo("mousemove", px, py)
settle(1.0)

# Toolbar
LINE, ARC, CIRCLE = (17, 95), (49, 127), (17, 127)
DIST, HOR, VER, TAN, SYM, EQU = (17, 269), (17, 302), (49, 302), (17, 334), (49, 366), (17, 398)

cue("c03")
zoom()
glide(423, 420, 0.8)
at(2.2)
glide(1060, 146, 1.0)
hold(0.8)
glide(1060, 166, 0.5)

cue("c04")
at(1.2)
click(81, 35, after=0.6)
zoom(240, 200, 640)
click(137, 281, after=0.6)
zoom()

cue("c05")
at(1.4)
drag(500, 300, 500, 480, button=3, dur=1.6)

cue("c06")
zoom(480, 296, 960)
click(*LINE, after=0.4)
at(3.0)
click(240, 360)
click(226, 535)
click(622, 552)
click(606, 345, after=0.6)

cue("c07")
glide(520, 250, 1.0)
at(1.0)
key("Escape", 0.8)
at(2.4)
key("ctrl+z", 0.8)

cue("c08")
at(0.8)
click(*ARC, after=0.3)
click(606, 345, after=0, nudge=False)
glide(240, 360, 1.1, ghost=True)
click(240, 360, after=0.5)
key("Escape", 0.3)

cue("c09")
glide(700, 250, 0.7)
at(1.7)
click(320, 539, after=0.6)
click(*HOR, after=0.6)

cue("c10")
click(233, 450)
click(*VER, after=0.3)
click(614, 450)
click(*VER, after=0.3)

cue("c11")
at(2.6)
click(384, 174, after=0.4)
click(610, 420, after=0.4)
glide(17, 334, 1.0)
hold(1.0)
click(*TAN, after=0.5)
click(318, 188, after=0.3)
click(229, 450, after=0.3)
click(*TAN, after=0.5)

cue("c12")
at(1.6)
click(320, 556, after=0.4)
click(423, 543, after=0.4)
menu(245, 264, 226, after=0.6)

cue("c13")
at(1.0)
drag(612, 353, 668, 300, dur=1.6, lead=0.4, after=0.3)
drag(668, 300, 580, 395, dur=1.8, lead=0.15, after=0.3)
drag(580, 395, 612, 353, dur=1.1, lead=0.15)
key("Escape", 0.2)

cue("c14")
click(300, 543, after=0.5)
at(2.6)
click(*DIST, after=0.8)
zoom(423, 570, 512)
at(4.6)
click(423, 593, double=True, after=0.6)
typed("3")
key("Return", 1.0)

cue("c15")
zoom(422, 440, 700)
at(1.0)
click(422, 353, after=0.3)
click(300, 543, after=0.3)
zoom()
click(*DIST, after=0.4)
zoom(423, 449, 560)
click(423, 449, double=True, after=0.4)
typed("1.5", 0.3)
key("Return", 0.8)

cue("c16")
zoom(422, 363, 900)
glide(422, 353, 0.8)
at(1.4)
glide(550, 215, 1.0)
at(3.0)
glide(300, 210, 1.3)

cue("c17")
zoom()
at(1.4)
menu(132, 141, 144, after=0.6)

cue("c18")
drag(500, 300, 380, 360, button=2, dur=1.8, lead=0.2)

cue("c19")
at(2.6)
click(462, 433, after=0.4)
click(*DIST, after=0.6)
zoom(479, 450, 560)
at(5.0)
click(479, 477, double=True, after=0.3)
typed("1.25", 0.3)
key("Return", 0.8)

cue("c20")
zoom()
menu(81, 134, 135, after=0.2)
drag(500, 300, 440, 330, button=2, dur=0.8, lead=0.1, after=0.1)
zoom(373, 376, 560)
click(373, 376, after=0.8)
zoom()
menu(132, 184, 75, after=0.1)
watch(1.6)
hold(0.5)

cue("c21")
click(*CIRCLE, after=0.3)
click(422, 366, nudge=False)
glide(470, 366, 0.8, skip=0.2)
click(471, 366, after=0.3)

cue("c22")
click(*CIRCLE, after=0.2)
click(290, 459, nudge=False)
click(314, 459, after=0.2)
click(*CIRCLE, after=0.2)
click(552, 468, nudge=False)
click(576, 468, after=0.2)
key("Escape", 0.2)

cue("c23")
zoom(400, 460, 800)
click(289, 459, after=0.3)
click(551, 468, after=0.3)
click(*SYM, after=0.8)

cue("c24")
click(266, 464, after=0.3)
click(576, 464, after=0.3)
click(*EQU, after=0.8)

cue("c25")
click(266, 464, after=0.2)
click(*DIST, after=0.3)
drag(272, 468, 217, 425, dur=0.6, lead=0.1, after=0.2)
zoom(300, 440, 520)
click(236, 425, double=True, after=0.2)
typed(".375", 0.2)
key("Return", 0.6)

cue("c26")
zoom(400, 360, 800)
click(374, 363, after=0.2)
click(*DIST, after=0.3)
drag(398, 363, 328, 283, dur=0.6, lead=0.1, after=0.2)
zoom(370, 330, 520)
click(352, 283, double=True, after=0.2)
typed("0.75", 0.2)
key("Return", 0.6)

cue("c27")
zoom(400, 440, 800)
click(295, 464, after=0.2)
click(549, 464, after=0.2)
seen = magenta()
click(*DIST, after=0.6)
click(*figures(seen), double=True, after=0.3)
typed("2", 0.3)
key("Return", 0.6)

cue("c28")
click(295, 464, after=0.2)
click(360, 554, after=0.2)
seen = magenta()
click(*DIST, after=0.6)
click(*figures(seen), double=True, after=0.3)
typed("0.5", 0.3)
key("Return", 0.6)

cue("c29")
zoom()
menu(132, 141, 144, after=0.6)
zoom(955, 250, 640)
at(3.0)
click(973, 216, after=0.8)
at(5.3)
click(1009, 156, after=0.8)

cue("c30")
zoom()
click(875, 276, after=0.3)
drag(500, 300, 390, 350, button=2, dur=1.6, lead=0.1)

cue("c31")
zoom(430, 340, 960)
glide(330, 300, 1.0)
at(2.2)
drag(390, 350, 470, 320, button=2, dur=2.6, lead=0.1, after=0.2)
at(6.5)
drag(470, 320, 420, 345, button=2, dur=2.4, lead=0.1, after=0.2)

cue("c32")
zoom()
at(0.8)
click(886, 36, after=0.4)
click(882, 166, after=0.5)
menu(81, 134, 135, after=0.3)

cue("c33")
zoom(422, 420, 700)
click(*label(395, 400, 452, 520), double=True, after=0.4)
typed("2", 0.3)
key("Return", 0.3)

cue("c34")
zoom(430, 330, 900)
glide(560, 200, 0.8)
hold(0.5)
glide(300, 200, 1.0)

cue("c35")
zoom()
click(886, 36, after=0.3)
click(882, 226, after=0.6)
at(2.6)
drag(500, 300, 390, 350, button=2, dur=1.6, lead=0.1)

cue("c36")
drag(500, 300, 560, 330, button=2, dur=1.4, lead=0.1)
click(917, 226, after=0.3)     # put the cut's sketch lines away
click(917, 146, after=0.3)     # and the reference planes
click(917, 65, after=0.2)      # normals, points
click(948, 65, after=0.3)
drag(560, 330, 440, 340, button=2, dur=1.8, lead=0.1)

cue("c37")
at(0.6)
menu(15, 43, 123, after=1.0)
typed("axleblock", 0.6)
key("Return", 0.6)

cue("c38")
zoom()
glide(720, 250, 1.0)
drag(500, 300, 450, 320, button=2, dur=2.2, lead=0.1)
drag(450, 320, 520, 335, button=2, dur=2.2, lead=0.1)

# the opening, on the finished drawing
cue("c01")
zoom(430, 340, 960, ramp=0)
drag(520, 335, 420, 350, button=2, dur=3.6, lead=0.1, after=0.1)
drag(420, 350, 540, 325, button=2, dur=3.4, lead=0.1, after=0.1)

cue("c02")
zoom(640, 360, 1280, ramp=1.5)
drag(540, 325, 430, 345, button=2, dur=3.8, lead=0.2, after=0.1)
drag(430, 345, 500, 310, button=2, dur=3.2, lead=0.2, after=0.1)

end_cue()
for w_ in warnings:
    print("WARN", w_)
save()
print("frames", len(frames), "seconds", len(frames) / FPS, "stills", len(hashes))
