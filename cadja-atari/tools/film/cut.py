"""cut.py WORK OUT.mp4 : take.avi + marks.json + v/*.wav -> 1920x1080, 30 a second (host). After the MultiCAD film's cut.
The AVI holds one picture for every frame of the Atari, so a mark's place in it is its frame count less the start's."""
import json, subprocess, sys, wave
from pathlib import Path
import numpy as np
W = Path(sys.argv[1]); OUT = sys.argv[2]; FPS = 30; SW, SH = 640, 400; RATE = 22050
INK = np.array([22, 24, 30], np.float32); PAPER = np.array([240, 238, 228], np.float32)
BOARD = (261, 206, 640)                     # the whole finished drawing
log = json.load(open(W / 'marks.json')); v0 = log[0][0]
p = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v', '-show_entries', 'stream=r_frame_rate', '-of', 'csv=p=0', str(W / 'take.avi')], capture_output=True, text=True).stdout.strip().strip(',')
a, b = map(int, p.split('/')); HZ = a / b
def frames():
    r = subprocess.Popen(['nice', '-n', '10', 'ffmpeg', '-v', 'error', '-threads', '2', '-i', str(W / 'take.avi'), '-fps_mode', 'passthrough', '-vf', f'crop={SW}:{SH}:0:0', '-f', 'rawvideo', '-pix_fmt', 'gray', '-'], stdout=subprocess.PIPE)
    while True:
        d = r.stdout.read(SW * SH)
        if len(d) < SW * SH: break
        yield d
    r.kill(); r.wait()
changed = []; prev = None
for d in frames(): changed.append(d != prev); prev = d
N = len(changed); changed = np.array(changed)
print('take', N, 'frames at', HZ, '=', round(N / HZ, 1), 's')
def secs(c):
    w = wave.open(str(W / f'v/{c}.wav')); return w.getnframes() / w.getframerate()
# film time of the drawing part: squeeze silent waiting, never under a line's length
n = int(N / HZ * FPS); src = np.minimum(N - 1, (np.arange(n) * HZ / FPS).astype(int))
mov = np.array([changed[(src[i - 1] if i else 0) + 1:src[i] + 1].any() for i in range(n)])
w = np.ones(n); i = 0
while i < n:
    j = i
    while j < n and not mov[j]: j += 1
    if j - i > 0.7 * FPS: w[i:j] = 0.7 * FPS / (j - i)
    i = max(j, i + 1)
says = [(min(n - 1, int((e[0] - v0) / HZ * FPS)), e[2]) for e in log if e[1] == 'say']
# a further sentence in a long stretch of handwork
EXTRA = {'p2': ['p2x'], 'f2': ['f2x'], 'd3': ['d3x'], 'tx1': ['tx1x'], 'tx2': ['tx2x', 'tx2y']}
for k, (s0, c) in enumerate(says):
    s1 = says[k + 1][0] if k + 1 < len(says) else n
    need = (secs(c) + 0.45 + sum(secs(e) + 0.9 for e in EXTRA.get(c, []))) * FPS; have = w[s0:s1].sum()
    if have < need:                                           # give waiting time back
        if s1 - s0 > have: w[s0:s1] += min(1, (need - have) / (s1 - s0 - have)) * (1 - w[s0:s1])
        have = w[s0:s1].sum()
        if have < need - 1: w[s1 - 1] += need - have          # hold the last picture while he finishes
    elif have > need + 2.5 * FPS:                             # more handwork than talk: run it faster
        w[s0:s1] *= max(1 / 1.9, (need + 2.5 * FPS) / have)
cum = np.cumsum(w); total = int(cum[-1])
def out_of(sample): return float(cum[sample - 1]) / FPS if sample else 0.0
cams = [(0.0, 320, 200, 712, 0.1)] + sorted((out_of(min(n - 1, int((e[0] - v0) / HZ * FPS))), *e[2:5], e[5]) for e in log if e[1] == 'cam')
# keep the title, the dimension figures, dialogs and prompt lines whole
WIDER = {(261, 208, 612): (261, 209, 620), (320, 300, 470): (320, 200, 650), (440, 110, 420): (320, 140, 500), (230, 110, 460): (261, 209, 620)}
def wider(c):
    t, x, y, wd, dur = c
    line = next((q for s0, q in reversed(says) if out_of(s0) <= t + 0.01), '')
    if line in ('f1', 'f2') and (x, y, wd) == (190, 70, 420): return (t, 300, 160, 620, dur)
    return (t, *WIDER.get((x, y, wd), (x, y, wd)), dur)
cams = [wider(c) for c in cams]
def camera(t):
    cur = np.array(cams[0][1:4], float)
    for k, c in enumerate(cams):
        if t < c[0]: break
        end = min(t, cams[k + 1][0]) if k + 1 < len(cams) else t
        u = min(1, (end - c[0]) / max(c[4], 0.01)); u = u * u * (3 - 2 * u)
        cur = cur + (np.array(c[1:4], float) - cur) * u
    return cur
def view(g, cam):
    x, y, wd = cam; h = wd * 9 / 16
    y = min(max(y, h / 2), SH - h / 2) if h <= SH else SH / 2    # beyond the screen's sides is paper
    z = 1920 / wd
    def axis(count, o, size):                                 # pixel edges softened over one output pixel only
        q = (np.arange(count) + 0.5) / z + o; i = np.floor(q).astype(int); f = q - i; e = 0.5 / z
        a = np.clip((f - (1 - e)) / (2 * e), 0, 1); b = np.clip((e - f) / (2 * e), 0, 1)
        j = np.where(a > 0, i + 1, np.where(b > 0, i - 1, i)); k = np.where(a > 0, a, b)
        return np.clip(i, 0, size - 1), np.clip(j, 0, size - 1), k.astype(np.float32), (q < 0) | (q > size)
    i, j, k, oy = axis(1080, y - h / 2, SH); r = g[i] * (1 - k[:, None]) + g[j] * k[:, None]; r[oy] = 1
    i, j, k, ox = axis(1920, x - wd / 2, SW); r = r[:, i] * (1 - k) + r[:, j] * k; r[:, ox] = 1
    return r
def gray(d): return np.frombuffer(d, np.uint8).reshape(SH, SW).astype(np.float32) / 255
idx = [int(src[min(n - 1, int(np.searchsorted(cum, u + 0.5)))]) for u in range(total)]
for k, d in enumerate(frames()):
    if k == N - 3: final = gray(d).copy()
# the finished drawing alone: header lines, the grey strip beside the sheet and the pointer painted out
final[:35] = 1; final[35:, 524:] = 1; final[398:] = 1; final[:, :3] = 1
Image_final = (final * 255).astype(np.uint8)
enc = subprocess.Popen(['nice', '-n', '10', 'ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '1920x1080', '-r', str(FPS), '-i', '-', '-an', '-c:v', 'libx264', '-preset', 'medium', '-crf', '22', '-tune', 'animation', '-threads', '4', '-pix_fmt', 'yuv420p', str(W / 'out/picture.mp4')], stdin=subprocess.PIPE)
F = 0; voice = []; last = [None, None]
def put(g, cam, key=None):
    global F
    k = (key, tuple(np.round(cam, 3)))
    if key is None or k != last[0]:
        last[0] = k; last[1] = (INK + (PAPER - INK) * view(g, cam)[..., None]).astype(np.uint8).tobytes()
    enc.stdin.write(last[1]); F += 1
def over(ids, keys, tail=0.5):
    """lines spoken over the finished drawing while the camera drifts through keys [(part of the way, cam)]"""
    t = 0.3; t0 = F / FPS
    for c in ids: voice.append((t0 + t, c)); t += secs(c) + 0.35
    count = int((t + tail) * FPS)
    for f in range(count):
        u = f / (count - 1)
        for (ua, ca), (ub, cb) in zip(keys, keys[1:]):
            if ua <= u <= ub:
                m = (u - ua) / (ub - ua); m = 0.35 * m + 0.65 * m * m * (3 - 2 * m)
                put(final, np.array(ca, float) + (np.array(cb, float) - np.array(ca, float)) * m); break
over(['i1', 'i2', 'i3'], [(0, BOARD), (0.22, (261, 206, 625)), (0.5, BOARD), (0.72, (110, 300, 300)), (0.86, (170, 260, 380)), (1, (320, 200, 712))])
T0 = F / FPS
for s0, c in says:
    t = T0 + out_of(s0); voice.append((t, c)); t += secs(c)
    for e in EXTRA.get(c, []): voice.append((t + 0.9, e)); t += 0.9 + secs(e)
quiet = 0; drift = 0.0; ref = None; it = enumerate(frames()); k, d = next(it); g = gray(d); gk = 0
for u in range(total):
    while k < idx[u]: k, d = next(it)
    if gk != k: g = gray(d); gk = k
    c = camera(u / FPS).copy()
    x, y, wd = c; h = wd * 9 / 16                             # still: nothing changes in the part that is in the picture
    seen = g[max(0, int(y - h / 2)):int(y + h / 2), max(0, int(x - wd / 2)):int(x + wd / 2)]
    if ref is not None and ref[0].shape == seen.shape and np.abs(ref[1] - c).max() < 0.5 and np.abs(seen - ref[0]).mean() < 0.0015:
        quiet += 1
    else:
        quiet = 0; ref = (seen.copy(), c.copy())
    drift = min(0.16, drift + 0.045 / FPS) if quiet > 1.0 * FPS else max(0, drift - 0.08 / FPS)
    c[2] *= 1 + drift; put(g, c, k)
over(['e1'], [(0, BOARD), (0.55, (261, 206, 690)), (1, BOARD)], tail=1.8)
enc.stdin.close(); enc.wait()
mix = np.zeros(int(F / FPS * RATE), np.float32); e0 = 0
for t, c in sorted(voice):
    wv = wave.open(str(W / f'v/{c}.wav')); assert wv.getframerate() == RATE and wv.getnchannels() == 1
    a = np.frombuffer(wv.readframes(wv.getnframes()), np.int16) / 32768; i = int(t * RATE)
    if i < e0 - 200: print('OVERLAP', c, (e0 - i) / RATE)
    a = a[:len(mix) - i]; mix[i:i + len(a)] += a; e0 = i + len(a); print(f'{int(t // 60)}:{t % 60:05.2f} {c}')
wv = wave.open(str(W / 'out/mix.wav'), 'wb'); wv.setparams((1, 2, RATE, 0, 'NONE', '')); wv.writeframes((np.clip(mix, -1, 1) * 32767).astype(np.int16).tobytes()); wv.close()
end = 0
for t_, c in sorted(voice):
    if t_ - end > 4.0: print(f'QUIET {t_ - end:.1f} s before {c}')
    end = t_ + secs(c)
print('quiet at the end', round(F / FPS - end, 1))
print('length', F / FPS)
subprocess.run(['nice', '-n', '10', 'ffmpeg', '-v', 'error', '-y', '-i', str(W / 'out/picture.mp4'), '-i', str(W / 'out/mix.wav'), '-map', '0:v', '-map', '1:a', '-map_metadata', '-1', '-c:v', 'copy', '-af', 'pan=stereo|c0=c0|c1=c0,loudnorm=I=-16.5:LRA=7:TP=-3,apad', '-ar', '48000', '-c:a', 'aac', '-b:a', '160k', '-shortest', '-movflags', '+faststart', OUT], check=True)
# the drawing's picture for testdata: the sheet at three times
from PIL import Image
Image.fromarray(Image_final[34:398, 0:522]).resize((1566, 1092), Image.NEAREST).save(W / 'out/drawing.png')
