#!/usr/bin/env python3
"""The film's hands. Every action is done for real in the program, a picture is taken when the screen has settled, and the
action is logged on a film clock of its own. The narration runs on that clock too, so a busy computer can't make the film stutter."""
import hashlib, json, wave
from live import *
T = 0.0; voice_free = 0.0; P = [444, 250]
log = dict(frames=[], pointer=[], clicks=[], cams=[], voice=[], marks=[])
_last = None
def _put(img, t=None):
    global _last
    h = hashlib.md5(img.tobytes()).hexdigest()[:16]
    if h != _last:
        f = f"{HOME}/frames/{h}.png"
        if not os.path.exists(f): Image.fromarray(img).save(f, compress_level=1)
        log["frames"].append([round(T if t is None else t, 3), h]); _last = h
def look(least=.15, quiet=.35, limit=8, t=None):
    img = settle(quiet, limit, least)
    if reminder(): dismiss(); x("mousemove", *P); img = settle(quiet, limit, .3)
    _put(img, t); return img
def wait(s): global T; T += s
def vid(text): return hashlib.md5(text.encode()).hexdigest()[:10]
def say(text, gap=.45):
    """start a line now, or when the last one has ended"""
    global T, voice_free
    f = f"{HOME}/voice/{vid(text)}.wav"
    try:
        with wave.open(f) as w: d = w.getnframes() / w.getframerate()
    except FileNotFoundError: d = len(text) * .062; print("no voice yet:", text[:40])
    T = max(T, voice_free + gap); log["voice"].append([round(T, 3), vid(text), round(d, 3), text]); voice_free = T + d
def hush(extra=.3): global T; T = max(T, voice_free + extra)
def part(f):
    """wait until the fraction f of the line now being spoken"""
    global T; t, _, d, _ = log["voice"][-1]; T = max(T, t + f * d)
def cam(cx, cy, w, dur=1.2, back=0):
    log["cams"].append([round(T - back, 3), cx, cy, w, dur])
def move(px, py, dur=None):
    global T
    px, py = px - 4, py - 4                     # places are written as read off contact sheets with a 4 pixel margin
    if [px, py] == P: return
    dist = ((px - P[0]) ** 2 + (py - P[1]) ** 2) ** .5
    dur = dur or min(1.15, .32 + dist / 520)
    log["pointer"].append([round(T, 3), *P, px, py, round(dur, 3)]); T += dur; P[:] = [px, py]
    x("mousemove", px, py)
def press(n=1):
    for i in range(n): x("mousedown", 1); time.sleep(.1); x("mouseup", 1); time.sleep(.07)
def click(px, py, n=1, dur=None, after=.3, quiet=.35):
    global T
    if reminder(): dismiss()
    move(px, py, dur); time.sleep(.15); T += .12
    x("mousemove", *P); time.sleep(.05); press(n)
    log["clicks"].append(round(T, 3)); T += .1 + .12 * (n - 1); look(quiet=quiet); T += after
def tip(px, py, hold=.5):
    global T
    move(px, py); time.sleep(.9); T += .25; look(); T += hold
def key(*k, after=.25):
    global T; x("key", *k); T += .1; look(); T += after
def typed(s, pace=.12):
    global T
    for c in s:
        x("type", "--", c); T += pace; look(.06, .1)
def window(name, up=True, limit=15):
    t = again = time.monotonic()
    while bool(x("search", "--onlyvisible", "--name", name)) != up:
        if time.monotonic() - t > limit: save(grab(), HOME + "/shots/fail.png"); raise RuntimeError(f"window {name} up={up}")
        if dismiss(): x("mousemove", *P)
        if time.monotonic() - again > 4: print("pressing again for", name, flush=True); press(); again = time.monotonic()
        time.sleep(.15)
    time.sleep(.4)
def field(px, py, v):
    global T, _last
    for _ in range(4):
        keep = T, _last, list(P), {k: len(l) for k, l in log.items() if isinstance(l, list)}
        n0 = dismiss(); click(px, py, 2, after=.12); x("key", "Home"); x("key", "shift+End"); look(.1); typed(v); x("key", "Tab"); T += .1; img = settle(.4)
        if not reminder(): _put(img); T += .2; return
        dismiss(); T, _last, P[:] = keep[0], keep[1], keep[2]
        for k, n in keep[3].items(): del log[k][n:]
        x("mousemove", *P)
def sat(x0, y0, x1, y1):
    a = grab()[y0:y1, x0:x1].astype(int); return int(((a.max(2) - a.min(2)) > 60).sum())
def until(ok, what):
    """the last click did what it should? If the busy computer lost it, press again (not in the film)"""
    for i in range(5):
        if ok(): return
        print("pressing again:", what, flush=True); dismiss(); x("mousemove", *P); time.sleep(.3); press(); settle(.6)
        if i == 4 and not ok(): save(grab(), HOME + "/shots/fail.png"); raise RuntimeError(what)
    look()
def lit(): return sat(8, 315, 135, 345) > 40        # the Move, Rotate, Scale row has its colours: something is selected
def hand(on):
    """the button that trades the viewing hand and the picking arrow"""
    click(622, 62); until(lambda: (sat(608, 46, 632, 72) < 40) == on, f"hand {on}"); look()
def pick(px, py, after=.3):
    click(px, py, after=0); until(lit, "pick"); look(); wait(after)
def bar():                                          # the red line under the X box
    a = grab()[104:120, 160:225].astype(int); return int(((a[:, :, 0] > 170) & (a[:, :, 1] < 70) & (a[:, :, 2] < 70)).sum()) > 30
def scalebar(tool):
    click(tool, 334, after=.35); until(bar, "number bar"); look()
def accept(after=.35):
    click(570, 62, after=after); until(lambda: not bar(), "accept"); look()
def values(tool, vals, first=None):
    """Scale (89), Move (25) or Rotate (57), typed, then the green arrow"""
    scalebar(tool)
    for cx, v in zip((194, 278, 362), vals):
        if v is not None: field(cx, 99, v)
    if first: first()
    accept()
SHAPES = dict(cyl=(289, 300, 0), cone=(284, 118, 0), cube=(285, 230, 0), ball=(289, 384, 3), ring=(287, 188, 12))
def insert(shape, talk=None):
    """the insert button, a shape from the list, OK"""
    global T
    click(57, 368, after=.2); window("Insert Simple Shape"); look(); T += .3
    if talk: talk()
    lx, ly, wheel = SHAPES[shape]
    if wheel:
        move(305, 300)
        for _ in range(wheel): x("click", 5); T += .13; look(.08, .12)
    click(lx, ly, after=.6)
    click(321, 441, after=.1); window("Insert Simple Shape", False); look(quiet=.6); T += .35
def props(name, cx, cy):
    global T
    click(67, 35, after=.3); look(); click(100, PROP_Y, after=.2); window("Selection properties"); look(); T += .3
    typed(name); T += .2; click(591, 227, after=.3); click(534 + 20 * cx, 252 + 20 * cy, after=.35); click(383, 445, after=.1)
    window("Selection properties", False); look(quiet=.6); T += .4
PROP_Y = 175
def drag(x0, y0, x1, y1, button=1, ctrl=False, dur=1.6, steps=40, ease=True, path=None):
    global T
    move(x0, y0); time.sleep(.2); T += .15; x0, y0, x1, y1 = x0 - 4, y0 - 4, x1 - 4, y1 - 4
    if ctrl: x("keydown", "ctrl")
    x("mousedown", button); log["clicks"].append(round(T, 3)); time.sleep(.2)
    for i in range(1, steps + 1):
        f = i / steps; f = f * f * (3 - 2 * f) if ease else f
        nx, ny = path(f) if path else (round(x0 + (x1 - x0) * f), round(y0 + (y1 - y0) * f))
        x("mousemove", nx, ny); img = settle(.09, 1.2, .05)
        log["pointer"].append([round(T, 3), *P, nx, ny, round(dur / steps, 4)]); T += dur / steps; P[:] = [nx, ny]; _put(img)
    time.sleep(.5); x("mouseup", button)
    if ctrl: x("keyup", "ctrl")
    look(); T += .3
def mark(name):
    log["end"] = round(T, 3); json.dump(log, open(HOME + "/part.json", "w")); log["marks"].append([round(T, 3), name]); save(grab(), f"{HOME}/shots/m_{name}.png"); print(f"{T:7.1f} {name}", flush=True)
def finish(path): hush(1.2); log["end"] = round(T, 3); json.dump(log, open(path, "w"), indent=0); print("film clock", T)
