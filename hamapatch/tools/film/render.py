#!/usr/bin/env python3
"""render.py OUT.mp4 : the film from the stills (take/), the logged pointer and the voice lines (voice/). Run from anywhere."""
import json, math, os, subprocess as sp, sys, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
W = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); out = sys.argv[1]; FPS = 30
ev = json.load(open(W + '/take/log.json'))['ev']
def vlen(n):
    with wave.open(f'{W}/voice/{n}.wav') as w: return w.getnframes() / w.getframerate()

# events by line
groups = []; cur = None
for e in ev:
    if e[0] == 'line': cur = (e[1], []); groups.append(cur)
    elif cur: cur[1].append(e)
    else: first = e[1]
G = dict(groups)
# line 28: the third trip to the Show menu clicked between two entries; leave it out
g = G['28']; at = [i for i, e in enumerate(g) if e[0] == 'cam' and e[1] == 420]
end = next(i for i in range(at[2], len(g)) if g[i][0] == 'cam' and g[i][1] == 640)
del g[at[2]:end]
# line 31: a click after the restart that did nothing
g = G['31']; i = next(i for i, e in enumerate(g) if e[0] == 'move' and e[1] == 640 and e[2] == 388)
j = next(k for k in range(i, len(g)) if g[k][0] == 'frame')
del g[i:j + 1]

cache = {}
def raw(f):
    if f not in cache:
        if len(cache) > 40: cache.clear()
        cache[f] = Image.open(W + '/take/' + f).convert('RGB')
    return cache[f]
def blocks(a):                                     # solid black patches of 40 x 40 and more: Wine's repainting fault
    m = a.sum(2) == 0
    b = m.reshape(72, 10, 128, 10).all(axis=(1, 3))
    big = np.zeros_like(b)
    for y in range(72 - 3):
        for x in range(128 - 3):
            if b[y:y + 4, x:x + 4].all(): big[y:y + 4, x:x + 4] = True
    if not big.any(): return None
    im = Image.fromarray((big * 255).astype(np.uint8)).resize((1280, 720), Image.NEAREST).filter(ImageFilter.MaxFilter(21))
    return m & (np.asarray(im) > 0)
clean = {}; last_clean = [None]; patched = []; dark = []
BLUE = None
def prepare(f):
    global BLUE
    if f in clean: return clean[f]
    a = np.asarray(raw(f)).copy()
    if (a.sum(2) == 0).mean() > .9:                # the moment after closing: show the empty desktop
        a[:] = (37, 111, 149); dark.append(f)
    else:
        m = blocks(a)
        if m is not None and last_clean[0] is not None:
            a[m] = last_clean[0][m]; patched.append(f)
        else: last_clean[0] = a
    clean[f] = Image.fromarray(a); return clean[f]
order = [first] + [e[1] for n, g in groups for e in g if e[0] in ('frame', 'drag', 'type')]
for f in order: prepare(f)
print('patched', len(patched), 'dark', len(dark))

# timeline: per line, a list of (duration, kind, data)
def natural(g, p):
    a = []; prev = None
    for e in g:
        k = e[0]
        if k == 'move':
            d = math.hypot(e[1] - p[0], e[2] - p[1]); a.append([min(.8, .12 + d / 1100) if d else 0, 'move', (e[1], e[2])]); p = (e[1], e[2])
        elif k == 'press': a.append([.16, 'press', (e[1], e[2])])
        elif k == 'frame': a.append([.3 if prev in ('press', None) else .1, 'img', e[1]])
        elif k == 'drag': a.append([.065, 'drag', (e[1], e[2], e[3])]); p = (e[2], e[3])
        elif k == 'type': a.append([.14, 'img', e[1]])
        elif k == 'wait': a.append([e[1], 'wait', None])
        elif k == 'cam': a.append([0, 'cam', (e[1], e[2], e[3])])
        prev = k
    return a, p
ease = lambda f: (lambda g: g * g * (3 - 2 * g))(min(1, max(0, f)))
T = 0.; voice = []; actions = []; spins = []
def say(n, t):
    voice.append((t, n))
# opening: the finished model turning
t = .7
for n in ('01', '02', '03'): say(n, t); t += vlen(n) + .45
spins.append((0., t)); T = t
p = (640, 400)
for n, g in groups:
    a, p = natural(g, p)
    N = sum(x[0] for x in a); v = vlen(n)
    want = v + .5
    if N > v + 2.6: f = (v + 2.6) / N
    else: f = min(1.8, max(1., want / N)) if N else 1
    dur = max(N * f, want)
    say(n, T + .15)
    print(n, 'voice %.1f acts %.1f line %.1f' % (v, N, dur))
    t = T + .2
    for d, k, x in a:
        d *= f if k in ('move', 'drag', 'wait') or f < 1 else 1
        actions.append((t, d, k, x)); t += d
    T = max(T + dur, t + .05)
# ending: turning again
say('33', T + .5); spins.append((T, T + max(vlen('33') + 3.2, 8.0))); TOTAL = spins[1][1]
print('total', round(TOTAL, 1))

spinimg = {}
def spin(i):
    if i not in spinimg: spinimg[i] = Image.open(W + '/take/spin%03d.png' % i).convert('RGB').crop((318, 158, 1398, 766)).resize((1920, 1080), Image.LANCZOS)
    return spinimg[i]
ARROW = [(0, 0), (0, 17), (4, 13), (7, 20), (10, 19), (7, 12), (12, 12)]

enc = sp.Popen(['nice', '-n', '10', 'ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '1920x1080', '-r', '30', '-i', '-', '-c:v', 'libx264', '-crf', '19',
                '-preset', 'medium', '-threads', '4', '-pix_fmt', 'yuv420p', W + '/film/video.mp4'], stdin=sp.PIPE)
def put(im, t):
    f = min(1, (TOTAL - t) / .9)
    if f < 1: im = Image.fromarray((np.asarray(im) * max(0, f)).astype(np.uint8))
    enc.stdin.write(im.tobytes())
ai = 0; img = first; ptr = (640, 400); cam0 = (640., 360., 1280.); cam1 = cam0; camt = -9; marks = []; key = None; frame = None
def camnow(t):
    f = ease((t - camt) / .9); return tuple(a + (b - a) * f for a, b in zip(cam0, cam1))
for i in range(int(round(TOTAL * FPS))):
    t = i / FPS
    if t < spins[0][1]:
        put(spin((i * 2 // 5) % 144), t); continue
    if t >= spins[1][0]:
        put(spin((int((t - spins[1][0]) * 12) ) % 144), t); continue
    moving = None
    while ai < len(actions) and actions[ai][0] <= t:
        s, d, k, x = actions[ai]
        if k == 'move' and t < s + d: moving = (s, d, x); break
        if k == 'move': ptr = x
        elif k == 'press': ptr = x; marks.append((s, x))
        elif k == 'img': img = x
        elif k == 'drag': img = x[0]; ptr = (x[1], x[2])
        elif k == 'cam': cam0 = camnow(s); cam1 = x; camt = s
        ai += 1
    pos = ptr
    if moving:
        s, d, x = moving; f = ease((t - s) / d); pos = (ptr[0] + (x[0] - ptr[0]) * f, ptr[1] + (x[1] - ptr[1]) * f)
    cx, cy, w = camnow(t)
    w *= 1 - .035 * (.5 - .5 * math.cos(2 * math.pi * t / 6.0))
    h = w * 9 / 16; cx = min(max(cx, w / 2), 1280 - w / 2); cy = min(max(cy, h / 2), 720 - h / 2)
    ox, oy, s = cx - w / 2, cy - h / 2, 1920 / w
    k2 = (img, round(cx, 2), round(cy, 2), round(w, 2))
    if k2 != key:
        key = k2; frame = prepare(img).resize((1920, 1080), Image.LANCZOS, box=(ox, oy, ox + w, oy + h))
    im = frame.copy(); dr = ImageDraw.Draw(im)
    for a, (px, py) in marks:
        age = t - a
        if 0 <= age < .4:
            r = (6 + 12 * age / .4) * s; X, Y = (px - ox) * s, (py - oy) * s
            dr.ellipse((X - r, Y - r, X + r, Y + r), outline=(255, 140, 0), width=max(2, round(2.6 * s * (1 - age / .4))))
    marks = [m for m in marks if t - m[0] < .4]
    k_ = min(2.6, max(1.6, s * 1.05)); X, Y = (pos[0] - ox) * s, (pos[1] - oy) * s
    dr.polygon([(X + px * k_, Y + py * k_) for px, py in ARROW], fill=(255, 255, 255), outline=(0, 0, 0), width=max(2, round(k_)))
    put(im, t)
enc.stdin.close(); enc.wait()
with wave.open(f'{W}/voice/01.wav') as w: R, ch = w.getframerate(), w.getnchannels()
snd = np.zeros((int(TOTAL * R) + R, ch), np.float32)
for t, n in voice:
    with wave.open(f'{W}/voice/{n}.wav') as w: a = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32).reshape(-1, ch)
    j = int(t * R); snd[j:j + len(a)] += a[:len(snd) - j]
with wave.open(W + '/film/voice.wav', 'wb') as w: w.setnchannels(ch); w.setsampwidth(2); w.setframerate(R); w.writeframes(np.clip(snd[:int(TOTAL * R)], -32768, 32767).astype(np.int16).tobytes())
sp.run(['nice', '-n', '10', 'ffmpeg', '-y', '-v', 'error', '-i', W + '/film/video.mp4', '-i', W + '/film/voice.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'copy',
        '-af', 'loudnorm=I=-15.8:TP=-2.5:LRA=11,aresample=48000', '-c:a', 'aac', '-b:a', '160k', '-movflags', '+faststart', '-map_metadata', '-1', '-shortest', out], check=True)
