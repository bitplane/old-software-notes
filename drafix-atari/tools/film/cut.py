#!/usr/bin/env python3
"""Cut the film from the recorded pictures. cut.py [--draft] OUT.mp4   (written, NOT YET RUN)
Needs edit.py beside it: LINES = [(line id, [(take, from cue, to cue)...], [(0.0, view), (0.5, view)...])], VIEWS = {name: (x, y, width)}.
Each narration line gets the events of its cues; the actions are paced to the length of the line."""
import json, subprocess, sys, wave
from pathlib import Path
import numpy as np
from PIL import Image
sys.path.insert(0, str(Path(__file__).parent))
from edit import LINES, VIEWS
W = Path.home() / "tmp/oldcad-box/oc-film-drafix-atari"
FPS = 30; LEAD = .35; TAIL = .75
draft = "--draft" in sys.argv; out = [a for a in sys.argv[1:] if a != "--draft"][0]
OW, OH = (960, 540) if draft else (1920, 1080)
def length(p):
    with wave.open(str(p)) as w: return w.getnframes() / w.getframerate()

takes = {}
def take(n):
    if n not in takes:
        f = np.unpackbits(np.load(W / "takes" / f"{n}.npz")["f"], axis=1).reshape(-1, 400, 640).astype(bool)
        takes[n] = (f, json.loads((W / "takes" / f"{n}.json").read_text()))
    return takes[n]
def beats(n, a=None, b=None):
    """Events of take n between cue a and cue b (not included)."""
    f, e = take(n)
    if a == "STILL": return [("still", "", [[f[i] for x in e for i, _ in x["f"]][-1]])]
    on = a is None; r = []; last = f[0]
    for x in e:
        if x["kind"] == "cue":
            if x["note"] == b: break
            if x["note"] == a: on = True
            continue
        fr = [f[i] for i, _ in x["f"]]
        if on: r.append((x["kind"], x["note"], fr or [last]))
        if fr: last = fr[-1]
    return r

def timing(kind, note, fr):
    """(seconds it wants to move, seconds of rest after it)"""
    n = len(fr)
    if kind == "move": return (min(1.0, max(.12, n / 30)) if n > 1 else 0.0), .10
    if kind.startswith("press"): return min(1.4, n / 24), .28
    if kind == "type": return (.05 if note == "clear" else min(1.8, .17 * max(1, len(note)) + .1)), .35
    return min(.5, n / 30), 0.0

def plan():
    film, starts, last = [], [], None
    for id, parts, views in LINES:
        speech = length(W / "voice" / f"{id}.wav"); bs = [b for p in parts for b in beats(*p)]
        want = [timing(*b) for b in bs]; rests = sum(r for _, r in want); act = sum(a for a, _ in want)
        room = LEAD + speech + TAIL - .5
        # Spare time goes into the rests; too little time shortens the rests first and then quickens the movements.
        k = min(7.0, max(.45, (room - act) / rests)) if rests else 1
        q = max(.62, min(1, (room - k * rests) / act)) if act else 1
        seq = []
        for (kind, note, fr), (a, r) in zip(bs, want):
            m = max(1, round(a * q * FPS)); seq += [fr[min(len(fr) - 1, i * len(fr) // m)] for i in range(m)]
            seq += [fr[-1]] * round(r * k * FPS)
        need = round((LEAD + speech + TAIL) * FPS)
        seq = ([last] * 5 if last is not None else []) + (seq or [last])
        if len(seq) > need + 6: print(f"{id}: pictures run {(len(seq)-need)/FPS:.1f}s past the words")
        seq += [seq[-1]] * max(0, need - len(seq)); starts.append((id, len(film) / FPS + LEAD))
        for i, g in enumerate(seq): film.append((g, [v for at, v in views if i / len(seq) >= at][-1]))
        last = seq[-1]
    return film + [film[-1]] * 45, starts

def picture(g, c):
    """The part (x, y, width) of the 640x400 screen, scaled to the film picture; dark outside the screen."""
    x, y, w = c; h = w * 9 / 16; pad = 60; k = 4
    a = np.full((400 + 2 * pad, 640 + 2 * pad), 26, np.uint8); a[pad:-pad, pad:-pad] = np.where(g, 240, 12)
    x0, y0 = int(np.floor(x)), int(np.floor(y)); x1, y1 = int(np.ceil(x + w)) + 1, int(np.ceil(y + h)) + 1
    im = Image.fromarray(a).crop((x0 + pad, y0 + pad, x1 + pad, y1 + pad)); im = im.resize((im.width * k, im.height * k), Image.NEAREST)
    return im.resize((OW, OH), Image.BILINEAR, box=((x - x0) * k, (y - y0) * k, (x - x0 + w) * k, (y - y0 + h) * k)).tobytes()

def main():
    film, starts = plan(); dur = len(film) / FPS; print("length", round(dur, 1))
    with wave.open(str(W / "voice" / f"{starts[0][0]}.wav")) as w: rate = w.getframerate()
    mix = np.zeros(round(dur * rate), np.int16)
    for lid, t in starts:
        with wave.open(str(W / "voice" / f"{lid}.wav")) as w: s = np.frombuffer(w.readframes(w.getnframes()), np.int16)
        a = round(t * rate); mix[a:a + len(s)] = s
    with wave.open(str(W / "mix.wav"), "wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(rate); w.writeframes(mix.tobytes())
    (W / "timeline.tsv").write_text("".join(f"{id}\t{t:.2f}\n" for id, t in starts))
    p = subprocess.Popen(["nice", "-n", "10", "ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "gray", "-s", f"{OW}x{OH}", "-r", str(FPS), "-i", "-", "-i", str(W / "mix.wav"),
        "-c:v", "libx264", "-threads", "4", "-preset", "veryfast" if draft else "medium", "-crf", "26" if draft else "17", "-pix_fmt", "yuv420p", "-color_range", "tv",
        "-af", "pan=stereo|c0=c0|c1=c0,loudnorm=I=-16.5:LRA=7:TP=-2.5", "-ar", "48000", "-c:a", "aac", "-b:a", "160k", "-map_metadata", "-1", "-movflags", "+faststart", "-t", f"{dur:.4f}", out], stdin=subprocess.PIPE)
    name = film[0][1]; cur = np.array(VIEWS[name], float); src = tgt = cur; u = 1.0; old = None
    for g, v in film:
        if v != name: src, tgt, u, name = cur, np.array(VIEWS[v], float), 0.0, v
        if u < 1: u = min(1, u + 1 / (1.1 * FPS)); cur = src + (tgt - src) * (u * u * (3 - 2 * u))
        if (id(g), *cur) != old: data = picture(g, cur); old = (id(g), *cur)
        p.stdin.write(data)
    p.stdin.close(); sys.exit(p.wait())

if __name__ == "__main__": main()
