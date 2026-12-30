#!/usr/bin/env python3
"""cut.py WORK OUT.mp4 [CUE...]: puts the film together from Hatari's AVI (one picture per machine frame), cues.tsv and the
voice, with a camera that follows cam.py. No CUEs: the whole film."""
import json, re, subprocess, sys, wave
from pathlib import Path
import numpy as np
from PIL import Image
W, OUT = Path(sys.argv[1]), sys.argv[2]; only = sys.argv[3:]
HZ, FPS, BG = 71.4, 30, 0x1d
rec, frames = int((W / "rec.txt").read_text()), W / "frames.bin"
if not frames.exists():       # one bit per dot
    p = subprocess.Popen(["nice", "-n", "10", "ffmpeg", "-v", "error", "-threads", "3", "-i", W / "rec.avi", "-fps_mode", "passthrough",
        "-f", "rawvideo", "-pix_fmt", "gray", "-"], stdout=subprocess.PIPE, bufsize=1 << 22)
    with open(W / "frames.tmp", "wb") as f:
        while len(b := p.stdout.read(256000)) == 256000: f.write(np.packbits(np.frombuffer(b, np.uint8) > 127).tobytes())
    (W / "frames.tmp").rename(frames)
data = np.memmap(frames, np.uint8, "r").reshape(-1, 32000)
cues = {}
for l in open(W / "cues.tsv"): n, a, b = l.split(); cues[n] = (int(a) - rec, int(b) - rec)
print(len(data), "pictures; last cue ends at", max(b for _, b in cues.values()))
exec((W / "scripts/cam.py").read_text())    # CAM = {cue: [(seconds, cx, cy, width), ...]}, FULL
order = [l.split(" | ")[0] for l in open(W / "script.txt") if " | " in l]
order = [c for c in order if c in cues and (not only or c in only)]
enc = subprocess.Popen(["nice", "-n", "10", "ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "gray", "-s", "1920x1080", "-r", str(FPS),
    "-i", "-", "-vf", "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p", "-c:v", "libx264", "-threads", "4", "-preset", "medium", "-crf", "17",
    "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-color_range", "tv", W / "picture.mp4"], stdin=subprocess.PIPE)
PADX, PADY = 60, 20
def picture(i, cam):
    cx, cy, w = cam; h = w * 9 / 16
    cx = min(max(cx, w / 2 - PADX), 640 + PADX - w / 2); cy = min(max(cy, h / 2 - PADY), 400 + PADY - h / 2)
    im = np.full((400 + 2 * PADY, 640 + 2 * PADX), BG, np.uint8)
    im[PADY:PADY + 400, PADX:PADX + 640] = np.unpackbits(data[min(max(i, 0), len(data) - 1)]).reshape(400, 640) * 255
    big = Image.fromarray(im.repeat(4, 0).repeat(4, 1))
    box = [4 * (cx - w / 2 + PADX), 4 * (cy - h / 2 + PADY), 4 * (cx + w / 2 + PADX), 4 * (cy + h / 2 + PADY)]
    return big.resize((1920, 1080), Image.BILINEAR, box, reducing_gap=None).tobytes()
def smooth(u): u = min(1, max(0, u)); return u * u * (3 - 2 * u)
cam = FULL; total = 0; pcm = b""; times = []; last = (None, None)
with wave.open(str(W / "voice" / f"{order[0]}.wav")) as f: RATE = f.getframerate()
for c in order:
    a, b = cues[c]
    with wave.open(str(W / "voice" / f"{c}.wav")) as f: said = f.getnframes() / f.getframerate()
    sp = min(1.8, max(1.0, (b - a) / HZ / (said + 1.2)))   # where the hand takes longer than the words, run a little faster
    n = round((b - a) / HZ / sp * FPS); keys = CAM.get(c, []); start = cam; k = -1; t0 = 0
    for j in range(n):
        t = j / FPS
        while k + 1 < len(keys) and t >= keys[k + 1][0]: k += 1; start, t0 = cam, keys[k][0]
        if k >= 0:
            goal = keys[k][1:4]; u = smooth((t - t0) / (keys[k][4] if len(keys[k]) > 4 else .8))
            r = start[2] * (goal[2] / start[2]) ** u      # width changes by an even ratio
            m = (r - start[2]) / (goal[2] - start[2]) if abs(goal[2] - start[2]) > 1 else u
            cam = (start[0] + (goal[0] - start[0]) * m, start[1] + (goal[1] - start[1]) * m, r)
        i = a + round(t * sp * HZ)
        if last[0] != (i, cam): last = ((i, cam), picture(i, cam))
        enc.stdin.write(last[1])
    with wave.open(str(W / "voice" / f"{c}.wav")) as f: v = f.readframes(f.getnframes())
    want = round((total + n) / FPS * RATE) * 2 - len(pcm); lead = round(.3 * RATE) * 2
    pcm += (bytes(lead) + v).ljust(want, b"\0")[:want]; times.append((c, total / FPS)); total += n
enc.stdin.close(); enc.wait()
with wave.open(str(W / "voice.wav"), "wb") as f: f.setnchannels(1); f.setsampwidth(2); f.setframerate(RATE); f.writeframes(pcm)
(W / "timeline.tsv").write_text("".join(f"{c}\t{t:.2f}\n" for c, t in times))
flt = "pan=stereo|c0=c0|c1=c0,loudnorm=I=-16.5:TP=-3:LRA=6"
r = subprocess.run(["ffmpeg", "-hide_banner", "-i", W / "voice.wav", "-af", flt + ":print_format=json", "-f", "null", "-"], capture_output=True, text=True).stderr
m = json.loads(re.findall(r"\{[^{}]+\}", r)[-1])
flt += f":measured_I={m['input_i']}:measured_LRA={m['input_lra']}:measured_TP={m['input_tp']}:measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true"
subprocess.run(["nice", "ffmpeg", "-v", "error", "-y", "-i", W / "picture.mp4", "-i", W / "voice.wav", "-c:v", "copy", "-af", flt, "-c:a", "aac", "-b:a", "160k",
    "-ar", "48000", "-map_metadata", "-1", "-fflags", "+bitexact", "-movflags", "+faststart", OUT], check=True)
print("film", round(total / FPS, 1), "s")
