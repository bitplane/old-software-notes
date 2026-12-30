#!/usr/bin/env python3
"""edit.py CAPDIR VOICEDIR OUT.mp4 : cut the stills into the film. The pointer (the Amiga's own, lifted from the
screen) is moved between the logged positions at 30 pictures a second; one spoken line starts at each cue."""
import json, math, os, re, subprocess, sys, wave
from PIL import Image
CAP, VOICE, OUT = sys.argv[1:4]; FPS = 30
SECTIONS = "intro settings first pts_a pts_b pts_c markers save_ interp chart colour iso profile".split()
# views: x, y, width, height on the 1024x768 capture; "full" is the whole window
VIEWS = {"full": (84, 42, 854, 682), "map": (64, 64, 920, 518), "menu": (84, 42, 480, 270)}
extra = json.load(open(f"{CAP}/views.json")); VIEWS.update(extra)
sprite = Image.open(f"{CAP}/sprite.png"); cache = {}
def load(n):
    if n not in cache:
        if len(cache) > 12: cache.clear()
        cache[n] = Image.open(f"{CAP}/{n}").convert("RGB")
    return cache[n]

# ---- read the log into one segment per cue
segs = []; cur = None; ptr = None; img = None; view = "full"; shown = True
for s in SECTIONS:
    for op in json.load(open(f"{CAP}/{s}.json")):
        k = op[0]
        if k == "start":
            if ptr is None: ptr = (op[1], op[2])
        elif k == "cue": cur = {"name": op[1], "ev": []}; segs.append(cur)
        elif cur is None:
            if k == "move": ptr = (op[1], op[2])
            if k == "img": img = op[1]
        elif k == "view": cur["ev"].append(("view", op[1]))
        elif k == "move":
            d = math.dist(ptr, (op[1], op[2])); ptr = (op[1], op[2])
            if d > 1: cur["ev"].append(("move", ptr, min(1.0, .28 + d/650)))
        elif k == "press": cur["ev"].append(("wait", .16))
        elif k == "img": cur["ev"].append(("img", op[1], True, .10 + op[2]))
        elif k == "baked": cur["ev"].append(("img", op[1], False, op[2]))
        elif k == "hold": cur["ev"].append(("wait", op[1]))

iso = open(f"{CAP}/iso.name").read(); contour = open(f"{CAP}/contour.name").read()
def shot(n, t): return ("img", n, False, t)
segs = [{"name": "intro", "ev": [("cut", "full"), shot(iso, 8.0)]},
        {"name": "why", "ev": [("view", "knobi"), shot(iso, 4.0), ("view", "full"), shot(contour, 4.5)]}] + segs
segs.append({"name": "end", "ev": [("view", "full"), shot(iso, 3.0), ("view", "knobi"), shot(iso, 2.0), ("view", "full"), shot(iso, 2.0)]})

def dur(wav):
    with wave.open(wav) as w: return w.getnframes() / w.getframerate()

# ---- render
first_img = next(e[1] for sg in segs for e in sg["ev"] if e[0] == "img")
img = img or first_img
W, H = 1920, 1080
def frame(img, shown, ptr, crop, memo={}):
    key = (img, shown, ptr, crop)
    if memo.get("k") == key: return memo["f"]
    x, y, w, h = crop; r = min(W/w, H/h); ow, oh = round(w*r/2)*2, round(h*r/2)*2
    bx, by = int(x), int(y); part = load(img).crop((bx, by, bx+int(w)+2, by+int(h)+2)).convert("RGBA")
    if shown: part.paste(sprite, (ptr[0]-12-bx, ptr[1]-7-by), sprite)
    big = part.convert("RGB").resize((part.width*2, part.height*2), Image.NEAREST)
    pic = big.resize((ow, oh), Image.BILINEAR, box=((x-bx)*2, (y-by)*2, (x-bx+w)*2, (y-by+h)*2), reducing_gap=None)
    out = Image.new("RGB", (W, H), (24, 24, 24)); out.paste(pic, ((W-ow)//2, (H-oh)//2))
    memo["k"] = key; memo["f"] = out.tobytes(); return memo["f"]

enc = subprocess.Popen(["nice", "-n", "10", "ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24",
    "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-threads", "4", "-preset", "veryfast", "-crf", "18",
    "-pix_fmt", "yuv420p", OUT + ".video.mp4"], stdin=subprocess.PIPE)
n = 0; ptr = None; crop = None; shown = True
for s in SECTIONS:
    for op in json.load(open(f"{CAP}/{s}.json")):
        if op[0] == "start": ptr = ptr or (op[1], op[2])
marks = []; timeline = []; goal = VIEWS["full"]; frm = goal; zt = 1.0
def emit(seconds, mover=None):
    global n, ptr, crop, zt, moving
    count = max(1, round(seconds*FPS)); a = ptr
    for i in range(count):
        if mover:
            u = (i+1)/count; u = u*u*(3-2*u)
            ptr = (round(a[0]+(mover[0]-a[0])*u), round(a[1]+(mover[1]-a[1])*u))
        zt = min(1.0, zt + 1/(.7*FPS)); e = zt*zt*(3-2*zt)
        crop = tuple(p+(q-p)*e for p, q in zip(frm, goal))
        # a slow breath of the camera, outwards only, so no dialog is ever cut
        k = 1 + .035*(.5 - .5*math.cos(2*math.pi*n/(FPS*7.0)))
        cx, cy = crop[0]+crop[2]/2, crop[1]+crop[3]/2
        c = tuple(round(v, 2) for v in (cx-crop[2]*k/2, cy-crop[3]*k/2, crop[2]*k, crop[3]*k))
        enc.stdin.write(frame(img, shown, ptr, c)); n += 1
crop = goal
for sg in segs:
    name, ev = sg["name"], sg["ev"]; start = n
    lines = [f"{VOICE}/{name}.wav"] + ([f"{VOICE}/{name}_2.wav"] if os.path.exists(f"{VOICE}/{name}_2.wav") else [])
    lens = [dur(w) for w in lines]; v = sum(lens) + .6*(len(lines)-1)
    natural = sum(e[2] if e[0] == "move" else e[1] if e[0] == "wait" else e[3] if e[0] == "img" else 0 for e in ev)
    pace = max(.5, min(1.0, (v + 2.8) / natural))
    natural *= pace; want = v + .8; spare = max(0, want - natural)
    stills = sum(1 for e in ev if e[0] in ("img", "move"))
    pad = min(.45, spare / max(1, stills))   # spread the slack over the actions, the rest at the end
    for e in ev:
        if e[0] == "cut": frm = goal = crop = VIEWS[e[1]]
        elif e[0] == "view":
            g = VIEWS[e[1]]
            if g != goal: frm, goal, zt = crop, g, 0.0
        elif e[0] == "move": emit(e[2]*pace, e[1])
        elif e[0] == "wait": emit(e[1]*pace)
        else:
            img, shown = e[1], e[2]; emit(e[3]*pace + pad)
    if (n-start)/FPS < want: emit(want - (n-start)/FPS)
    at = start/FPS + .3; L = (n-start)/FPS
    for i, (w, d) in enumerate(zip(lines, lens)):
        marks.append((name, at, w, d))
        if i+1 < len(lines): at += d + max(.5, min(4.5, L - sum(lens) - .9))
    timeline.append(f"{name}\t{start/FPS:.2f}\t{n/FPS:.2f}\tvoice {v:.2f}\tpace {pace:.2f}")
emit(1.5)
enc.stdin.close(); assert enc.wait() == 0
total = n / FPS
end = 0
for name, t, w, d in marks:
    if t - end > 4.0: print(f"quiet {t-end:.1f} s before {name} at {t:.1f}")
    end = t + d
print(f"quiet at end {total-end:.1f}")
print("\n".join(timeline)); print("total", total)
open(OUT + ".timeline.tsv", "w").write("\n".join(timeline) + "\n")
# ---- sound
with wave.open(marks[0][2]) as w: ch, sw, rate = w.getnchannels(), w.getsampwidth(), w.getframerate()
with wave.open(OUT + ".voice.wav", "wb") as m:
    m.setnchannels(ch); m.setsampwidth(sw); m.setframerate(rate); at = 0
    for name, t, wav, v in marks:
        s = round(t*rate); assert s >= at, name
        with wave.open(wav) as w:
            assert (w.getnchannels(), w.getsampwidth(), w.getframerate()) == (ch, sw, rate)
            c = w.getnframes(); m.writeframes(bytes((s-at)*ch*sw)); m.writeframes(w.readframes(c))
        at = s + c
    m.writeframes(bytes((round(total*rate) - at)*ch*sw))
chain = "aresample=48000,pan=stereo|c0=c0|c1=c0,loudnorm=I=-16.5:TP=-3:LRA=7"
r = subprocess.run(["ffmpeg", "-nostdin", "-hide_banner", "-i", OUT+".voice.wav", "-af", chain+":print_format=json", "-f", "null", "-"], capture_output=True, text=True)
j = json.loads(re.findall(r"\{[^{}]+\}", r.stderr)[-1])
chain += f":measured_I={j['input_i']}:measured_LRA={j['input_lra']}:measured_TP={j['input_tp']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true"
subprocess.run(["ffmpeg", "-nostdin", "-y", "-loglevel", "error", "-i", OUT+".video.mp4", "-i", OUT+".voice.wav", "-map", "0:v", "-map", "1:a",
    "-c:v", "copy", "-af", chain, "-c:a", "aac", "-ar", "48000", "-b:a", "160k", "-t", f"{total:.3f}", "-map_metadata", "-1", "-movflags", "+faststart", OUT], check=True)
