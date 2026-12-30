#!/usr/bin/env python3
"""Drive SolveSpace 2.0 on a hidden display and keep a still for every step.

Run in the box:  python3 take.py WORK [--stop CUE]
Writes WORK/frames/*.png, WORK/timeline.json and WORK/shots/<cue>.png (end of each cue).
Time is virtual: each output frame (30 a second) names a still and a pointer place, so a busy machine can't stutter it.
"""
import hashlib, json, math, subprocess, sys, time, wave
from pathlib import Path
from PIL import ImageGrab

DISP = ":349"
FPS = 30
W = Path(sys.argv[1])
STOP = None
PART = sys.argv[2]
sys.path.insert(0, str(Path(__file__).parent))
from idle import idle
(W / "frames").mkdir(exist_ok=True)
(W / "shots").mkdir(exist_ok=True)

FULL = (512, 384, 1366)
frames, zooms, cues, hashes, warnings = [], [], [], {}, []
px, py = 700, 450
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
        hashes[h] = 1
        img.save(W / "frames" / f"{h}.png", compress_level=1)
    cur = h
    last_img = img
    return h


def emit(n=1, click=-1):
    for i in range(n):
        frames.append([cur, px, py, click + i if click >= 0 else -1])


def settle(minwait=0.4, limit=120):
    """Wait until Piste has nothing to do."""
    idle(minwait, limit)
    grab()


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
    return abs(x - cx) < w / 2 - 6 and abs(y - cy) < w * 9 / 32 - 6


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
    t = time.time()
    while time.time() - t < sec:
        grab()
        emit(2)
        time.sleep(0.04)
    settle(0.3)


def menu(x, items_x, items_y, after=0.3):
    click(x, 35, after=0.5)
    click(items_x, items_y, after=after, wait=0.8)


def zoom(cx=None, cy=None, w=None, ramp=0.9):
    global zoom_now
    if cx is None:
        cx, cy, w = FULL
    else:
        h = w * 9 / 16
        cx = min(max(cx, w / 2 - 171), 1195 - w / 2)
        cy = min(max(cy, h / 2), 768 - h / 2)
    zoom_now = (cx, cy, w)
    zooms.append([len(frames), cx, cy, w, ramp])


def point(*pts, dur=0.9):
    for x, y in pts:
        glide(x, y, dur)
        hold(0.35)


def end_cue():
    if not cues:
        return
    i = 0
    while cue_voice + 0.6 - t_in_cue() > 2.6:      # keep the pointer alive
        hold(1.2)
        i += 1
        glide(px + (34, -28, -22, 30)[i % 4], py + (12, 18, -20, -14)[i % 4], 0.8)
    at(cue_voice + 0.55)
    last_img.save(W / "shots" / f"{cues[-1][0]}.png")
    print(cues[-1][0], f"{t_in_cue():.1f}s voice {cue_voice:.1f}", flush=True)
    save()


def cue(cid):
    global cue_start, cue_voice
    end_cue()
    cue_start = len(frames)
    with wave.open(str(W / "voice" / f"{cid}.wav")) as w:
        cue_voice = w.getnframes() / w.getframerate()
    cues.append([cid, cue_start, cue_voice])


def save():
    (W / f"timeline_{PART}.json").write_text(json.dumps({"frames": frames, "zooms": zooms, "cues": cues}))


# ------------------------------------------------------------ the program
def alive():
    r = subprocess.run(["xdotool", "search", "--onlyvisible", "--name", "^Piste"], env={"DISPLAY": DISP, "PATH": "/usr/bin:/bin"}, capture_output=True)
    return bool(r.stdout.strip())


def menubar(x, y, *items):
    click(x, y, after=0.3)
    for ix, iy in items:
        click(ix, iy, after=0.3)


def field(x, y, s):
    click(x, y, double=True, after=0.1, nudge=False)
    xdo("key", "End")
    xdo("key", "shift+Home")
    typed(s, 0.25)


def command(*lines, gap=0.35):
    for s in lines:
        typed(s, 0.15)
        key("Return", gap)


def newfile(index, name="hill"):
    xdo("key", "ctrl+n"); settle(0.5); hold(0.5)
    for i in range(index):
        key("Down", 0.15)
    key("Return", 0.3)
    typed("C:\\routes\\" + name, 0.2)
    key("Return", 0.5)
    key("Return", 0.9)


def openfile(index, name="hill"):
    xdo("key", "ctrl+o"); settle(0.5); hold(0.4)
    for i in range(index):
        key("Down", 0.12)
    key("Return", 0.3)
    typed("C:\\routes\\" + name, 0.2)
    key("Return", 0.6)


def closefile():
    xdo("mousemove", 23, 31); xdo("click", 1); settle(0.6)
    xdo("mousemove", 38, 84); xdo("click", 1); settle(1.0)
