"""cut.py WORK OUT.mp4 : take.avi + marks.json + v/*.wav -> 1920x1080, 30 a second.  Run on the host or in the box.
The AVI holds one picture for every frame of the Atari, so a mark's place in it is its frame count less the start's."""
import json, subprocess, sys, wave
from pathlib import Path
import numpy as np
W = Path(sys.argv[1]); OUT = sys.argv[2]; FPS = 30; SW, SH = 640, 400; RATE = 22050
INK = np.array([24, 24, 28], np.float32); PAPER = np.array([238, 239, 232], np.float32)
BOARD = (352.5, 218, 636)
EXTRA = {'c1': 'c1x', 'd2': 'd2x', 't1': 't1x', 'm2': 'm2x', 'sv2': 'sv2x'}          # a second line in a long stretch of handwork                       # the whole finished drawing, as large as it goes
log = json.load(open(W / 'marks1.json')); v0 = log[0][0]
two = json.load(open(W / 'marks.json'))
at = next(e[0] for e in log if e[1] == 'say' and e[2] == 'sv2')
CUT = at - v0                                   # frames of the first take that are kept
log = [e for e in log if e[0] < at] + [[at + e[0] - two[0][0], *e[1:]] for e in two if e[1] != 'start']
p = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v', '-show_entries', 'stream=r_frame_rate', '-of', 'csv=p=0', str(W / 'take1.avi')], capture_output=True, text=True).stdout.strip().strip(',')
a, b = map(int, p.split('/')); HZ = a / b
def frames():
    for name, most in (('take1.avi', CUT), ('take.avi', 10 ** 9)):
        r = subprocess.Popen(['ffmpeg', '-v', 'error', '-threads', '2', '-i', str(W / name), '-fps_mode', 'passthrough', '-vf', f'crop={SW}:{SH}:0:0', '-f', 'rawvideo', '-pix_fmt', 'gray', '-'], stdout=subprocess.PIPE)
        k = 0
        while k < most:
            d = r.stdout.read(SW * SH)
            if len(d) < SW * SH: break
            k += 1; yield d
        r.kill(); r.wait()
changed = []; prev = None
for d in frames(): changed.append(d != prev); prev = d
N = len(changed); changed = np.array(changed)
def secs(c):
    w = wave.open(str(W / f'v/{c}.wav')); return w.getnframes() / w.getframerate()
# ---- film time of the drawing part: squeeze silent waiting, never under a line's length
n = int(N / HZ * FPS); src = np.minimum(N - 1, (np.arange(n) * HZ / FPS).astype(int))
mov = np.array([changed[(src[i - 1] if i else 0) + 1:src[i] + 1].any() for i in range(n)])
w = np.ones(n); i = 0
while i < n:
    j = i
    while j < n and not mov[j]: j += 1
    if j - i > 0.7 * FPS: w[i:j] = 0.7 * FPS / (j - i)
    i = max(j, i + 1)
says = [(min(n - 1, int((e[0] - v0) / HZ * FPS)), e[2]) for e in log if e[1] == 'say']
for k, (s0, c) in enumerate(says):
    s1 = says[k + 1][0] if k + 1 < len(says) else n
    need = (secs(c) + 0.4 + (secs(EXTRA[c]) + 1.2 if c in EXTRA else 0)) * FPS; have = w[s0:s1].sum()
    if have < need:                                           # give waiting time back
        if s1 - s0 > have: w[s0:s1] += min(1, (need - have) / (s1 - s0 - have)) * (1 - w[s0:s1])
    elif have > need + 2.0 * FPS:                             # more handwork than talk: run it up to 1.6 times faster
        w[s0:s1] *= max(1 / 2.3, (need + 2.0 * FPS) / have)
cum = np.cumsum(w); total = int(cum[-1])
def out_of(sample): return float(cum[sample - 1]) / FPS if sample else 0.0
cams = [(0.0, 320, 200, 712, 0.1)] + sorted((out_of(min(n - 1, int((e[0] - v0) / HZ * FPS))), *(BOARD if e[4] == 624 else e[2:5]), e[5]) for e in log if e[1] == 'cam')
def whole(k):
    """keep the whole of a tall box in the picture: the Units box, and the file selector"""
    t, x, y, wd, dur = cams[k]
    line = next((c for s0, c in reversed(says) if out_of(s0) <= t + 0.01), '')
    if line in ('sv1', 'sv2') and wd == 520: return (t, 320, 200, 712, dur)
    if (x, y, wd) == (326, 195, 440): return (t, 326, 213, 510, dur)
    return cams[k]
cams = [whole(k) for k in range(len(cams))]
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
    # no clamp sideways: beyond the screen is paper, the same white
    y = min(max(y, h / 2), SH - h / 2) if h <= SH else SH / 2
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
want = set(); idx = []
for u in range(total):
    i = min(n - 1, int(np.searchsorted(cum, u + 0.5))); idx.append(int(src[i]))
final = None
for k, d in enumerate(frames()):
    if k == N - 2: final = gray(d).copy()
final[384:399, 616:638] = 1                                   # the pointer parked in the corner
enc = subprocess.Popen(['nice', '-n', '10', 'ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '1920x1080', '-r', str(FPS), '-i', '-', '-an', '-c:v', 'libx264', '-preset', 'medium', '-crf', '27', '-tune', 'animation', '-threads', '4', '-pix_fmt', 'yuv420p', str(W / 'picture.mp4')], stdin=subprocess.PIPE)
F = 0; voice = []
def put(g, cam):
    global F
    enc.stdin.write((INK + (PAPER - INK) * view(g, cam)[..., None]).astype(np.uint8).tobytes()); F += 1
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
over(['i1', 'i2', 'i3'], [(0, BOARD), (0.2, BOARD), (0.52, (245, 292, 340)), (0.76, (500, 170, 300)), (1, BOARD)])
T0 = F / FPS
voice += [(T0 + out_of(s0), c) for s0, c in says]
voice += [(T0 + out_of(s0) + secs(c) + 1.2, EXTRA[c]) for s0, c in says if c in EXTRA]
quiet = 0; drift = 0.0; ref = None; u = 0; it = enumerate(frames()); k, d = next(it)
for u in range(total):
    while k < idx[u]: k, d = next(it)
    g = gray(d); c = camera(u / FPS).copy()
    x, y, wd = c; h = wd * 9 / 16                             # still: nothing changes in the part that is in the picture
    seen = g[max(0, int(y - h / 2)):int(y + h / 2), max(0, int(x - wd / 2)):int(x + wd / 2)]
    if ref is not None and ref[0].shape == seen.shape and np.abs(ref[1] - c).max() < 0.5 and np.abs(seen - ref[0]).mean() < 0.0015:
        quiet += 1
    else:
        quiet = 0; ref = (seen.copy(), c.copy())
    drift = min(0.20, drift + 0.055 / FPS) if quiet > 0.5 * FPS else max(0, drift - 0.08 / FPS)
    c[2] *= 1 + drift; put(g, c)
last = camera(total / FPS)
over(['e1'], [(0, BOARD), (0.55, (349, 220, 700)), (1, BOARD)], tail=1.6)
enc.stdin.close(); enc.wait()
mix = np.zeros(int(F / FPS * RATE), np.float32); e0 = 0
for t, c in sorted(voice):
    wv = wave.open(str(W / f'v/{c}.wav')); assert wv.getframerate() == RATE and wv.getnchannels() == 1
    a = np.frombuffer(wv.readframes(wv.getnframes()), np.int16) / 32768; i = int(t * RATE)
    if i < e0 - 200: print('OVERLAP', c, (e0 - i) / RATE)
    a = a[:len(mix) - i]; mix[i:i + len(a)] += a; e0 = i + len(a); print(f'{int(t // 60)}:{t % 60:05.2f} {c}')
wv = wave.open(str(W / 'mix.wav'), 'wb'); wv.setparams((1, 2, RATE, 0, 'NONE', '')); wv.writeframes((np.clip(mix, -1, 1) * 32767).astype(np.int16).tobytes()); wv.close()
end = 0
for t_, c in sorted(voice):
    if t_ - end > 4.0: print(f'QUIET {t_ - end:.1f} s before {c}')
    end = t_ + secs(c)
print('quiet at the end', round(F / FPS - end, 1))
print('length', F / FPS)
subprocess.run(['nice', '-n', '10', 'ffmpeg', '-v', 'error', '-y', '-i', str(W / 'picture.mp4'), '-i', str(W / 'mix.wav'), '-map', '0:v', '-map', '1:a', '-map_metadata', '-1', '-c:v', 'copy', '-af', 'pan=stereo|c0=c0|c1=c0,loudnorm=I=-16.5:LRA=7:TP=-2.5,apad', '-ar', '48000', '-c:a', 'aac', '-b:a', '160k', '-shortest', '-movflags', '+faststart', OUT], check=True)
