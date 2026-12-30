#!/usr/bin/env python3
# edit.py ROOT OUT.mp4 : puts the stills of the takes on a 30-a-second timeline, draws the pointer from the
# logged positions, zooms, and lays the narration under it.  ROOT holds amiga/takes/take_[abcd] and voice/.
import json, subprocess, sys, wave, os, math, array
from PIL import Image, ImageDraw
ROOT, OUT = sys.argv[1], sys.argv[2]
FPS = 30
FULL = (-101, 42, 1220, 686)
def R(x, y, w): return (x, y, w, w * 9 / 16)
DONE = R(100, 130, 820)
VIEW = {"intro": DONE, "want": FULL, "page": FULL, "menu": R(82, 42, 854), "side": R(190, 272, 640), "post": R(190, 272, 640),
        "flare": FULL, "rim": FULL, "floor": FULL, "sides": FULL, "stands": FULL,
        "middle": FULL, "upright": R(82, 248, 854), "full": FULL, "back": FULL, "grey": FULL,
        "brush": FULL, "sliders": FULL, "stool": FULL, "pick": FULL, "slices": R(250, 140, 560),
        "top": FULL, "wire": FULL, "solid": FULL, "ray": FULL, "tracing": FULL, "tracing2": DONE, "done": DONE,
        "save": FULL, "pic": FULL, "end": DONE}
TAKES = "abcd"
TOUR = {"full": [(372, 205), (650, 205), (510, 130), (510, 600)], "sides": [(470, 250), (610, 690)], "stands": [(345, 170), (690, 170)],
        "middle": [(510, 395), (640, 700)], "back": [(510, 210), (510, 570)], "done": [(650, 250), (510, 250), (470, 560)],
        "want": [(508, 600), (508, 220)], "page": [(640, 690)], "end": [(720, 560)]}
lines = [l.split("|")[0] for l in open(f"{ROOT}/voice/lines.txt")]
def wavlen(i):
    w = wave.open(f"{ROOT}/voice/{i}.wav"); return w.getnframes() / w.getframerate()

cues = []
for t in TAKES:
    d = f"{ROOT}/amiga/takes/take_{t}"
    for e in json.load(open(d + "/log.json")):
        e["dir"] = d
        if "cue" in e: cues.append((e["cue"], []))
        else: cues[-1][1].append(e)
# the film opens on the finished picture; the second tracing line has the second half of the ray tracing
ev = dict(cues)
finished = [x for x in ev["done"] if "plate" in x][-1]
ev["want"] = [x for x in ev["intro"] if "plate" not in x] + ev["want"]
first = [x for x in ev["intro"] if "plate" in x][0]
ev["want"].insert(0, dict(first, own=False))
ev["intro"] = [dict(finished, hold=1.0)]
h = len(ev["tracing"]) // 2
ev["tracing"], ev["tracing2"] = ev["tracing"][:h], ev["tracing"][h:]
cues = [(i, ev[i]) for i in lines]
assert [c for c, _ in cues] == lines, [c for c, _ in cues]

# every cue becomes a list of steps [seconds, plate, pointer position or None, sprite, ring]
plate, pos, sprite, hidden, lastown = None, (700, 300), None, False, None
timeline = []
for name, ev in cues:
    steps = []          # [dur, plate, ptr(start,end), sprite, ring, stretchable]
    def put(dur, ring=False, kind="", to=None):
        a = pos; b = to or pos
        steps.append([dur, plate, None if (hidden or own) else (a, b), sprite, ring, kind])
    own = False
    if ev and plate is None: plate = next(e["dir"] + "/" + e["plate"] for e in ev if "plate" in e)
    for e in ev:
        if "sprite" in e:
            if sprite is None or True: sprite = (e["dir"] + "/" + e["sprite"], tuple(e["origin"]))
        elif "move" in e:
            to = tuple(e["move"]); d = math.dist(pos, to)
            if d > 3:
                own = lastown == plate
                put(0.3 + d / 620, kind="move", to=to); pos = to
        elif "click" in e:
            if e["click"] == 1:
                own = lastown == plate
                put(0.3, ring=tuple(pos), kind="click")
        elif "enter" in e: own = False; put(0.25, kind="enter")
        elif "plate" in e:
            plate = e["dir"] + "/" + e["plate"]
            own = e.get("own", False) or plate == lastown
            if own:
                lastown = plate; hidden = False
                if "at" in e: pos = tuple(e["at"])
            if "walk" in e: put(1 / 15, kind="walk")
            elif e.get("menu"): put(e.get("hold", 0.1), kind="menu")
            elif own and "at" in e: put(e.get("hold", 0.25), kind="hold")
            elif "typed" in e: put(0.12, kind="typed")
            elif "ray" in e: put(0.2, kind="ray")
            elif "live" in e: put(0.12, kind="live")
            else: put(e.get("hold", 0.15), kind="hold")
    if name == "menu":            # the menu closes and the program's crosshair is not yet anywhere
        for s in steps:
            if s[5] != "menu": s[2] = None
    have = sum(s[0] for s in steps)
    want = wavlen(name) + 1.4
    if name == "done": want += 0.8
    if name == "end": want += 1.6
    rays = [s for s in steps if s[5] == "ray"]
    if rays and name.startswith("tracing"):
        for s in rays: s[0] = want / len(rays)
        have = sum(s[0] for s in steps)
    slack = want - have
    if slack < -1.0:                                   # hurry the pointer so that it keeps up with him
        quick = [s for s in steps if s[5] in ("move", "walk", "typed", "menu", "live")]
        base = sum(s[0] for s in quick)
        if base:
            f = max(0.5, 1 + (slack + 1.0) / base)
            for s in quick: s[0] *= f
    if slack > 0 and steps:
        slow = [s for s in steps if s[5] in ("move", "walk", "typed", "menu")]
        base = sum(s[0] for s in slow)
        if base:
            f = min(1.4, 1 + slack / base)
            for s in slow: s[0] *= f
            slack -= base * (f - 1)
        rests = [s for s in steps if s[5] in ("click", "enter")]
        share = min(slack / (len(rests) + 1.6), 1.4)
        for s in rests: s[0] += share
        slack -= share * len(rests)
        steps[-1][0] += max(0, slack)
    if name in TOUR and steps and steps[-1][0] > 3.0:
        last = steps.pop(); rest = last[0] - 0.5; pts = TOUR[name]
        steps.append([0.5] + last[1:])
        for q in pts:
            steps.append([rest / len(pts) * 0.65, last[1], (pos, q), sprite, None, "tour"])
            steps.append([rest / len(pts) * 0.35, last[1], (q, q), sprite, None, "tour"]); pos = q
    timeline.append((name, steps))
    print(f"{name:8} voice {wavlen(name):5.1f} shown {sum(s[0] for s in steps):5.1f} last {steps[-1][0] if steps else 0:4.1f}")

total = sum(s[0] for _, st in timeline for s in st)
print("total", round(total, 1))

# narration track
rate = 22050
sound = array.array("h", [0]) * int((total + 0.5) * rate)
t = 0.0
for name, steps in timeline:
    w = wave.open(f"{ROOT}/voice/{name}.wav"); assert w.getframerate() == rate and w.getnchannels() == 1
    a = array.array("h", w.readframes(w.getnframes()))
    k = int((t + 0.2) * rate); sound[k:k + len(a)] = a
    t += sum(s[0] for s in steps)
sound = sound[:int(total * rate)]
with wave.open(OUT + ".wav", "wb") as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(rate); w.writeframes(sound.tobytes())

cache = {}
def load(p):
    if p not in cache:
        if len(cache) > 60: cache.clear()
        im = Image.open(p).convert("RGB"); c = Image.new("RGB", im.size)
        c.paste(im.crop((82, 42, 936, 728)), (82, 42)); cache[p] = c
    return cache[p]
sprites = {}
def ease(u): return u * u * (3 - 2 * u)
def frame(plate, ptr, spr, ring, view):
    im = load(plate)
    if ptr or ring:
        im = im.copy()
        if ring:
            ImageDraw.Draw(im).ellipse((ring[0] - 13, ring[1] - 13, ring[0] + 13, ring[1] + 13), outline=(255, 230, 60), width=3)
        if ptr and spr:
            if spr[0] not in sprites: sprites[spr[0]] = Image.open(spr[0]).convert("RGBA")
            s = sprites[spr[0]]; im.paste(s, (ptr[0] - spr[1][0], ptr[1] - spr[1][1]), s)
    x, y, w, h = view
    x0, y0 = math.floor(x), math.floor(y); x1, y1 = math.ceil(x + w), math.ceil(y + h)
    big = im.crop((x0, y0, x1, y1)).resize(((x1 - x0) * 3, (y1 - y0) * 3), Image.NEAREST)
    return big.resize((1920, 1080), Image.BICUBIC, box=((x - x0) * 3, (y - y0) * 3, (x - x0 + w) * 3, (y - y0 + h) * 3))

enc = subprocess.Popen(["nice", "-n", "10", "ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "1920x1080",
    "-r", str(FPS), "-i", "-", "-i", OUT + ".wav", "-af", "loudnorm=I=-15.4:TP=-3:LRA=9,volume=0.6dB,alimiter=limit=0.72:level=false", "-ar", "48000",
    "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-pix_fmt", "yuv420p", "-threads", "4",
    "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart", "-shortest", OUT], stdin=subprocess.PIPE)
now, n, lastkey, data, last_view = 0.0, 0, None, None, VIEW["intro"]
for k, (name, steps) in enumerate(timeline):
    target, begin, length = VIEW[name], now, sum(s[0] for s in steps)
    view_from = last_view
    for dur, pl, ptr, spr, ring, kind in steps:
        start, now = now, now + dur
        while n / FPS < now:
            tt = n / FPS
            part = min(1, max(0, (tt - begin) / length))
            grow = 1 + (0.09 if name == "intro" else 0.06) * (part if k % 2 else 1 - part)
            x, y, w, h = target
            drift = (x - w * (grow - 1) / 2, y - h * (grow - 1) / 2, w * grow, h * grow)
            u = ease(min(1, max(0, (tt - begin) / 0.9)))
            view = last_view = tuple(round(a + (b - a) * u, 1) for a, b in zip(view_from, drift))
            p = None
            if ptr:
                v = ease(min(1, max(0, (tt - start) / dur))) if dur else 1
                p = (round(ptr[0][0] + (ptr[1][0] - ptr[0][0]) * v), round(ptr[0][1] + (ptr[1][1] - ptr[0][1]) * v))
            rg = ring if ring and tt - start < 0.25 else None
            key = (pl, p, spr, rg, view)
            if key != lastkey: data = frame(*key).tobytes(); lastkey = key
            enc.stdin.write(data); n += 1
enc.stdin.close(); assert enc.wait() == 0
os.remove(OUT + ".wav")
print("frames", n, "seconds", round(n / FPS, 2))
