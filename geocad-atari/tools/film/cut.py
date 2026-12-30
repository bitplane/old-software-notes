#!/usr/bin/env python3
"""cut.py WORK OUT.mp4: the film from Hatari's AVI (one picture per machine frame), cues.tsv, the spoken lines in voice/.
cues.tsv gives for each line its frames, the stretches where the map is being computed (run faster here) and where the
camera looks. Lines 01 and 02 are spoken over the finished map (the last frame of the take)."""
import json, re, subprocess, sys, wave
from pathlib import Path
import numpy as np
from PIL import Image
W, OUT = Path(sys.argv[1]), sys.argv[2]
FPS, BG, PADX, PADY = 30, 238, 60, 20
FULL = (320, 200, 711)
p = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=r_frame_rate,width,height,nb_frames", "-of", "json", W / "rec.avi"], capture_output=True, text=True).stdout
st = json.loads(p)["streams"][0]; num, den = map(int, st["r_frame_rate"].split("/")); HZ = num / den
VW, VH, TOTAL = st["width"], st["height"], int(st["nb_frames"])
print("avi", VW, VH, HZ, TOTAL)
rec = int((W / "rec.txt").read_text())
cues = {}
for l in open(W / "cues.tsv"):
    n, a, b, f, m = l.rstrip("\n").split("\t")
    fast = [tuple(int(x) - rec for x in y.split(":")) for y in f.split(",")] if f != "-" else []
    marks = [(int(q[0]) - rec, float(q[1]), float(q[2]), float(q[3]), float(q[4])) for q in (y.split(",") for y in m.split(";"))] if m != "-" else []
    cues[n] = (max(0, int(a) - rec), int(b) - rec, fast, marks)
def read(i):
    with wave.open(str(W / "voice" / f"{i}.wav")) as f: return f.readframes(f.getnframes()), f.getnframes() / f.getframerate(), f.getframerate()
RATE = read("01")[2]
class Reader:
    def __init__(s):
        s.p = subprocess.Popen(["nice", "-n", "10", "ffmpeg", "-v", "error", "-threads", "2", "-i", W / "rec.avi", "-fps_mode", "passthrough", "-f", "rawvideo", "-pix_fmt", "gray", "-"], stdout=subprocess.PIPE, bufsize=1 << 22)
        s.i = -1; s.buf = None
    def get(s, i):
        while s.i < i:
            b = s.p.stdout.read(VW * VH)
            if len(b) < VW * VH: break
            s.buf = b; s.i += 1
        return np.frombuffer(s.buf, np.uint8).reshape(VH, VW)
def picture(a, cam):
    cx, cy, w = cam; h = w * 9 / 16
    cx = min(max(cx, w / 2 - PADX), 640 + PADX - w / 2); cy = min(max(cy, h / 2 - PADY), 400 + PADY - h / 2)
    im = np.full((400 + 2 * PADY, 640 + 2 * PADX), BG, np.uint8); im[PADY:PADY + 400, PADX:PADX + 640] = a[:400, :640]
    big = Image.fromarray(im.repeat(4, 0).repeat(4, 1))
    box = [4 * (cx - w / 2 + PADX), 4 * (cy - h / 2 + PADY), 4 * (cx + w / 2 + PADX), 4 * (cy + h / 2 + PADY)]
    return big.resize((1920, 1080), Image.BILINEAR, box, reducing_gap=None).tobytes()
def smooth(u): u = min(1, max(0, u)); return u * u * (3 - 2 * u)
(W / "out").mkdir(exist_ok=True)
enc = subprocess.Popen(["nice", "-n", "10", "ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "gray", "-s", "1920x1080", "-r", str(FPS),
    "-i", "-", "-vf", "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p", "-c:v", "libx264", "-threads", "4", "-preset", "medium", "-crf", "17",
    "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-color_range", "tv", W / "out/picture.mp4"], stdin=subprocess.PIPE)
r = Reader(); final = r.get(cues["24"][1] - 12).copy(); r.p.kill()
rd = Reader(); total = 0; pcm = b""; spans = []
# the opening: the finished map, large, the camera drifting
view = (325, 226, 540)
def emit(a, cam):
    global prev
    enc.stdin.write(picture(a, cam))
for i in ["01", "02"] + [c for c in cues if c > "02"]:
    ids = [i] + ([i + "+"] if (W / "voice" / f"{i}+.wav").exists() else [])
    said = [read(x) for x in ids]; talk = sum(x[1] for x in said) + .4 * (len(ids) - 1)
    keys = []          # (output time, x, y, w, seconds)
    if i in ("01", "02"):
        n = round((talk + (.7 if i == "01" else .5)) * FPS); src = lambda t: -1
        keys = [(0, 325, 226, 500, talk + 1)] if i == "01" else [(0, 320, 200, 700, 2.5)]
    else:
        a, b, fast, marks = cues[i]
        normal = ((b - a) - sum(y - x for x, y in fast)) / HZ
        sp = max(1.0, min(1.45, normal / (talk + 1.6)))      # a little faster where the hand outlasts the words
        want = [min((y - x) / HZ, max(2.0, min(6.0, talk + 1.2 - normal / sp))) for x, y in fast]
        # piecewise map of source frame -> output seconds
        pts = [(a, 0.0)]; t = 0.0
        for (x, y), d in zip(fast, want):
            t += (x - pts[-1][0]) / HZ / sp; pts.append((x, t)); t += d; pts.append((y, t))
        t += (b - pts[-1][0]) / HZ / sp; pts.append((b, t))
        n = round(max(t, talk + .7) * FPS)
        fs, ts = zip(*pts)
        src = lambda u, fs=fs, ts=ts: int(round(np.interp(u, ts, fs)))
        keys = [(float(np.interp(m[0], fs, ts)), *m[1:]) for m in marks]
    start = view; goal = None; t0 = 0; k = 0; dur = 1
    for j in range(n):
        t = j / FPS
        while k < len(keys) and t >= keys[k][0]:
            start = view; goal = keys[k][1:4]; t0 = t; dur = keys[k][4]; k += 1
        if goal:
            u = smooth((t - t0) / max(.05, dur))
            rr = start[2] * (goal[2] / start[2]) ** u
            m = (rr - start[2]) / (goal[2] - start[2]) if abs(goal[2] - start[2]) > 1 else u
            view = (start[0] + (goal[0] - start[0]) * m, start[1] + (goal[1] - start[1]) * m, rr)
        # a slow creep, so the picture never stands still
        creep = max(0, t - t0 - dur) if goal else t
        shown = (view[0], view[1], view[2] * (1 - .022 * (1 - np.cos(creep * .7)) ))
        s = src(t)
        emit(final if s < 0 else rd.get(s), shown)
    view = shown
    base = total / FPS
    free = max(0, n / FPS - sum(x[1] for x in said) - .5); at = .25
    for x in said:
        off = round((base + at) * RATE) * 2; pcm = pcm.ljust(off, b"\0") + x[0]
        spans.append((base + at, base + at + x[1])); at += x[1] + max(.3, free / len(said))
    total += n
    print(i, f"start {base:.1f} len {n / FPS:.1f} talk {talk:.1f}", flush=True)
# hold the finished map for a moment at the end
for j in range(int(2.5 * FPS)): emit(final, (325, 226, 540 - 40 * smooth(j / (2.5 * FPS))))
total += int(2.5 * FPS)
enc.stdin.close(); enc.wait()
pcm = pcm.ljust(round(total / FPS * RATE) * 2, b"\0")
with wave.open(str(W / "out/voice.wav"), "wb") as f: f.setnchannels(1); f.setsampwidth(2); f.setframerate(RATE); f.writeframes(pcm)
print("gaps over 4.5 s:", [(round(spans[i][1], 1), round(spans[i + 1][0] - spans[i][1], 1)) for i in range(len(spans) - 1) if spans[i + 1][0] - spans[i][1] > 4.5])
flt = "pan=stereo|c0=c0|c1=c0,loudnorm=I=-16.5:TP=-3:LRA=6"
r = subprocess.run(["ffmpeg", "-hide_banner", "-i", W / "out/voice.wav", "-af", flt + ":print_format=json", "-f", "null", "-"], capture_output=True, text=True).stderr
m = json.loads(re.findall(r"\{[^{}]+\}", r)[-1])
flt += f":measured_I={m['input_i']}:measured_LRA={m['input_lra']}:measured_TP={m['input_tp']}:measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true"
subprocess.run(["nice", "-n", "10", "ffmpeg", "-v", "error", "-y", "-i", W / "out/picture.mp4", "-i", W / "out/voice.wav", "-c:v", "copy", "-af", flt, "-c:a", "aac", "-b:a", "160k",
    "-ar", "48000", "-map_metadata", "-1", "-fflags", "+bitexact", "-shortest", "-movflags", "+faststart", OUT], check=True)
print("film", round(total / FPS, 1), "s")
