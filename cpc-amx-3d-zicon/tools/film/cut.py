#!/usr/bin/env python3
"""cut.py TAKE OUT.mp4 | TAKE OUT still SECONDS... | TAKE x len | TAKE x part FIRST STEP: put the film together from the recorded screens, the log and the voice."""
import sys, os, re, glob, json, subprocess, wave, bisect
import numpy as np
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import film
take, out = sys.argv[1:3]
W, H, FPS, SR = 1920, 1080, 30, 48000
ev = [l.rstrip('\n').split('\t') for l in open(take + '/events.log') if re.match(r'\d+\t', l)]
ev = [(int(a), b) for a, b in ev]
t, sp, last, marks, keys, start = 0.0, 1.0, None, [], [], None      # film time of each emulator frame
F = []                                                     # (film time, emulator frame, speed)
end = ev[-1][0]; k = 0; first = next(f for f, s in ev if s.startswith('M '))
clicks, cam = [], []
cues = {c[0]: c for c in film.CUES}
for f in range(first, end):
    while k < len(ev) and ev[k][0] <= f:
        s = ev[k][1]
        if s.startswith('SP '): sp = float(s[3:])
        if s.startswith('M '): marks.append((t, s[2:])); cam.append((t, cues[s[2:]][3]))
        elif s == 'P 616 24': cam.append((t, film.FULL))
        elif s == 'P 600 70': cam.append((t, (320, 97, 1.34)))                                                   # show the way to the bin
        if s[:2] in ('B ', 'X') and sp < 3: clicks.append((t, f))
        k += 1
    F.append((t, f, sp)); t += 1 / 50 / sp
T0 = [x[0] for x in F]; total = t + 1.2
SHOT = {}
OLD = 15000 if os.path.isdir('r5/f') else 0     # an earlier take of the same run gave the first screens
for d, lo, hi in (('r5', 0, OLD), (take, OLD, 10**9)):
    for p in glob.glob(d + '/f/*.png'):
        n = int(os.path.basename(p)[:-4])
        if lo <= n < hi: SHOT[n] = p
shots = sorted(SHOT)
def ease(x): x = min(max(x, 0), 1); return x * x * x * (10 - 15 * x + 6 * x * x)
def camera(t):
    i = max(0, bisect.bisect_right([c[0] for c in cam], t) - 1); z = np.array(cam[i][1], float)
    if i == 0: return z
    prev = camera(cam[i][0] - 1e-6) if cam[i][0] - cam[i-1][0] < 1.1 else np.array(cam[i-1][1], float)
    return prev + (z - prev) * ease((t - cam[i][0]) / 1.1)
cache = {}
def screen(f):
    i = shots[max(0, bisect.bisect_right(shots, f) - 1)]
    if i not in cache:
        if len(cache) > 4: cache.pop(next(iter(cache)))
        cache[i] = np.asarray(Image.open(SHOT[i]).convert('RGB'))
    return cache[i], i
def weights(o, s, n, size):                                  # source index and share of the next one, edges kept sharp
    c = o + (np.arange(n) + .5) / s - .5; i = np.floor(c); w = np.clip((c - i - .5) * s + .5, 0, 1)
    return np.clip(i, 0, size - 1).astype(int), np.clip(i + 1, 0, size - 1).astype(int), (w * 256).astype(np.uint16)
last = [None, None]
OVER = None
def frame(t):
    i = min(len(F) - 1, max(0, bisect.bisect_right(T0, t) - 1)); im, n = screen(F[i][1])
    cx, cy, z = OVER if OVER else camera(t); s = H / 424 * z                       # screen pixels per CPC mode 2 pixel
    vw, vh = W / s / 2, H / s / 2
    x = min(max(cx, -57 + vw), 697 - vw) if vw < 377 else 320; y = min(max(cy * 2, -12 + vh), 412 - vh)
    key = (n, round(x, 2), round(y, 2), round(z, 4))
    if last[0] == key: return last[1]
    a, b, w = weights(Y0 + (y - vh) / 2, s * 2, H, im.shape[0]); w = w[:, None, None]
    r = (im[a] * (256 - w) + im[b] * w) >> 8
    a, b, w = weights(64 + x - vw, s, W, im.shape[1]); w = w[None, :, None]
    r = ((r[:, a] * (256 - w) + r[:, b] * w) >> 8).astype(np.uint8)
    last[:] = [key, r]; return r
Y0 = 36
# the film opens on the finished drawing, turning, while he says why; then the program starts
mk = {n: a for a, n in marks}
# while he names the parts of the screen, go and look at them
cam += [(mk['tour'] + 4.4, (245, 160, 1.6)), (mk['tour'] + 6.0, (400, 160, 1.6)), (mk['tour'] + 7.7, (440, 45, 1.7))]; cam.sort(key=lambda c: c[0])
PRO = json.load(open('lens.json'))['intro'] + .8
A, B = mk['round'] + .6, mk['count'] - .05
C1 = mk['name'] - .9; C2 = mk['tour'] - 2.0
# (from, to, speed) in the recording's own film time; the long silent turning is a time-lapse
R0, R1 = mk['round'] + 8.2, mk['tip'] - .2
SEG = [(0, C1, 1), (C2, R0, 1), (R0, R1, 3.2), (R1, total, 1)]
def orig(t):
    if t < PRO: return A + (B - A) * min(t / (PRO - .9), 1)
    u = t - PRO
    for a, b, k in SEG:
        if u < (b - a) / k: return a + u * k
        u -= (b - a) / k
    return total - 1e-3
def place(o):
    t = PRO
    for a, b, k in SEG:
        if o < b: return t + max(o - a, 0) / k
        t += (b - a) / k
    return t
TOTAL = place(total)
HOLDS = json.load(open('holds.json')) if os.path.exists('holds.json') else []
def picture(t):
    global OVER
    OVER = (320, 97, 1.34 + .06 * min(t / PRO, 1)) if t < PRO else None
    o = orig(t); push = 1.0
    for a, d in HOLDS:
        if a - .3 <= t <= a + d + 1.2:
            push = 1 + .065 * (ease((t - a + .3) / (d + .3)) * .6 + .4 * min(max((t - a + .3) / (d + .3), 0), 1)) * (1 - ease((t - a - d) / 1.2))
    if push == 1.0: return frame(o)
    c = OVER if OVER else camera(o); OVER = (c[0], c[1], c[2] * push)
    return frame(o)
n = int(TOTAL * FPS)
if sys.argv[3:4] == ['len']: print(round(TOTAL, 2), n, 'pro', PRO, 'cuts', round(C1, 2), round(C2, 2)); [print(k, round(place(v), 1), end='; ') for k, v in mk.items()]; sys.exit()
if sys.argv[3:4] == ['still']:
    for s in sys.argv[4:]: Image.fromarray(picture(float(s))).save(f'{out}{float(s):06.1f}.png')
    sys.exit()
def part(a, b, path):
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
        '-c:v', 'libx264', '-preset', 'veryfast', '-tune', 'animation', '-crf', '17', '-threads', '1', '-pix_fmt', 'yuv420p', path], stdin=subprocess.PIPE)
    for i in range(a, b): p.stdin.write(picture(i / FPS).tobytes())
    p.stdin.close(); return p.wait()
parts = 16
if sys.argv[3:4] == ['part']:                               # cut.py TAKE x part FIRST STEP: every STEPth part from FIRST
    for q in range(int(sys.argv[4]), parts, int(sys.argv[5])): part(n * q // parts, n * (q + 1) // parts, f'{take}/p{q}.mp4')
    sys.exit()
# sound: the program's beeps and a soft click on the recording's own time, cut like the picture; then the voice
snd = np.zeros(int(total * SR) + SR, np.float32)
rng = np.random.default_rng(1)
raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', take + '/a.wav', '-f', 'f32le', '-ac', '1', '-ar', str(SR), '-'], capture_output=True).stdout
m = np.frombuffer(raw, np.float32); rate = 50.08
m = m - np.mean(m)
i = 0
while i < len(F):
    j = i
    while j < len(F) and F[j][2] == F[i][2]: j += 1
    if F[i][2] == 1:
        a, b, o = int(F[i][1] / rate * SR), int(F[j-1][1] / rate * SR), int(F[i][0] * SR); seg = m[a:b][:len(snd) - o]; snd[o:o + len(seg)] += seg * .12
    i = j
piece = [np.zeros(int(round(PRO * SR)), np.float32)]
for a, b, k in SEG: piece.append(snd[int(a * SR):int(b * SR)] if k == 1 else np.zeros(int((b - a) / k * SR), np.float32))
snd = np.concatenate(piece)[:int(TOTAL * SR)]
for tt, f in clicks:
    if C1 <= tt < C2: continue
    k = int(.012 * SR); c = rng.normal(size=k) * np.exp(-np.arange(k) / (.0022 * SR)) * .05; a = int(place(tt) * SR); seg = c.astype(np.float32)[:max(len(snd) - a, 0)]; snd[a:a + len(seg)] += seg
said = [(.3, 'intro'), (PRO + .25, 'name')] + [(place(tt) + .25, k) for tt, k in marks if k not in ('intro', 'name') and cues[k][1]]
end_of = 0
for tt, k in said:
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', f'vo/{k}.wav', '-f', 'f32le', '-ac', '1', '-ar', str(SR), '-'], capture_output=True).stdout
    v = np.frombuffer(raw, np.float32); a = int(tt * SR); snd[a:a + len(v)] += v[:len(snd) - a]
    if tt < end_of - .05: print('overlap', k, tt, end_of)
    end_of = tt + len(v) / SR
    if end_of > TOTAL: print('cut off', k)
with wave.open(take + '/mix.wav', 'wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(snd, -1, 1) * 32767).astype('<i2').tobytes())
open(take + '/parts.txt', 'w').write(''.join(f"file 'p{q}.mp4'\n" for q in range(parts)))
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-i', take + '/parts.txt', '-i', take + '/mix.wav', '-c:v', 'copy',
    '-af', 'loudnorm=I=-17:TP=-2.5:LRA=11,aresample=48000', '-c:a', 'aac', '-b:a', '160k', '-movflags', '+faststart', out], check=True)
print('film', round(TOTAL, 1), 's')
