#!/usr/bin/env python3
"""cut.py WORK OUT.mp4: the film from Hatari's AVI (one picture per machine frame), cues.tsv, the spoken lines in voice/
and the camera in cam.py. A line id with + after it is a further sentence inside the same cue."""
import json, re, subprocess, sys, wave
from pathlib import Path
import numpy as np
from PIL import Image
W, OUT = Path(sys.argv[1]), sys.argv[2]
FPS, BG, PADX, PADY = 30, 238, 60, 20
exec((W / "scripts/cam.py").read_text())
p = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=r_frame_rate,width,height,nb_frames", "-of", "json", W / "rec.avi"], capture_output=True, text=True).stdout
st = json.loads(p)["streams"][0]; num, den = map(int, st["r_frame_rate"].split("/")); HZ = num / den
VW, VH, TOTAL = st["width"], st["height"], int(st["nb_frames"])
print("avi", VW, VH, HZ, TOTAL)
rec = int((W / "rec.txt").read_text())
cues = {}
for l in open(W / "cues.tsv"): n, a, b = l.split(); cues[n] = (max(0, int(a) - rec), int(b) - rec)
lines = {}
for l in open(W / "script.txt"):
    if " | " in l: i = l.split(" | ")[0]; lines.setdefault(i.rstrip("+"), []).append(i)
def read(i):
    with wave.open(str(W / "voice" / f"{i}.wav")) as f: return f.readframes(f.getnframes()), f.getnframes() / f.getframerate(), f.getframerate()
RATE = read("01")[2]
class Reader:
    def __init__(s, first):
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
enc = subprocess.Popen(["nice", "-n", "10", "ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "gray", "-s", "1920x1080", "-r", str(FPS),
    "-i", "-", "-vf", "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p", "-c:v", "libx264", "-threads", "4", "-preset", "medium", "-crf", "17",
    "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-color_range", "tv", W / "out/picture.mp4"], stdin=subprocess.PIPE)
# the opening is the finished drawing: the last picture of the last cue
last_reader = Reader(0); final = last_reader.get(cues["25"][1] - 8).copy(); last_reader.p.kill()
rd = Reader(0); cam = FULL; total = 0; pcm = b""; times = []; spans = []
for c in ["01"] + list(cues):
    ids = lines[c]; said = [read(i) for i in ids]; talk = sum(v[1] for v in said)
    if c in ("01",): a = b = None; sp = 1.0; length = talk + 1.0
    else:
        a, b = cues[c]; real = (b - a) / HZ
        sp = min({"05": 2.0, "07": 1.8, "08": 2.4, "09": 2.4, "10": 2.4, "22": 2.1, "23": 1.9, "24": 2.0}.get(c, 1.6), max(1.0, real / (talk + 1.0 * len(ids)))); length = max(real / sp, talk + .6 * len(ids))
    # place the sentences evenly through the cue
    at = []; free = max(0, length - talk - .3); gap = free / len(ids); t = .25
    for k, v in enumerate(said): at.append(t); t += v[1] + gap
    n = max(round(length * FPS), round((at[-1] + said[-1][1] + .25) * FPS))
    keys = CAM.get(c, []); start = cam; k = -1; t0 = 0; prev = (None, None, None)
    for j in range(n):
        t = j / FPS
        while k + 1 < len(keys) and t >= keys[k + 1][0] * n / FPS: k += 1; start, t0 = cam, t
        if k >= 0:
            goal = keys[k][1:4]; u = smooth((t - t0) / (keys[k][4] if len(keys[k]) > 4 else 1.2))
            r = start[2] * (goal[2] / start[2]) ** u
            m = (r - start[2]) / (goal[2] - start[2]) if abs(goal[2] - start[2]) > 1 else u
            cam = (start[0] + (goal[0] - start[0]) * m, start[1] + (goal[1] - start[1]) * m, r)
        if a is None: i, src = -1, final
        else: i = min(a + round(t * sp * HZ), b); src = rd.get(i)
        if prev[:2] != (i, cam): prev = (i, cam, picture(src, cam))
        enc.stdin.write(prev[2])
    base = total / FPS
    for k, (i, v) in enumerate(zip(ids, said)):
        off = round((base + at[k]) * RATE) * 2; pcm = pcm.ljust(off, b"\0") + v[0]
        spans.append((base + at[k], base + at[k] + v[1]))
    times.append((c, base, sp, length)); total += n
    print(c, f"start {base:.1f} len {n / FPS:.1f} speed {sp:.2f} talk {talk:.1f}", flush=True)
enc.stdin.close(); enc.wait()
pcm = pcm.ljust(round(total / FPS * RATE) * 2, b"\0")
with wave.open(str(W / "out/voice.wav"), "wb") as f: f.setnchannels(1); f.setsampwidth(2); f.setframerate(RATE); f.writeframes(pcm)
gaps = [(round(spans[i][1], 1), round(spans[i + 1][0] - spans[i][1], 1)) for i in range(len(spans) - 1) if spans[i + 1][0] - spans[i][1] > 4.5]
print("gaps over 4.5 s:", gaps)
flt = "pan=stereo|c0=c0|c1=c0,loudnorm=I=-16.5:TP=-3:LRA=6"
r = subprocess.run(["ffmpeg", "-hide_banner", "-i", W / "out/voice.wav", "-af", flt + ":print_format=json", "-f", "null", "-"], capture_output=True, text=True).stderr
m = json.loads(re.findall(r"\{[^{}]+\}", r)[-1])
flt += f":measured_I={m['input_i']}:measured_LRA={m['input_lra']}:measured_TP={m['input_tp']}:measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true"
subprocess.run(["nice", "ffmpeg", "-v", "error", "-y", "-i", W / "out/picture.mp4", "-i", W / "out/voice.wav", "-c:v", "copy", "-af", flt, "-c:a", "aac", "-b:a", "160k",
    "-ar", "48000", "-map_metadata", "-1", "-fflags", "+bitexact", "-shortest", "-movflags", "+faststart", OUT], check=True)
print("film", round(total / FPS, 1), "s")
