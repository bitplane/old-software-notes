#!/usr/bin/env python3
"""Cut the film from take.py's stills: zooms, a drawn pointer, the narration.

python3 render.py WORK OUT.mp4 [--sheet SHEET.png]
"""
import array, json, subprocess, sys, wave
from pathlib import Path
from PIL import Image, ImageDraw

FPS, OW, OH = 30, 1920, 1080
W, OUT = Path(sys.argv[1]), Path(sys.argv[2])
PARTS = ["ends", "p1", "p2", "p3", "p4", "p5", "p6", "p7", "outro"]
frames, zooms, cues = [], [], []
for part in PARTS:
    T = json.loads((W / f"timeline_{part}.json").read_text())
    n0 = len(frames)
    zooms += [[z[0] + n0, *z[1:]] for z in T["zooms"]]
    cues += [[c[0], c[1] + n0, c[2]] for c in T["cues"]]
    frames += T["frames"]
LEAD = 0.3      # the voice starts this long after its cue


def ease(u):
    return u * u * (3 - 2 * u)


def rects():
    """Crop (cx, cy, w) for every output frame."""
    out, cur, start, frm, dur, k = [], (512, 384, 1366), 0, (512, 384, 1366), 0, 0
    tgt = cur
    for i in range(len(frames)):
        while k < len(zooms) and zooms[k][0] <= i:
            _, cx, cy, w, ramp = zooms[k]
            frm, tgt, start, dur = cur, (cx, cy, w), i, max(1, round(ramp * FPS))
            k += 1
        u = 1 if not dur else min(1, (i - start) / dur)
        cur = tuple(a + (b - a) * ease(u) for a, b in zip(frm, tgt))
        out.append(cur)
    return out


def cursor(h):
    s = 4
    pts = [(0, 0), (0, 17), (4, 13), (7, 20), (10, 19), (7, 12.4), (12, 12)]
    k = h * s / 20
    im = Image.new("RGBA", (int(14 * k) + 8, int(21 * k) + 8), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    p = [(x * k + 4, y * k + 4) for x, y in pts]
    d.polygon(p, fill="white")
    d.line(p + [p[0]], fill="black", width=max(2, int(1.3 * k)), joint="curve")
    return im.resize((im.width // s, im.height // s), Image.LANCZOS)


CURSORS = {}


def compose(base, x, y, w, click):
    f = OW / w
    h = int(round(min(48, max(32, 22 * f))))
    im = base.copy()
    if 0 <= click < 10:
        r = 12 + click * 4
        a = int(230 * (1 - click / 10))
        ring = Image.new("RGBA", (2 * r + 10, 2 * r + 10), (0, 0, 0, 0))
        ImageDraw.Draw(ring).ellipse([5, 5, 2 * r + 5, 2 * r + 5], outline=(255, 225, 40, a), width=5)
        im.paste(ring, (int(x) - r - 5, int(y) - r - 5), ring)
    if h not in CURSORS:
        CURSORS[h] = cursor(h)
    c = CURSORS[h]
    im.paste(c, (int(x) - 1, int(y) - 1), c)
    return im




def trim(cap):
    """Play the slow stretches faster: cues that run on well past the voice."""
    new, newcues, where = [], [], {}
    for k, (cid, start, vlen) in enumerate(cues):
        end = cues[k + 1][1] if k + 1 < len(cues) else len(frames)
        n = end - start
        with wave.open(str(W / "voice" / f"{cid}.wav")) as wv:
            vlen = wv.getnframes() / wv.getframerate()
        want = int((vlen + 0.95) * FPS)
        m = max(want, int(n / cap)) if n > want else n
        newcues.append([cid, len(new), vlen])
        for i in range(m):
            where.setdefault(start + i * n // m, len(new))
            new.append(frames[start + i * n // m])
        new.extend([frames[end - 1]] * max(0, want - m))
    last = 0
    for i in range(len(frames) + 1):
        last = where.get(i, last)
        where[i] = last
    return new, newcues, [[where[z[0]], *z[1:]] for z in zooms]


for cap in (1.0, 1.15, 1.25, 1.35, 1.45, 1.55, 1.65, 1.8, 2.0):
    t = trim(cap)
    if len(t[0]) <= 414 * FPS:
        break
frames, cues, zooms = t
print("speed cap", cap)
(W / "out" / "cues.txt").write_text("".join(f"{c[0]} {c[1] / FPS:.1f}\n" for c in cues))
R = rects()
SRC = {}


def src(n):
    if n not in SRC:
        if len(SRC) > 60:
            SRC.pop(next(iter(SRC)))
        im = Image.new("RGB", (1367, 768), (24, 24, 28))
        im.paste(Image.open(W / "frames" / f"{n}.png").convert("RGB"), (171, 0))
        SRC[n] = im
    return SRC[n]


# --- sound
with wave.open(str(W / "voice" / f"{cues[0][0]}.wav")) as w0:
    rate, ch, sw = w0.getframerate(), w0.getnchannels(), w0.getsampwidth()
assert sw == 2
total = int(len(frames) / FPS * rate) * ch
mix = array.array("h", bytes(total * 2))
for cid, start, vlen in cues:
    with wave.open(str(W / "voice" / f"{cid}.wav")) as w:
        a = array.array("h", w.readframes(w.getnframes()))
    o = int((start / FPS + LEAD) * rate) * ch
    a = a[: max(0, len(mix) - o)]
    mix[o:o + len(a)] = a
with wave.open(str(W / "out" / "mix.wav"), "wb") as m:
    m.setnchannels(ch); m.setsampwidth(2); m.setframerate(rate)
    m.writeframes(mix.tobytes())

audio_filter = "loudnorm=I=-16.7:TP=-2:LRA=9"
p = subprocess.Popen(
    ["nice", "-n", "10", "ffmpeg", "-y", "-v", "error", "-nostdin" if False else "-hide_banner",
     "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{OW}x{OH}", "-r", str(FPS), "-i", "pipe:0",
     "-i", str(W / "out" / "mix.wav"),
     "-vf", "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p",
     "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-threads", "4",
     "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
     "-af", audio_filter, "-ar", "48000", "-ac", "2", "-c:a", "aac", "-b:a", "160k",
     "-shortest", "-map_metadata", "-1", "-movflags", "+faststart", str(OUT)],
    stdin=subprocess.PIPE)
key, base, last_key, last_bytes = None, None, None, None
for i, (n, px, py, click) in enumerate(frames):
    cx, cy, w = R[i]
    u = (i % 360) / 180          # a slow breathing zoom, so that typing never looks like a still
    w *= 1 - 0.035 * (u if u < 1 else 2 - u)
    h = w * 9 / 16
    x0, y0 = cx - w / 2, cy - h / 2
    k = (n, round(x0, 2), round(y0, 2), round(w, 2))
    if k != key:
        base = src(n).resize((OW, OH), Image.BICUBIC if w < 1360 else Image.LANCZOS, box=(max(0, x0 + 171), max(0, y0), min(1367, x0 + 171 + w), min(768, y0 + h)))
        key = k
    f = OW / w
    full = (k, px, py, click if click < 10 else -1)
    if full != last_key:
        last_bytes = compose(base, (px - x0) * f, (py - y0) * f, w, click).tobytes()
        last_key = full
    p.stdin.write(last_bytes)
p.stdin.close()
if p.wait():
    sys.exit("ffmpeg failed")
print(f"{OUT}: {len(frames)} frames, {len(frames) / FPS:.1f} s")
