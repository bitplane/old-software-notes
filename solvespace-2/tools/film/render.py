#!/usr/bin/env python3
"""Cut the film from take.py's stills: zooms, a drawn pointer, the narration.

python3 render.py WORK OUT.mp4 [--sheet SHEET.png]
"""
import array, json, subprocess, sys, wave
from pathlib import Path
from PIL import Image, ImageDraw

FPS, OW, OH = 30, 1920, 1080
W, OUT = Path(sys.argv[1]), Path(sys.argv[2])
T = json.loads((W / "timeline.json").read_text())
frames, zooms, cues = T["frames"], T["zooms"], T["cues"]
LEAD = 0.3      # the voice starts this long after its cue
DRIFT_FROM, DRIFT = 2.4, 0.028     # a picture standing longer than this creeps in and out by this much

# the opening was recorded last, on the finished drawing: move it to the front
_k = next(c[1] for c in cues if c[0] == "c01")
_N = len(frames)
frames = frames[_k:] + frames[:_k]
_at = lambda i: i - _k if i >= _k else i + _N - _k
cues = sorted(([c, _at(s), v] for c, s, v in cues), key=lambda c: c[1])
zooms = sorted(([_at(i), *z] for i, *z in zooms), key=lambda z: z[0])


def ease(u):
    return u * u * (3 - 2 * u)


def rects():
    """Crop (cx, cy, w) for every output frame."""
    out, cur, start, frm, dur, k = [], (640, 360, 1280), 0, (640, 360, 1280), 0, 0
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


# crops that would slice the text window's lines: drawing window only, or the whole screen
def reframe(z):
    i, cx, cy, w, ramp = z
    cid = [c for c, s, _ in cues if s <= i][-1]
    left = (426, 330, 852)
    full = (640, 360, 1280)
    if w == 960:
        cx, cy, w = left if abs(cx - 480) < 1 and cid not in ("c01", "c12", "c31") else full
    elif w == 900:
        cx, cy, w = left if cid == "c16" else full
    elif w == 640 and cx > 800:
        cx, cy, w = full
    return [i, cx, cy, w, ramp]


zooms = [reframe(z) for z in zooms]
R = rects()


def drift():
    import math
    from PIL import ImageChops, ImageStat
    thumbs = {}

    def alike(a, b):    # two stills that look the same to a viewer
        if a == b:
            return True
        for n in (a, b):
            if n not in thumbs:
                thumbs[n] = Image.open(W / "frames" / f"{n:05d}.png").convert("L").resize((480, 270), Image.BOX)
        return ImageStat.Stat(ImageChops.difference(thumbs[a], thumbs[b])).mean[0] < 0.25

    i = 0
    while i < len(frames):
        j = i + 1
        while j < len(frames) and alike(frames[j][0], frames[i][0]) and max(abs(a - b) for a, b in zip(R[j], R[i])) < 0.05:
            j += 1
        if j - i > DRIFT_FROM * FPS:
            cx, cy, w = R[i]
            for k in range(i, j):
                m = 1 - DRIFT * math.sin(math.pi * (k - i) / (j - i))
                if w > 1270:    # keep the menu and the toolbar; only the scroll bar's side moves
                    R[k] = (w * m / 2, w * m * 9 / 32, w * m)
                else:
                    R[k] = (cx, cy, w * m)
        i = j


drift()
SRC = {}


def src(n):
    if n not in SRC:
        if len(SRC) > 60:
            SRC.pop(next(iter(SRC)))
        SRC[n] = Image.open(W / "frames" / f"{n:05d}.png").convert("RGB")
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

audio_filter = "loudnorm=I=-16.7:TP=-3:LRA=9,volume=1.0dB"
p = subprocess.Popen(
    ["nice", "-n", "10", "ffmpeg", "-y", "-v", "error", "-hide_banner",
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
    h = w * 9 / 16
    x0, y0 = cx - w / 2, cy - h / 2
    k = (n, round(x0, 2), round(y0, 2), round(w, 2))
    if k != key:
        base = src(n).resize((OW, OH), Image.BICUBIC if w < 1270 else Image.LANCZOS, box=(x0, y0, x0 + w, y0 + h))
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
