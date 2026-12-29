#!/usr/bin/env python3
"""Line the capture (emulated time) up with the cue clock by finding the pointer in every frame.
Writes anchors.json: [[cue_clock_seconds, capture_frame], ...]"""
import json, subprocess, sys
import numpy as np
B = __import__("os").path.expanduser("~/work/micro-cad")
sys.path.insert(0, B + "/scripts")
from drive import IC
CAP = B + "/cap/microcad_001.avi"
dec = subprocess.Popen(["nice", "-n", "10", "ffmpeg", "-v", "error", "-threads", "2", "-i", CAP, "-pix_fmt", "rgb24",
                        "-fps_mode", "passthrough", "-f", "rawvideo", "-"], stdout=subprocess.PIPE)
white = []
while True:
    buf = dec.stdout.read(640 * 480 * 3)
    if len(buf) < 640 * 480 * 3: break
    a = np.frombuffer(buf, np.uint8).reshape(480, 640, 3)
    m = (a[:, :, 0] > 140) & (a[:, :, 1] > 140) & (a[:, :, 2] > 140)
    if len(white) % 1000 == 0: print("frame", len(white), flush=True)
    m[462:, 586:] = False
    white.append(np.packbits(m))
n = len(white)
unpack = lambda i: np.unpackbits(white[i]).reshape(480, 640).astype(bool)
# static white things at the left (icon borders): seen in most frames
acc = np.zeros((480, 60))
for i in range(600, n, 20): acc += unpack(i)[:, :60]
static = acc / len(range(600, n, 20)) > 0.5
pos = []
for i in range(n):
    m = unpack(i); m[:, :60] &= ~static
    ys, xs = np.nonzero(m)
    if not 0 < len(ys) < 200: pos.append(None); continue
    pos.append((int(xs.min()), int(ys.min()), int(xs.max()), int(ys.max())))
np.save(B + "/frames.npy", np.array([p if p else (-1, -1, -1, -1) for p in pos]))
def at(i, tx, ty):
    p = pos[i]
    if not p: return False
    x0, y0, x1, y1 = p
    if tx < 60:  return abs(x0 - tx) <= 3 and abs(y0 - ty) <= 3                      # arrow: tip
    return abs((x0 + x1) / 2 - tx) <= 3 and abs((y0 + y1) / 2 - ty) <= 3            # cross: centre
d = json.load(open(B + "/cues.json"))
events, here = [], None
for t, b in d["presses"]:
    act = [a for a in d["log"] if a[0] <= t][-1]
    k, _, v = act[2].partition(":")
    if k == "i": here = IC[v.split(",")[0]]
    elif k == "spin": here = IC["spin"]
    elif k == "c":
        prev = [a for a in d["log"] if a[0] <= t and a[2].startswith("m:")]
        here = tuple(map(float, prev[-1][2][2:].split(",")))
    else: continue
    if not events or events[-1][1] != here: events.append((t, here))
anchors, last_f, last_t, rate = [], 0, 0.0, 0.42
for t, (tx, ty) in events:
    guess = last_f + (t - last_t) * 59.94 * rate if anchors else t * 59.94 * rate
    lo = last_f + 1 if anchors else 0
    hits = [i for i in range(lo, min(n - 4, int(guess) + 500))
            if all(at(j, tx, ty) for j in range(i, i + 4)) and not (i > 0 and at(i - 1, tx, ty))]
    if not hits: print("no match", round(t, 1), (tx, ty), int(guess)); continue
    f = min(hits, key=lambda i: abs(i - guess))
    if anchors:
        r = (f - last_f) / 59.94 / (t - last_t)
        if not 0.15 < r < 0.9: print("odd rate %.2f, skipped" % r, round(t, 1), (tx, ty), f, int(guess)); continue
        rate = 0.5 * rate + 0.5 * r
    anchors.append([t - 0.2, f]); last_f, last_t = f, t
    print(round(t, 1), (tx, ty), f, round(rate, 2))
json.dump({"frames": n, "anchors": anchors}, open(B + "/anchors.json", "w"))
print(n, "frames", len(anchors), "anchors of", len(events))
