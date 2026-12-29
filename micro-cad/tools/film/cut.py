#!/usr/bin/env python3
"""Cut the film from the DOSBox-X capture, the cue log and the narration.
  cut.py CAPTURE.avi OUT.mp4 (run sync.py first)
Camera rectangles are in program pixels (640x480); frames are 1920x1080 at 30 a second."""
import json, subprocess, sys, wave, array, bisect
from PIL import Image
B = __import__("os").path.expanduser("~/work/micro-cad")
CAP, OUT = sys.argv[1], sys.argv[2]
PART, PARTS = int(sys.argv[3]), int(sys.argv[4])      # video only, one slice of the film
def cam(cx, cy, w):
    h = w * 9 / 16
    x = min(max(cx - w / 2, 0), 640 - w); y = min(max(cy - h / 2, 0), 480 - h)
    return (x, y, w, h)
FULL = (320 - 480 * 16 / 18, 0.0, 480 * 16 / 9, 480.0)          # whole screen, black at the sides
CAMS = {"full": FULL, "icons": cam(213, 120, 426), "low": cam(424, 300, 384), "tall": cam(412, 200, 540),
        "rack": cam(424, 270, 430), "stamp": cam(480, 100, 384), "end": cam(352, 232, 580)}
d = json.load(open(B + "/cues.json"))
cues, presses = d["cues"], d["presses"]
FPS = 30
S = 3
sync = json.load(open(B + "/anchors.json"))
ax = [a[0] for a in sync["anchors"]]; ay = [a[1] for a in sync["anchors"]]
def capframe(wall):
    """capture frame shown at a time on the cue clock: straight lines between the anchors"""
    if wall <= ax[0]: f = ay[0] - (ax[0] - wall) * 59.94 * 0.42
    elif wall >= ax[-1]: f = ay[-1] + (wall - ax[-1]) * 59.94 * 0.42
    else:
        i = bisect.bisect_right(ax, wall) - 1
        f = ay[i] + (ay[i + 1] - ay[i]) * (wall - ax[i]) / (ax[i + 1] - ax[i])
    return min(max(int(f), 0), sync["frames"] - 1)
# the film's own clock: each line lasts as long as its words, or its actions a little quickened
def vdur(k):
    with wave.open(f"{B}/voice/{k}.wav") as w: return w.getnframes() / w.getframerate()
plan, o = [], 0.0
for c in cues:
    wall = c["end"] - c["start"]
    D = max(vdur(c["id"]) + 0.6, wall * 0.78)
    plan.append((o, D, c["start"], wall, c)); o += D
total = o
nframes = int(round(total * FPS))
starts = [p[0] for p in plan]
def wall_at(t):
    o, D, ws, wall, c = plan[max(bisect.bisect_right(starts, t) - 1, 0)]
    f = min((t - o) / D, 1.0)
    if c["id"] == "save":       # the click comes as he says "right click", not before: less blank screen
        click = [p for p, b in presses if ws <= p][0] - ws
        return ws + (f / 0.5 * click if f < 0.5 else click + (f - 0.5) / 0.5 * (wall - click))
    return ws + f * wall
def view_of(c_wall, c):
    o, D, ws, wall, _ = c
    return o + (c_wall - ws) / wall * D
keys = [(0.0, FULL)]
for p in plan:
    for t, name in p[4]["cams"]:
        keys.append((view_of(t, p), CAMS[name]))
# gentle pushes where the screen is still and only the words go on
drift = {"look": ((-8.0, 37.5, 720.0, 405.0), 1.0), "done": (cam(352, 225, 520), 1.0)}
def view(t):
    cur = FULL
    for kt, r in keys:
        if t < kt: break
        f = min(1.0, (t - kt) / 0.8); f = f * f * (3 - 2 * f)
        cur = tuple(a + (b - a) * f for a, b in zip(cur, r))
    for o, D, ws, wall, c in plan:
        if c["id"] in drift and o + 1.0 <= t < o + D:
            f = (t - o - 1.0) / (D - 1.0); g = f * f * (3 - 2 * f)
            to = drift[c["id"]][0]
            cur = tuple(a + (b - a) * g for a, b in zip(cur, to))
    return cur
# narration track
RATE = 22050
track = array.array("h", [0]) * int((total + 0.5) * RATE)
for n_, c in enumerate(cues):
    with wave.open(f"{B}/voice/{c['id']}.wav") as w:
        assert w.getframerate() == RATE and w.getnchannels() == 1
        a = array.array("h", w.readframes(w.getnframes()))
    i = int((starts[n_] + 0.25) * RATE)
    track[i:i + len(a)] = a
if PART == 0:
  with wave.open(B + "/narration.wav", "wb") as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(RATE); w.writeframes(track.tobytes())
dec = subprocess.Popen(["nice", "-n", "10", "ffmpeg", "-v", "error", "-threads", "1", "-i", CAP, "-pix_fmt", "rgb24",
    "-fps_mode", "passthrough", "-f", "rawvideo", "-"], stdout=subprocess.PIPE)
enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "1920x1080", "-r", str(FPS),
    "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "17", "-threads", "1", "-pix_fmt", "yuv420p", OUT], stdin=subprocess.PIPE)
S = 3                                   # sharp pixels: enlarge by whole steps, then fit the camera
PAD = -FULL[0]
first, last = nframes * PART // PARTS, nframes * (PART + 1) // PARTS
frame, have, last_key, last_out = None, -1, None, None
for n in range(first, last):
    want = capframe(wall_at(n / FPS))
    # keep the finished title card up while he names the program; the first click had already cleared it
    if starts[1] <= n / FPS < starts[1] + 5.6: want = sync["anchors"][0][1] - 6
    while have < want:
        buf = dec.stdout.read(640 * 480 * 3)
        if len(buf) < 640 * 480 * 3: break
        frame, have = buf, have + 1
    r = view(n / FPS)
    key = (frame, r)
    if (n - first) % 300 == 0: print("part", PART, "frame", n - first, "of", last - first, flush=True)
    if key != last_key:
        wide = Image.new("RGB", (round(FULL[2] * S), 480 * S))
        wide.paste(Image.frombytes("RGB", (640, 480), frame).resize((640 * S, 480 * S), Image.NEAREST), (round(PAD * S), 0))
        x, y, w, h = r
        box = (max((x + PAD) * S, 0), max(y * S, 0), min((x + PAD + w) * S, wide.width), min((y + h) * S, wide.height))
        last_out, last_key = wide.resize((1920, 1080), Image.BILINEAR, box=box).tobytes(), key
    enc.stdin.write(last_out)
enc.stdin.close(); dec.kill()
if enc.wait(): raise SystemExit("encode failed")
print("part", PART, "done", last - first, "of", nframes)
if PART == 0:
    json.dump([[c["id"], round(o, 2), round(D, 2)] for o, D, ws, wall, c in plan], open(B + "/timing.json", "w"))
