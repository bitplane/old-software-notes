#!/usr/bin/python3
"""Cut the film from the stills, the position log and the voice lines.
edit.py WORK OUT.mp4   (WORK holds take/, voice/, film/script.tsv, render.png)"""
import json, math, subprocess, sys, wave
from functools import lru_cache
from PIL import Image

W, OUT = sys.argv[1], sys.argv[2]
FPS, LEAD, TAIL = 30, .3, .45
PARTS = "project post knob paint save ground stage light sky sub render show".split()
ASPECT = 1.4                      # screen picture is stretched back to the Amiga's pixel shape
FULL = [68, 100, 888, 462]
OFF = (-3, -2)                    # where the pointer lands, from the position asked for
RENDERVIEW = [68, 100, 888, 462]

lines = dict(l.rstrip("\n").split("|", 1) for l in open(f"{W}/film/script.tsv"))
def voice(c):
    with wave.open(f"{W}/voice/{c}.wav") as w: return w.getnframes() / w.getframerate()

events = []
for p in PARTS:
    ev = json.load(open(f"{W}/take/{p}.json"))
    events += ev

meta = json.load(open(f"{W}/film/pointer.json"))
SPRITE, HOT, OFF = Image.open(f"{W}/film/pointer.png").convert("RGBA"), meta["hot"], (-3, -2)

# beats: [kind, picture, pointer_from, pointer_to, seconds, view, stretchable weight]
cues = []                          # (id, [beats])
cur = None; P = [520, 330]; view = FULL; beats = None
def beat(kind, img, a, b, t, w=0): beats.append([kind, img, a, b, t, view, w])
for e in events:
    k = e["k"]
    if k == "cue":
        view = e["view"]; beats = []; cues.append((e["name"], beats))
    elif k == "view": view = e["view"]
    elif beats is None:
        if k == "still": cur = e["f"]
    elif k == "move":
        a, b = P, e["to"]; d = math.hypot(b[0] - a[0], b[1] - a[1])
        if cur: beat("move", cur, a, b, .22 + d / 650)
        P = b
    elif k == "press": beat("raw", e["f"], P, P, .28)
    elif k == "tap": beat("sprite", cur, P, P, .08)
    elif k == "type": cur = e["f"]; beat("sprite", cur, P, P, .16)
    elif k == "live": cur = None; P = e["at"]; beat("raw", e["f"], P, P, max(e["dur"], .07), w=0)
    elif k == "still":
        cur = e["f"]; tag = e.get("tag", "")
        if tag == "picture": beat("raw", cur, P, P, 2.0, w=3)
        else: beat("sprite", cur, P, P, .3 if tag in ("pt", "") else .45, w=1)
    elif k == "cut": pass

# opening and closing over the finished picture
def picture_cue(name, extra=0):
    return (name, [["render", None, None, None, voice(name) + LEAD + TAIL + extra, None, 0]])
cues = [picture_cue("intro", .6), ("intro2", [["sprite", "boot/0001.png", [991, 743], [991, 743], voice("intro2") + LEAD + TAIL, FULL, 1]])] + cues + [picture_cue("outro", .3), picture_cue("outro2", 2.5)]

k = [c[0] for c in cues].index("project")
_, proj = cues.pop(k)
i = [c[0] for c in cues].index("intro2")
splash = cues[i][1][0]; splash[4] = 1.6; splash[6] = 0
cues[i] = ("opening", [splash] + proj)
with wave.open(f"{W}/voice/intro2.wav") as a, wave.open(f"{W}/voice/project.wav") as b, wave.open(f"{W}/voice/opening.wav", "wb") as o:
    o.setparams(a.getparams())
    o.writeframes(a.readframes(a.getnframes()) + bytes(int(.35 * a.getframerate()) * a.getsampwidth() * a.getnchannels()) + b.readframes(b.getnframes()))
lines["opening"] = lines["intro2"] + " " + lines["project"]

for name, bs in cues:
    need = voice(name) + LEAD + TAIL
    have = sum(b[4] for b in bs)
    print(f"{name:12} voice {voice(name):5.1f}  action {have:5.1f}", flush=True)
    if have < need:
        ws = sum(b[6] for b in bs)
        if ws:
            for b in bs: b[4] += (need - have) * b[6] / ws
        else: bs[-1][4] += need - have
    elif have > need + 3.4:
        k = max(.45, (need + 3.4) / have)
        for b in bs: b[4] *= k

screen = lru_cache(maxsize=12)(lambda f: Image.open(f"{W}/take/{f}").convert("RGB"))
render = Image.open(f"{W}/render.png").convert("RGB")

def fit(crop):
    """grow the wanted rectangle to the shape of the output, kept inside the picture"""
    x, y, w, h = crop
    if crop == FULL: return tuple(crop)
    want = 1920 / 1080 * ASPECT
    if w / h < want: nw, nh = h * want, h
    else: nw, nh = w, w / want
    if nw > FULL[2]: nw, nh = FULL[2], min(FULL[3], FULL[2] / want)
    nx = min(max(x + w / 2 - nw / 2, FULL[0]), FULL[0] + FULL[2] - nw)
    ny = min(max(y + h / 2 - nh / 2, FULL[1]), FULL[1] + FULL[3] - nh)
    return (nx, ny, nw, nh)

@lru_cache(maxsize=2)
def frame(img, px, py, crop, sprite):
    base = screen(img)
    if sprite:
        base = base.copy()
        base.paste(SPRITE, (round(px + OFF[0] - HOT[0]), round(py + OFF[1] - HOT[1])), SPRITE)
    x, y, w, h = crop
    s = min(1920 / w, 1080 / (h * ASPECT))
    ow, oh = round(w * s), round(h * ASPECT * s)
    pic = base.resize((ow, oh), Image.BICUBIC, box=(x, y, x + w, y + h))
    out = Image.new("RGB", (1920, 1080), (0, 0, 0))
    out.paste(pic, ((1920 - ow) // 2, (1080 - oh) // 2))
    return out.tobytes()

def render_frame(z):
    """the program's own picture, z times closer than whole"""
    w, h = render.width / z, render.height / z
    box = ((render.width - w) / 2, (render.height - h) * .45, (render.width + w) / 2, (render.height - h) * .45 + h)
    out = Image.new("RGB", (1920, 1080), (0, 0, 0)); out.paste(render.resize((1440, 1080), Image.BICUBIC, box=box), (240, 0))
    return out.tobytes()
MOVES = {"intro": (1.0, 1.16), "intro2": (1.16, 1.02), "outro": (1.0, 1.14), "outro2": (1.14, 1.0)}
GROW = .05                        # screen scenes creep in by this much, from outside, so nothing is cut off

silent = OUT + ".video.mp4"
enc = subprocess.Popen(["nice", "-n", "10", "ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24",
    "-s", "1920x1080", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-threads", "4", "-preset", "medium",
    "-crf", "19", "-pix_fmt", "yuv420p", silent], stdin=subprocess.PIPE)
t = 0.0; n = 0; starts = []; shown = None; times = []
for name, bs in cues:
    starts.append((name, n / FPS))
    cue_first = n; cue_len = max(1, round(sum(b[4] for b in bs) * FPS))
    for kind, img, a, b, dur, v, _ in bs:
        t += dur; end = round(t * FPS); first = n
        while n < end:
            q = min(1.0, (n - cue_first) / cue_len)
            if kind == "render":
                z0, z1 = MOVES[name]
                enc.stdin.write(render_frame(z0 + (z1 - z0) * q)); shown = None; n += 1; continue
            target = fit(v)
            if shown is None: shown = target
            else:  # ease the zoom toward where the talk is
                shown = tuple(s + (g - s) * .14 for s, g in zip(shown, target))
                if max(abs(s - g) for s, g in zip(shown, target)) < .8: shown = target
            u = (n - first + 1) / max(1, end - first); u = u * u * (3 - 2 * u)
            px, py = a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u
            g = 1 + GROW * (1 - q)
            x0, y0, w0, h0 = shown
            crop = (round(x0 - w0 * (g - 1) / 2, 1), round(y0 - h0 * (g - 1) / 2, 1), round(w0 * g, 1), round(h0 * g, 1))
            sp = kind in ("move", "sprite")
            enc.stdin.write(frame(img, round(px) if sp else 0, round(py) if sp else 0, crop, sp))
            n += 1
enc.stdin.close(); assert enc.wait() == 0

total = n / FPS
with wave.open(f"{W}/voice/{cues[0][0]}.wav") as w0: ch, sw, rate = w0.getparams()[:3]
mix = OUT + ".wav"; pos = 0
with wave.open(mix, "wb") as m:
    m.setnchannels(ch); m.setsampwidth(sw); m.setframerate(rate)
    for name, start in starts:
        at = round((start + LEAD) * rate); assert at >= pos, name
        m.writeframes(bytes((at - pos) * ch * sw))
        with wave.open(f"{W}/voice/{name}.wav") as p: data = p.readframes(p.getnframes()); cnt = p.getnframes()
        m.writeframes(data); pos = at + cnt
    m.writeframes(bytes((round(total * rate) - pos) * ch * sw))
subprocess.run(["nice", "-n", "10", "ffmpeg", "-y", "-v", "error", "-i", silent, "-i", mix, "-map", "0:v", "-map", "1:a",
    "-c:v", "copy", "-af", "pan=stereo|c0=c0|c1=c0,loudnorm=I=-16.5:TP=-3:LRA=7", "-ar", "48000", "-c:a", "aac", "-b:a", "160k",
    "-movflags", "+faststart", "-map_metadata", "-1", OUT], check=True)
with open(f"{W}/film/timeline.tsv", "w") as f:
    for name, s in starts: f.write(f"{int(s//60)}:{s%60:05.2f}\t{name}\t{lines[name]}\n")
print(f"{total:.1f} s, {n} frames", flush=True)
