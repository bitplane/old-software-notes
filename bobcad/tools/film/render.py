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
DRAW = (400, 314, 470)
FISH = (392, 312, 385)
ARCBOX = (300, 230, 420)
CODE = (600, 225, 300)
CODELOW = (600, 440, 300)
NCMENU = (560, 230, 420)
# per scene: (seconds of the take after the scene start, rect = centre x, centre y, height in take pixels)
keys = {
 'L02': [(0, FULL)],
 'L03': [(0, FULL), (1.2, ARCBOX), (10.5, DRAW)],
 'L04': [(0, DRAW)],
 'L05': [(0, (330, 230, 430)), (6.0, DRAW)],
 'L06': [(0, FULL)],
 'L07': [(0, (560, 210, 400))],
 'L08': [(0, FULL), (.5, (590, 265, 450))],
 'L09': [(0, FULL)],
 'L10': [(0, FULL)],
 'L11': [(0, ARCBOX), (12.0, DRAW)],
 'L12': [(0, (320, 240, 440)), (10.0, DRAW)],
 'L13': [(0, DRAW)],
 'L14': [(0, DRAW), (3.0, (340, 260, 450)), (9.5, FISH)],
 'L15': [(0, (300, 230, 420)), (18.5, (300, 290, 400))],
 'L16': [(0, FISH), (4.0, (300, 220, 420))],
 'L17': [(0, FISH)],
 'L18': [(0, FISH)],
 'L19': [(0, FULL), (4.0, (590, 265, 450)), (8.0, FULL)],
 'L20': [(0, NCMENU), (5.0, (590, 265, 450))],
 'L21': [(0, (540, 230, 390)), (10.0, FULL)],
 'L22': [(0, CODELOW)],
 'L23': [(0, NCMENU), (5.0, FULL)],
 'L24': [(0, (560, 300, 450))],
 'L25': [(0, CODE)],
 'L26': [(0, (300, 220, 420))],
 'L27': [(0, (600, 300, 400))],
 'L28': [(0, FULL), (2.5, FISH)],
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
final_t = m['scenes'][-1][1] - 1.5          # the finished picture
plan = []                                    # per output frame: (source time, rect)
starts = {}
def ease(u): return u * u * (3 - 2 * u)
def mix(a, b, u): return tuple(a[i] + (b[i] - a[i]) * u for i in range(3))
def still(line, t, r0, r1, length):
    starts[line] = len(plan) / FPS + .3
    n = int(length * FPS)
    for k in range(n): plan.append((t, mix(r0, r1, k / max(n - 1, 1))))
still('L01', final_t, (400, 312, 450), (392, 312, 378), dur['L01'] + .7)
prev = (400, 300, 600)
for sid, a, b in scenes:
    if sid == 'L27':
        # reading the code: hold one frame of the take with both tool changes listed, then move to the outline
        code, fish = (640, 190, 240), (256, 318, 335)
        at = len(plan) / FPS
        tb = dur['L27'] + .65
        D = tb + dur['L27b'] + .45
        starts['L27'] = at + .25; starts['L27b'] = at + tb
        print('L27 at %.1f for %.1f' % (at, D))
        for k in range(int(round(D * FPS))):
            o = k / FPS
            if o < tb:
                r = mix(prev, code, ease(min(o / .9, 1)))
                r = (r[0], r[1], r[2] * (1 - .05 * o / tb))
            else:
                r = mix((code[0], code[1], code[2] * .95), fish, ease(min((o - tb) / 1.4, 1)))
                r = (r[0], r[1], r[2] * (1 - .06 * (o - tb) / (D - tb)))
            plan.append((a + 4.0, r))
        prev = fish
        continue
    segs = kept(a, b)
    A = sum(y - x for x, y in segs)
    V = dur[sid]
    Vb = dur.get(sid + 'b', 0)
    if Vb: V += Vb + .6
    D = min(max(A, V + .5), max(V + 2.6, A / 1.4))
    if sid == 'L28': D = V + .8
    starts[sid] = len(plan) / FPS + .25
    if Vb: starts[sid + 'b'] = len(plan) / FPS + min(max(dur[sid] + .9, D * .55), D - Vb - .15)
    print(sid, 'at %.1f for %.1f, speed %.2f' % (len(plan) / FPS, D, max(A / D, 1)))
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
still('TAIL', final_t, (392, 312, 385), (396, 312, 430), 3.8)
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
# single white repaints (a window opening or closing) would flash: find them and hold the frame before
g = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', W + '/out/%s.mkv' % take, '-fps_mode', 'cfr', '-r', '30', '-vf', 'scale=80:60', '-f', 'rawvideo', '-pix_fmt', 'gray', '-'], stdout=subprocess.PIPE)
lum = np.frombuffer(g.stdout.read(), np.uint8).reshape(-1, 4800).mean(axis=1); g.wait()
flash = {i for i in range(10, len(lum) - 10) if lum[i] - lum[i-10:i].min() > 40 and lum[i] - lum[i+1:i+11].min() > 40}
print('flash frames held:', len(flash))
p = frames(final_t); final = read(p); p.kill()
p = frames(0); idx = -1; cur = None
MARKS = [(1.0, 3.3, [(175, 555, 664)]), (3.4, 4.9, [(189, 555, 627)]), (5.0, 9.0, [(203, 555, 722), (259, 555, 762)]),
         (9.0, 10.4, [(231, 555, 629)]), (10.4, 11.8, [(189, 579, 627)]), (11.8, 13.5, [(245, 618, 640)])]
def mark2(buf, at):
    # the two tool changes, while he says the spindle is not started again after them
    if 'L27' in starts and 3.6 <= at < dur['L27'] + .3:
        px = np.frombuffer(buf, np.uint8).reshape(600, 800, 3).copy()
        for y in (133, 189):
            part = px[y - 7:y + 7, 552:596]
            part[:, :, 2] = (part[:, :, 2] * .25).astype(np.uint8)
        return px.tobytes()
    return buf
def mark(buf, at):
    for a, b, rows in MARKS:
        if a <= at < b:
            px = np.frombuffer(buf, np.uint8).reshape(600, 800, 3).copy()
            for y, x0, x1 in rows:
                part = px[y - 7:y + 7, x0 - 3:x1]
                part[:, :, 2] = (part[:, :, 2] * .25).astype(np.uint8)
            return px.tobytes()
    return buf
def render(buf, rect):
    cx, cy, h = rect
    w = h * 16 / 9
    im = Image.frombuffer('RGB', (800, 600), buf).resize((2400, 1800), Image.NEAREST)
    x0, y0 = cx - w / 2, cy - h / 2
    if w >= 800: x0 = 400 - w / 2
    else: x0 = min(max(x0, 0), 800 - w)
    y0 = min(max(y0, 0), 600 - h) if h <= 600 else 300 - h / 2
    return im.transform((1920, 1080), Image.AFFINE, (w * 3 / 1920, 0, x0 * 3, 0, h * 3 / 1080, y0 * 3), Image.BILINEAR, fillcolor=(0, 0, 0)).tobytes()
for i, (t, rect) in enumerate(plan):
    if t == final_t: buf = final
    else:
        want = int(t * FPS)
        while idx < want:
            b = read(p)
            if len(b) < 800 * 600 * 3: break
            idx += 1
            if idx not in flash or cur is None: cur = b
        buf = cur
    enc.stdin.write(render(mark2(mark(buf, i / FPS - starts['L25']), i / FPS - starts['L27']), rect))
enc.stdin.close(); enc.wait(); p.kill()
print('wrote', out)
