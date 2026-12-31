"""cut.py WORK OUT.mp4 : take-A.avi, take-B.avi + marks-?.json + v/*.wav -> 1920x1080, 30 a second (host).
After the CADja film's cut. The AVI holds one picture for every frame of the Atari, so a mark's place in it is its frame
count less the start's."""
import json, subprocess, sys, wave
from pathlib import Path
import numpy as np
W = Path(sys.argv[1]); OUT = sys.argv[2]; FPS = 30; SW, SH = 640, 400; RATE = 22050
INK = np.array([22, 24, 30], np.float32); PAPER = np.array([240, 238, 228], np.float32)
FULL = (320, 200, 712)
# further sentences for long stretches of handwork
EXTRA = {'h2': ['h2x'], 'x1': ['x1x', 'x1y'], 'd1': ['d1x'], 'n1': ['n1x'], 'e1': ['e1x']}
def secs(c):
    w = wave.open(str(W / f'v/{c}.wav')); return w.getnframes() / w.getframerate()
def gray(d): return np.frombuffer(d, np.uint8).reshape(SH, SW).astype(np.float32) / 255
class Take:
    def __init__(t, name):
        t.path = W / f'take-{name}.avi'; log = json.load(open(W / f'marks-{name}.json')); v0 = log[0][0]
        p = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v', '-show_entries', 'stream=r_frame_rate', '-of', 'csv=p=0', str(t.path)], capture_output=True, text=True).stdout.strip().strip(',')
        a, b = map(int, p.split('/')); HZ = a / b
        changed = []; prev = None
        for d in t.frames(): changed.append(d != prev); prev = d
        N = t.N = len(changed); changed = np.array(changed)
        print('take', name, N, 'frames =', round(N / HZ, 1), 's')
        n = t.n = int(N / HZ * FPS); src = np.minimum(N - 1, (np.arange(n) * HZ / FPS).astype(int))
        mov = np.array([changed[(src[i - 1] if i else 0) + 1:src[i] + 1].any() for i in range(n)])
        w = np.ones(n); i = 0
        while i < n:                                              # squeeze silent waiting
            j = i
            while j < n and not mov[j]: j += 1
            if j - i > 0.4 * FPS: w[i:j] = 0.4 * FPS / (j - i)
            i = max(j, i + 1)
        at = lambda e: min(n - 1, max(0, int((e[0] - v0) / HZ * FPS)))
        says = [(at(e), e[2]) for e in log if e[1] == 'say']
        for k, (s0, c) in enumerate(says):
            s1 = says[k + 1][0] if k + 1 < len(says) else n
            need = (secs(c) + 0.35 + sum(secs(e) + 0.6 for e in EXTRA.get(c, []))) * FPS; have = w[s0:s1].sum()
            if have < need:                                       # never under the line's length
                if s1 - s0 > have: w[s0:s1] += min(1, (need - have) / (s1 - s0 - have)) * (1 - w[s0:s1])
                have = w[s0:s1].sum()
                if have < need - 1: w[s1 - 1] += need - have
            elif have > need + 1.2 * FPS:                         # more handwork than talk: a bit faster
                w[s0:s1] *= max(1 / 2.1, (need + 1.2 * FPS) / have)
        cum = np.cumsum(w); t.total = int(cum[-1])
        out_of = lambda sample: float(cum[sample - 1]) / FPS if sample else 0.0
        t.says = [(out_of(s0), c) for s0, c in says]
        t.cams = [(0.0, *FULL, 0.1)] + sorted((out_of(at(e)), *WIDER.get(tuple(e[2:5]), tuple(e[2:5])), e[5]) for e in log if e[1] == 'cam')
        t.idx = [int(src[min(n - 1, int(np.searchsorted(cum, u + 0.5)))]) for u in range(t.total)]
        t.marks = {c: int(src[s0]) for s0, c in says}
    def frames(t):
        r = subprocess.Popen(['nice', '-n', '10', 'ffmpeg', '-v', 'error', '-threads', '2', '-i', str(t.path), '-fps_mode', 'passthrough', '-vf', f'crop={SW}:{SH}:0:0', '-f', 'rawvideo', '-pix_fmt', 'gray', '-'], stdout=subprocess.PIPE)
        try:
            while True:
                d = r.stdout.read(SW * SH)
                if len(d) < SW * SH: break
                yield d
        finally: r.kill(); r.wait()
    def grab(t, *nums):
        want = {n: None for n in nums}
        for k, d in enumerate(t.frames()):
            if k in want: want[k] = gray(d).copy()
            if k >= max(nums): break
        return [want[n] for n in nums]
    def camera(t, x):
        cur = np.array(t.cams[0][1:4], float)
        for k, c in enumerate(t.cams):
            if x < c[0]: break
            end = min(x, t.cams[k + 1][0]) if k + 1 < len(t.cams) else x
            u = min(1, (end - c[0]) / max(c[4], 0.01)); u = u * u * (3 - 2 * u)
            cur = cur + (np.array(c[1:4], float) - cur) * u
        return cur
# zooms widened so that dialogs, the booth and the board's edge stay whole
WIDER = {(320, 190, 560): (320, 200, 640), (320, 210, 500): FULL, (200, 190, 420): FULL, (320, 170, 500): FULL, (320, 190, 520): (320, 182, 632)}
# the top edges of the near board in the two perspectives (old boards, raised boards): drawn heavier while he talks of them
EDGES = [[((190, 153), (445, 210)), ((208, 145), (442, 195))], [((138, 29), (552, 85)), ((167, 22), (541, 69))]]
def heavy(g, edges):
    pts = [np.linspace(a, b, 120).round().astype(int) for a, b in edges]
    for q in pts:                                             # only where the line really is on the screen
        near = np.min([g[q[:, 1] + dy, q[:, 0]] for dy in (-2, -1, 0, 1, 2)], axis=0)
        if (near < 0.5).mean() < 0.9: return g
    g = g.copy()
    for a, b in edges:
        for x, y in np.linspace(a, b, 900).round().astype(int): g[y - 1:y + 2, x - 1:x + 2] = 0
    return g
def view(g, cam):
    x, y, wd = cam; h = wd * 9 / 16
    y = min(max(y, h / 2), SH - h / 2) if h <= SH else SH / 2
    z = 1920 / wd
    def axis(count, o, size):
        q = (np.arange(count) + 0.5) / z + o; i = np.floor(q).astype(int); f = q - i; e = 0.5 / z
        a = np.clip((f - (1 - e)) / (2 * e), 0, 1); b = np.clip((e - f) / (2 * e), 0, 1)
        j = np.where(a > 0, i + 1, np.where(b > 0, i - 1, i)); k = np.where(a > 0, a, b)
        return np.clip(i, 0, size - 1), np.clip(j, 0, size - 1), k.astype(np.float32), (q < 0) | (q > size)
    i, j, k, oy = axis(1080, y - h / 2, SH); r = g[i] * (1 - k[:, None]) + g[j] * k[:, None]; r[oy] = 1
    i, j, k, ox = axis(1920, x - wd / 2, SW); r = r[:, i] * (1 - k) + r[:, j] * k; r[:, ox] = 1
    return r
A = Take('A'); B = Take('B')
def clean(g):
    """a finished view alone: menu bar, frame and the parked pointer painted out"""
    g = g.copy(); g[:21] = 1; g[397:] = 1; g[:, :3] = 1; g[:, 637:] = 1; g[370:, 585:] = 1; return g
def box_of(g):
    ys, xs = np.nonzero(g < 0.5)
    x0, x1, y0, y1 = xs.min(), xs.max(), ys.min(), ys.max()
    return (x0 + x1) / 2, (y0 + y1) / 2, max((x1 - x0) * 1.12, (y1 - y0) * 1.14 * 16 / 9)
def fit(b, k=1.0): return (b[0], b[1], b[2] * k)
final = clean(B.grab(B.N - 3)[0])
man = clean(A.grab(A.marks['l3'] + 60)[0])
planned = A.grab(A.marks['v1'] - 2)[0].copy(); planned[:21] = 1
F1, M1 = box_of(final), box_of(man)
print('final box', [round(float(v)) for v in F1], 'man', [round(float(v)) for v in M1])
enc = subprocess.Popen(['nice', '-n', '10', 'ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '1920x1080', '-r', str(FPS), '-i', '-', '-an', '-c:v', 'libx264', '-preset', 'medium', '-crf', '20', '-tune', 'animation', '-threads', '4', '-pix_fmt', 'yuv420p', str(W / 'out/picture.mp4')], stdin=subprocess.PIPE)
F = 0; voice = []; last = [None, None]
def put(g, cam, key=None):
    global F
    k = (key, tuple(np.round(cam, 3)))
    if key is None or k != last[0]:
        last[0] = k; last[1] = (INK + (PAPER - INK) * view(g, cam)[..., None]).astype(np.uint8).tobytes()
    enc.stdin.write(last[1]); F += 1
def over(g, ids, a, b, tail=0.4, lead=0.3):
    """lines spoken over a finished picture while the camera glides from a to b"""
    t = lead; t0 = F / FPS
    for c in ids: voice.append((t0 + t, c)); t += secs(c) + 0.35
    count = int((t + tail) * FPS)
    for f in range(count):
        u = f / (count - 1); u = 0.5 * u + 0.5 * u * u * (3 - 2 * u)
        put(g, np.array(a, float) + (np.array(b, float) - np.array(a, float)) * u)
def play(T):
    t0 = F / FPS
    for s, c in T.says:
        t = t0 + s; voice.append((t, c)); t += secs(c)
        for e in EXTRA.get(c, []): voice.append((t + 0.6, e)); t += 0.6 + secs(e)
    said = dict((c, s) for s, c in T.says)
    windows = [(said['l2'] + 2.6, said['f1'], EDGES[0]), (said['f4'], said['r1'], EDGES[1])] if 'l2' in said else []
    it = enumerate(T.frames()); k, d = next(it); g = gray(d); gk = 0; quiet = 0; drift = 0.0; ref = None
    for u in range(T.total):
        while k < T.idx[u]: k, d = next(it)
        if gk != k: g = gray(d); gk = k
        c = T.camera(u / FPS).copy()
        x, y, wd = c; h = wd * 9 / 16
        seen = g[max(0, int(y - h / 2)):int(y + h / 2), max(0, int(x - wd / 2)):int(x + wd / 2)]
        if ref is not None and ref[0].shape == seen.shape and np.abs(ref[1] - c).max() < 0.5 and np.abs(seen - ref[0]).mean() < 0.0015: quiet += 1
        else: quiet = 0; ref = (seen.copy(), c.copy())
        drift = min(0.08, drift + 0.04 / FPS) if quiet > 1.2 * FPS else max(0, drift - 0.08 / FPS)
        if c[1] - c[2] * 9 / 32 <= 1: c[1] -= c[2] * drift * 9 / 32          # keep the menu bar whole
        c[2] *= 1 - drift
        shown, key = g, k
        for a, b, edges in windows:
            if a <= u / FPS < b:
                shown, key = heavy(g, edges), (k, 'heavy')
                v = (u / FPS - a) / (b - a); v = min(1, v / 0.8); v = 0.6 * v + 0.4 * v * v * (3 - 2 * v)
                c = T.camera(u / FPS) + (np.array((300.0, 170, 520)) - T.camera(u / FPS)) * v
        put(shown, c, key)
over(final, ['i1', 'i2'], fit(F1, 1.18), fit(F1, 0.98))
over(man, ['i3'], fit(M1, 0.92), fit(M1, 1.12))
over(planned, ['i4'], (320, 200, 712), (300, 200, 600), tail=0.2)
play(A)
for f in range(12): put(np.ones((SH, SW), np.float32), np.array(FULL, float), 'blank')       # the machine is off
play(B)
over(final, [], fit(F1, 0.96), fit(F1, 1.22), tail=4.0, lead=0)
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
print('quiet at the end', round(F / FPS - end, 1)); print('length', F / FPS)
subprocess.run(['nice', '-n', '10', 'ffmpeg', '-v', 'error', '-y', '-i', str(W / 'out/picture.mp4'), '-i', str(W / 'out/mix.wav'), '-map', '0:v', '-map', '1:a', '-map_metadata', '-1', '-c:v', 'copy', '-af', 'pan=stereo|c0=c0|c1=c0,loudnorm=I=-16.5:LRA=7:TP=-3,apad', '-ar', '48000', '-c:a', 'aac', '-b:a', '160k', '-shortest', '-movflags', '+faststart', OUT], check=True)
