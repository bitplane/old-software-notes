#!/usr/bin/env python3
"""cut.py TAKE.json OUT.mp4 [FROM TO] : put the pictures, a pointer, the zooms and the voice together. 1920x1080, 30 a second."""
import json, os, subprocess as sp, sys, wave
from bisect import bisect_right
import numpy as np
from PIL import Image, ImageDraw
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); L = json.load(open(sys.argv[1])); out = sys.argv[2]
FPS, W, HH, BASE = 30, 1920, 1080, 888.0
marks = {n: t for t, n in L["marks"]}
COLD = [("Q1", 0.6)]; # --- cold open: the finished bird turning, taken from the end of the take, under the first lines
cold = [l for l in json.load(open(H + "/cold.json"))]
cl = 0.7; cold_voice = []
for v in cold: cold_voice.append([cl, v[0], v[1]]); cl += v[1] + .45
clen = cl + .5; END_HOLD = 1.6
# where he says nothing for a while, the work runs at double speed or better
tk, ok = [0.], [0.]; free = 0.
def knot(t, rate): ok.append(ok[-1] + (t - tk[-1]) / rate); tk.append(t)
for a, v, d, _ in L["voice"]:
    if a - free > 3: knot(free + .6, 1); knot(a - .4, 2.4)
    free = max(free, a + d)
knot(L["end"], 1)
def outt(t): return float(np.interp(t, tk, ok))
def taken(u): return float(np.interp(u, ok, tk))
total = clen + ok[-1] + END_HOLD
spin = L["spin"]
ft = [f[0] for f in L["frames"]]; pt = [p[0] for p in L["pointer"]]; ct = L["clicks"]; cams = sorted(L["cams"]); cache = {}
def pic(h):
    if h not in cache:
        if len(cache) > 6: cache.pop(next(iter(cache)))
        cache[h] = Image.open(f"{H}/frames/{h}.png").convert("RGB")
    return cache[h]
def ease(f): f = min(1, max(0, f)); return f * f * (3 - 2 * f)
camt = [c[0] for c in cams]
def camera(t):
    """follow the list of zooms, each starting where the one before had got to"""
    cur = (444., 250., 888.)
    for i, (a, x, y, w, d) in enumerate(cams):
        if a > t: break
        e = min(t, cams[i + 1][0] if i + 1 < len(cams) else t); f = ease((e - a) / d)
        cur = tuple(p + (q - p) * f for p, q in zip(cur, (x, y, w)))
    x, y, w = cur; h = w * 9 / 16
    return min(max(x, w / 2), 888 - w / 2), min(max(y, h / 2), 500 - h / 2), w, h
def pointer(t):
    i = bisect_right(pt, t) - 1
    if i < 0: return 444, 250
    a, x0, y0, x1, y1, d = L["pointer"][i]; f = ease((t - a) / d) if d > .1 else min(1, (t - a) / max(d, .001))
    return x0 + (x1 - x0) * f, y0 + (y1 - y0) * f
ARROW = [(0, 0), (0, 16.5), (3.9, 13), (6.4, 18.8), (9, 17.7), (6.5, 12), (11.6, 12)]
def frame(t, show=True):
    cx, cy, w, h = camera(t) if show else (540, 292, 672, 378)
    img = pic(L["frames"][max(0, bisect_right(ft, t) - 1)][1])
    if True:
        k = 1 - .016 * (.5 - .5 * np.cos(2 * np.pi * t / 7)); cx -= w * (1 - k) / 2; cy -= h * (1 - k) / 2; w *= k; h *= k
    im = img.resize((W, HH), Image.Resampling.LANCZOS if w > 700 else Image.Resampling.BICUBIC, box=(max(0, cx - w / 2), max(0, cy - h / 2), cx + w / 2, cy + h / 2))
    if show:
        px, py = pointer(t); s = W / w; d = ImageDraw.Draw(im); q = min(s, 3.0); X, Y = (px - cx + w / 2) * s, (py - cy + h / 2) * s
        i = bisect_right(ct, t) - 1
        if i >= 0 and t - ct[i] < .3:
            f = (t - ct[i]) / .3; r = (5 + 9 * f) * q; d.ellipse((X - r, Y - r, X + r, Y + r), outline=(255, 190, 40), width=max(2, round(2.2 * q * (1 - f))))
        P = [(X + a * q, Y + b * q) for a, b in ARROW]; d.polygon(P, fill=(255, 255, 255)); d.line(P + P[:2], fill=(0, 0, 0), width=round(q * 1.1), joint="curve")
    return im
def shade(im, f): return im if f >= 1 else Image.fromarray((np.asarray(im) * max(0, f)).astype(np.uint8))
def at(t):
    if t < clen:                                # the finished drawing for a moment, then turning
        a = [c for c in ct if c > spin[0] + 2.5][1]; s = spin[0] if t < 2.5 else a + (t - 2.5) * (spin[1] - a) / (clen - 2.5)
        return shade(frame(s, False), min(t / .6, (clen - t) / .5))
    u = t - clen; return shade(frame(min(taken(u), L["end"])), min(1, u / .5, (total - t) / 1.0))
# --- sound
R = 22050; snd = np.zeros(int(total * R) + 1, np.float32)
for t, v, d in cold_voice + [[clen + outt(a), b, c] for a, b, c, _ in L["voice"]]:
    with wave.open(f"{H}/voice/{v}.wav") as w: a = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32)
    i = int(t * R); snd[i:i + len(a)] += a[:len(snd) - i]
wav = out + ".wav"
with wave.open(wav, "wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(R); w.writeframes(np.clip(snd, -32768, 32767).astype(np.int16).tobytes())
if __name__ == "__main__":
    print(f"cold open {clen:.1f} s, whole film {total:.1f} s")
    a, b = (float(v) for v in sys.argv[3:5]) if len(sys.argv) > 4 else (0, total)
    if len(sys.argv) == 4:                      # stills only: every N seconds into a folder of small pictures
        n = float(sys.argv[3]); os.makedirs(H + "/stills", exist_ok=True); ims = [at(i * n).resize((480, 270)) for i in range(int(total / n))]
        for k in range(0, len(ims), 24):
            s = Image.new("RGB", (4 * 484, 6 * 274))
            for j, im in enumerate(ims[k:k + 24]): s.paste(im, (j % 4 * 484, j // 4 * 274))
            s.save(f"{H}/stills/sheet{k // 24}.png")
        sys.exit()
    p = sp.Popen(["nice", "-n", "10", "ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{HH}", "-r", str(FPS), "-i", "-", "-ss", str(a), "-t", str(b - a), "-i", wav,
        "-af", "loudnorm=I=-16.8:TP=-1.5:LRA=7,aresample=48000", "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-threads", "4", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart", "-t", str(round((b - a) * FPS) / FPS), out], stdin=sp.PIPE)
    last = key = None
    for i in range(round(a * FPS), round(b * FPS)): p.stdin.write(at(i / FPS).tobytes())
    p.stdin.close(); sys.exit(p.wait())
