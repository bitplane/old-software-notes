#!/usr/bin/env python3
"""cut the film on the host:  ~/.venv/bin/python -I render.py JOBFOLDER TAKE OUT.mp4
The take (800x600) is re-timed scene by scene to the voice lines, waits and pointer-homing are left out,
and the picture is framed on what is being talked about (rects = centre x, centre y, height in take pixels)."""
import sys, json, subprocess, wave, numpy as np
from PIL import Image
W, take, out = sys.argv[1], sys.argv[2], sys.argv[3]
m = json.load(open(W + '/out/%s.json' % take))
dur = {a: float(b) for a, b in (l.split() for l in open(W + '/voice/dur.txt'))}
FPS = 30
FULL = (400, 300, 600)
TABLE = (400, 345, 450)
DLG_G = (400, 300, 380)
TPL = (415, 205, 380)
CULV = (400, 300, 470)
PROF = (400, 310, 450)
NUMS = (285, 392, 315)
SEC = (422, 345, 360)
# keys per scene: (seconds of the take after the scene start, rect)
keys = {
 'L02': [(0, FULL), (1.6, (400, 300, 440))],
 'L03': [(0, FULL), (6.3, (300, 170, 340)), (11.0, FULL)],
 'L04': [(0, FULL)],
 'L05': [(0, FULL), (.3, TABLE)],
 'L06': [(0, TABLE)], 'L07': [(0, TABLE)],
 'L08': [(0, (400, 330, 520))], 'L09': [(0, FULL)],
 'L10': [(0, FULL), (.6, (480, 248, 360))],
 'L11': [(0, (480, 248, 360)), (.2, (340, 215, 360))],
 'L12': [(0, FULL)], 'L13': [(0, FULL)], 'L14': [(0, FULL)],
 'L15': [(0, PROF)], 'L16': [(0, PROF)],
 'L17': [(0, PROF), (.3, NUMS)],
 'L18': [(0, FULL)],
 'L19': [(0, FULL), (.2, (400, 300, 500)), (5.0, FULL)],
 'L20': [(0, DLG_G)], 'L21': [(0, DLG_G), (2.0, (400, 310, 450))],
 'L22': [(0, FULL), (5.5, TPL)], 'L23': [(0, TPL)],
 'L24': [(0, TPL), (1.5, FULL), (6.0, (412, 335, 270))],
 'L25': [(0, FULL), (2.5, CULV)], 'L26': [(0, CULV)], 'L27': [(0, CULV)],
 'L28': [(0, FULL), (4.0, PROF)], 'L29': [(0, PROF)],
 'L30': [(0, NUMS), (3.0, PROF)],
 'L31': [(0, PROF), (1.2, CULV)], 'L32': [(0, CULV)],
 'L33': [(0, FULL)],
 'L34': [(0, (415, 340, 400))],
 'L35': [(0, (400, 318, 470))],
}
# segments: (scene, list of kept (a,b) source intervals)
cuts = sorted(m['cuts'])
def kept(a, b):
    res, t = [], a
    for x, y in cuts:
        if y <= t or x >= b: continue
        if x > t: res.append((t, x))
        t = max(t, y)
    if b > t: res.append((t, b))
    return res
scenes = [(s[0], s[1], m['scenes'][i + 1][1]) for i, s in enumerate(m['scenes'][:-1])]
final_t = m['scenes'][-1][1] - 1.0          # the finished picture
plan = []                                    # per output frame: (source time, rect)
starts = {}
def ease(u): return u * u * (3 - 2 * u)
def mix(a, b, u): return tuple(a[i] + (b[i] - a[i]) * u for i in range(3))
def still(line, t, r0, r1, length):
    starts[line] = len(plan) / FPS + .3
    n = int(length * FPS)
    for k in range(n): plan.append((t, mix(r0, r1, k / max(n - 1, 1))))
still('L01', final_t, (405, 300, 600), (415, 338, 345), dur['L01'] + .9)
prev = (400, 300, 600)
for sid, a, b in scenes:
    segs = kept(a, b)
    A = sum(y - x for x, y in segs)
    V = dur[sid]
    D = min(max(A, V + .5), V + 2.6)
    if sid == 'L35': D = V + .8
    starts[sid] = len(plan) / FPS + .25
    n = int(round(D * FPS))
    # output position of each key: by source time after the scene start, cuts removed
    def pos(rel):
        t = a + rel; acc = 0
        for x, y in segs:
            if t <= x: break
            acc += min(t, y) - x
        return acc / A * D if A else 0
    ks = [(pos(r), rect) for r, rect in keys[sid]]
    for k in range(n):
        o = k / FPS
        s = min(o * A / D, A - .001) if A > D else min(o, A - .001)
        acc = 0
        for x, y in segs:
            if s < acc + (y - x): t = x + s - acc; break
            acc += y - x
        rect = prev
        for i, (p, r) in enumerate(ks):
            if o >= p:
                before = prev if i == 0 else ks[i - 1][1]
                rect = mix(before, r, ease(min((o - p) / .9, 1)))
        # a slow drift inwards, so the picture is never quite at rest
        z = 1 - .035 * (o / D)
        plan.append((t, (rect[0], rect[1], rect[2] * z)))
    prev = ks[-1][1]
still('TAIL', final_t, (400, 318, 455), (415, 335, 350), 5.0)
del starts['TAIL']
N = len(plan)
print('frames', N, 'seconds', N / FPS)
# ---- sound
sr = None; track = None
for line, at in starts.items():
    w = wave.open(W + '/voice/%s.wav' % line)
    if sr is None:
        sr = w.getframerate(); ch = w.getnchannels(); track = np.zeros(int(N / FPS * sr) * ch, np.int32)
    assert w.getframerate() == sr and w.getsampwidth() == 2
    d = np.frombuffer(w.readframes(w.getnframes()), np.int16)
    i = int(at * sr) * ch
    track[i:i + len(d)] += d[:len(track) - i]
with wave.open(W + '/out/voice.wav', 'wb') as w:
    w.setnchannels(ch); w.setsampwidth(2); w.setframerate(sr)
    w.writeframes(np.clip(track, -32768, 32767).astype(np.int16).tobytes())
json.dump(starts, open(W + '/out/starts.json', 'w'))
# ---- picture
enc = subprocess.Popen(['nice', '-n', '10', 'ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '1920x1080',
    '-r', str(FPS), '-i', '-', '-i', W + '/out/voice.wav', '-af', 'loudnorm=I=-17:TP=-2.5:LRA=11', '-ar', '48000',
    '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-pix_fmt', 'yuv420p', '-threads', '4', '-c:a', 'aac', '-b:a', '160k',
    '-shortest', '-movflags', '+faststart', out], stdin=subprocess.PIPE)
def frames(t):
    """the take's frame at source time t (times only go forward, except the two stills)"""
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-ss', str(max(t, 0)), '-i', W + '/out/%s.mkv' % take, '-fps_mode', 'cfr', '-r', '30', '-f', 'rawvideo',
        '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
    return p
def read(p): return p.stdout.read(800 * 600 * 3)
p = frames(final_t); final = read(p); p.kill()
p = frames(0); idx = -1; cur = None
def render(buf, rect):
    cx, cy, h = rect
    w = h * 16 / 9
    im = Image.frombuffer('RGB', (800, 600), buf).resize((2400, 1800), Image.NEAREST)
    x0, y0 = cx - w / 2, cy - h / 2
    if w >= 800: x0 = 400 - w / 2
    else: x0 = min(max(x0, 0), 800 - w)
    y0 = min(max(y0, 0), 600 - h) if h <= 600 else 300 - h / 2
    return im.transform((1920, 1080), Image.AFFINE, (w * 3 / 1920, 0, x0 * 3, 0, h * 3 / 1080, y0 * 3), Image.BILINEAR, fillcolor=(0, 0, 0)).tobytes()
for t, rect in plan:
    if t == final_t: buf = final
    else:
        want = int(t * FPS)
        while idx < want:
            b = read(p)
            if len(b) < 800 * 600 * 3: break
            cur = b; idx += 1
        buf = cur
    enc.stdin.write(render(buf, rect))
enc.stdin.close(); enc.wait(); p.kill()
print('wrote', out)
