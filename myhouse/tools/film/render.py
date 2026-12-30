#!/usr/bin/env python3
"""render.py TAKE VOICE OUT.mp4 [--plan]  - cut the stills to the spoken lines; pointer and zooms at 30 a second."""
import json, math, os, subprocess, sys, wave
from functools import lru_cache
from PIL import Image, ImageDraw, ImageFont
TAKE, VOICE, OUT = sys.argv[1:4]; FPS = 30
ev = json.load(open(f"{TAKE}/events.json"))
def wlen(i):
    with wave.open(f"{VOICE}/{i}.wav") as w: return w.getnframes() / w.getframerate()
lines = []
for e in ev:
    if e["t"] == "line": lines.append((e["id"], [], e))
    elif lines: lines[-1][1].append(e)
back = [l for l in lines if l[0] == "23"][0]
turned = [e for e in back[1] if e["t"] == "turn"]
lines.append(("23b", turned[::-1][1:], dict(turned[-1], t="line", id="23b")))     # the same turning, dragged back again
lines.sort(key=lambda l: l[0])
one = [e for l in lines if l[0] == "01" for e in l[1] if e["t"] == "turn"][:19][::-1]     # end as it opened: whole house
for n, l in enumerate(lines):
    if l[0] == "26":
        lines[n] = ("26", [l[1][0]] + one[1:] + [dict(t="hold", s=1.8)], dict(one[0], t="line", id="26"))
for lid, evs, _ in lines:                             # slow creeps of the view where the picture would stand still
    if lid == "14":
        k = next(i for i, e in enumerate(evs) if e["t"] == "click"); evs.insert(k + 1, dict(t="view", r=[30, 20, 1100], over=3.5))
    if lid == "15":                                  # get to the storey tabs without waiting
        for e, f in zip([e for e in evs if e["t"] == "at"], (0.2, 0.34, 0.43, 0.5)): e["f"] = f
        evs += [dict(t="at", f=0.72), dict(t="view", r=[0, 0, 1152], over=3.0), dict(t="at", f=0.87), dict(t="view", r=[240, 165, 710], over=2.5)]
    if lid == "25":
        k = next(i for i, e in enumerate(evs) if e["t"] == "key" and e.get("label") == "Return") - 1; evs.insert(k, dict(t="view", r=[220, 80, 720], over=3.5))                       # the opening 3D shots were taken after the drawing
first = dict(lines[0][2])
def nominal(e, p):
    t = e["t"]
    if t == "move": return min(1.0, 0.28 + math.dist(p, e["pos"]) / 750)
    if t == "turn": return 0.13
    if t == "down": return 0.35
    if t == "click": return 0.45
    if t == "key": return 0.45
    if t == "type": return 0.15
    if t == "hold": return e["s"]
    return 0
T = 0.0; p = first["pos"]; segs = []; views = []; voice = []; marks = []
img, cur = first["img"], first["cur"]
for lid, evs, begin in lines:
    segs.append((T, T + 0.001, dict(begin, t="jump"), begin["pos"], begin["img"], begin["cur"])); p, img, cur = begin["pos"], begin["img"], begin["cur"]
    wl = wlen(lid); start = T; voice.append((lid, start + 0.15))
    q = p; total = 0
    for e in evs:
        total += nominal(e, q); q = e.get("pos", q)
    speed = min(1.0, max(0.7, (wl + 1.0) / total)) if total else 1.0
    clock = start
    turns = sum(e["t"] == "turn" for e in evs)
    other = total - 0.13 * turns
    each = max(0.1, min(0.5, (wl + 0.3 - other) / turns)) if turns else 0
    for e in evs:
        if e["t"] == "at": clock = max(clock, start + 0.15 + e["f"] * wl); continue
        if e["t"] == "view": views.append((clock, [108, 60, 1038] if e["r"] == [106, 62, 1040] else e["r"], e["over"])); continue
        d = each if e["t"] == "turn" else nominal(e, p) * speed
        if d == 0: continue
        segs.append((clock, clock + d, e, p, img, cur))
        clock += d; p = e.get("pos", p); img, cur = e.get("img", img), e.get("cur", cur)
    T = max(start + 0.15 + wl + 0.3, clock + 0.15)
    marks.append((lid, start, T, wl, clock))
total_frames = round(T * FPS)
if "--plan" in sys.argv:
    for m in marks: print("%s %7.2f %7.2f voice %.1f act-end %.1f" % (m[0], m[1], m[2], m[3], m[4] - m[1]))
    print("length", round(T, 1)); sys.exit()

def ease(u): u = min(1, max(0, u)); return u * u * (3 - 2 * u)
def clampv(r):
    x, y, w = r; h = w * 9 / 16
    return (min(max(x, 0), 1152 - w), min(max(y, 0), 648 - h), w)
def view_at(t):
    cur_r = clampv(views[0][1])
    for i, (t0, r, over) in enumerate(views):
        if t < t0: break
        r = clampv(r)
        t1 = views[i + 1][0] if i + 1 < len(views) else 1e9
        u = ease((min(t, t1) - t0) / over) if over else 1
        cur_r = tuple(a + (b - a) * u for a, b in zip(cur_r, r))
    return cur_r
@lru_cache(maxsize=6)
def big(name): return Image.open(f"{TAKE}/{name}").convert("RGB").resize((3456, 1944), Image.LANCZOS)
@lru_cache(maxsize=4)
def base(name, x, y, w):
    im = big(name); W, H = im.size                       # rounding must not push the view over the edge
    bw = min(w * 3, W, H * 16 / 9); bh = min(bw * 9 / 16, H)
    bx = min(max(x * 3, 0), W - bw); by = min(max(y * 3, 0), H - bh)
    return im.resize((1920, 1080), Image.BILINEAR, box=(bx, by, min(bx + bw, W), min(by + bh, H)))
@lru_cache(maxsize=64)
def pointer(name, s):
    im = Image.open(f"{TAKE}/{name}").convert("RGBA")
    return im.resize((max(1, round(im.width * s)), max(1, round(im.height * s))), Image.BICUBIC)
font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 46)
NAMES = {"Tab": "Tab", "Del": "Del", "Esc": "Esc", "X": "X", "Ctrl+E": "Ctrl+E", "Return": "Enter", "Right": "\u2192", "Left": "\u2190", "Up": "\u2191", "Down": "\u2193"}

ff = subprocess.Popen(["nice", "-n", "10", "ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24",
    "-s", "1920x1080", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-threads", "4", "-preset", "veryfast", "-crf", "18",
    "-pix_fmt", "yuv420p", "-movflags", "+faststart", OUT + ".video.mp4"], stdin=subprocess.PIPE)
si = 0; last_key = (-9, ""); state = (first["img"], first["cur"], first["pos"])
for n in range(total_frames):
    t = n / FPS
    while si < len(segs) and t >= segs[si][1]:
        _, _, e, _, _, _ = segs[si]
        if "img" in e: state = (e["img"], e["cur"], e["pos"])
        si += 1
    name, c, pos = state; click_age = None
    if si < len(segs) and t >= segs[si][0]:
        t0, t1, e, p0, im0, c0 = segs[si]; u = (t - t0) / (t1 - t0); k = e["t"]
        if k in ("move", "drag"):
            v = ease(u) if k == "move" else u
            pos = [p0[0] + (e["pos"][0] - p0[0]) * v, p0[1] + (e["pos"][1] - p0[1]) * v]; name, c = im0, c0
        elif k == "jump": name, c, pos = im0, c0, p0
        elif k == "turn":
            pos = [p0[0] + (e["pos"][0] - p0[0]) * u, p0[1] + (e["pos"][1] - p0[1]) * u]; name, c = (e["img"], e["cur"]) if u > 0.5 else (im0, c0)
        elif k in ("click", "key", "type", "down"):
            pos = e["pos"]
            if t - t0 >= min(0.12, (t1 - t0) / 2): name, c = e["img"], e["cur"]
            else: name, c = im0, c0
            if k in ("click", "down"): click_mark = (t0, e["pos"])
            if k == "key" and e.get("label") in NAMES: last_key = (t0, NAMES[e["label"]])
    x, y, w = view_at(t); z = 1920 / w
    fr = base(name, round(x * 4) / 4, round(y * 4) / 4, round(w * 4) / 4).copy()
    px, py = (pos[0] - x) * z, (pos[1] - y) * z
    cm = globals().get("click_mark")
    if cm and 0 <= t - cm[0] < 0.4:
        a = (t - cm[0]) / 0.4; r = 10 + 34 * a
        cx, cy = (cm[1][0] - x) * z, (cm[1][1] - y) * z
        ImageDraw.Draw(fr).ellipse([cx - r, cy - r, cx + r, cy + r], outline=(230, 120, 0), width=max(2, int(6 * (1 - a))))
    s = min(2.6, max(1.6, z * 0.75)); pim = pointer(c[0], s)
    fr.paste(pim, (round(px - c[1] * s), round(py - c[2] * s)), pim)
    if 0 <= t - last_key[0] < 0.9:
        d = ImageDraw.Draw(fr); txt = last_key[1]; tw = d.textlength(txt, font=font)
        bx = 1840 - tw - 60
        d.rounded_rectangle([bx, 950, 1840, 1030], 14, fill=(245, 245, 245), outline=(70, 70, 70), width=4)
        d.text((bx + 30, 962), txt, font=font, fill=(20, 20, 20))
    ff.stdin.write(fr.tobytes())
ff.stdin.close(); assert ff.wait() == 0
with wave.open(f"{VOICE}/01.wav") as w: pr = w.getparams()
mix = bytearray(int(total_frames / FPS * pr.framerate) * pr.sampwidth)
for lid, at_ in voice:
    with wave.open(f"{VOICE}/{lid}.wav") as w: d = w.readframes(w.getnframes())
    o = int(at_ * pr.framerate) * pr.sampwidth; mix[o:o + len(d)] = d
mix = mix[: int(total_frames / FPS * pr.framerate) * pr.sampwidth]
with wave.open(OUT + ".voice.wav", "wb") as w: w.setparams(pr); w.writeframes(bytes(mix))
subprocess.run(["nice", "-n", "10", "ffmpeg", "-y", "-loglevel", "error", "-i", OUT + ".video.mp4", "-i", OUT + ".voice.wav",
    "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-af", "pan=stereo|c0=c0|c1=c0,loudnorm=I=-16.5:TP=-3:LRA=7",
    "-ar", "48000", "-c:a", "aac", "-b:a", "160k", "-shortest", "-movflags", "+faststart", OUT], check=True)
json.dump(marks, open(f"{TAKE}/marks.json", "w"))
print("length", total_frames / FPS)
