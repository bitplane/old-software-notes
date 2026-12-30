#!/usr/bin/env python3
"""cut.py OUT.mp4 : the two takes, the zooms, a ring at each click and the voice. Run on the host from the work folder."""
import json, os, subprocess as sp, sys, wave
import numpy as np
from PIL import Image, ImageDraw
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); out = sys.argv[1]; FPS = 30
A = json.load(open(H + '/film/take.json')); B = json.load(open(H + '/film/take2.json'))
def start(f): return float(sp.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=start_time', '-of', 'csv=p=0', f]))
def dur(n):
    with wave.open(f'{H}/voice/{n}.wav') as w: return w.getnframes() / w.getframerate()
line = lambda L, n: next(t for t, m, d in L['lines'] if m == n)
a0, a1 = line(A, '04') - .5, line(A, '26') - .25
b0 = line(B, '26') - .25; last = B['lines'][-1]; b1 = last[0] + last[2] + 2.0
voice = []; t = .8
for n in ('01', '02', '03'): voice.append((t, n)); t += dur(n) + .5
INTRO = t; TA = INTRO; TB = TA + (a1 - a0); TOTAL = TB + (b1 - b0)
voice += [(TA + s - a0, n) for s, n, d in A['lines'] if s < a1] + [(TB + s - b0, n) for s, n, d in B['lines']]
# short lines that fill the longer waits, at times in the finished film
voice += [(128.6, 'f1'), (137.4, 'f2'), (148.0, 'f3'), (172.6, 'f4'), (179.2, 'f5'), (216.4, 'f6')]
def frames(f, t0, t1):
    n = int(round((t1 - t0) * FPS))
    p = sp.Popen(['ffmpeg', '-v', 'error', '-ss', f'{t0 - start(f):.3f}', '-i', f, '-vf', 'fps=30', '-frames:v', str(n), '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=sp.PIPE)
    last = None
    for i in range(n):
        d = p.stdout.read(1024 * 768 * 3)
        if len(d) == 1024 * 768 * 3: last = d
        yield i, last
    p.stdout.close(); p.wait()
ease = lambda f: (lambda g: g * g * (3 - 2 * g))(min(1, max(0, f)))
def camera(cams, t):
    cur = (512., 308., 1024.)
    for i, (a, x, y, w, d) in enumerate(cams):
        if a > t or not w: break
        e = min(t, cams[i + 1][0] if i + 1 < len(cams) else t); f = ease((e - a) / d)
        cur = tuple(p + (q - p) * f for p, q in zip(cur, (x, y, w)))
    return cur
def crop(img, cx, cy, w):
    h = w * 9 / 16
    cx = min(max(cx, w / 2), 1024 - w / 2); cy = min(max(cy, h / 2), 768 - h / 2)
    return img.resize((1920, 1080), Image.Resampling.LANCZOS, box=(cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2)), (cx - w / 2, cy - h / 2, 1920 / w)
# the finished toy: the front window alone, on more of its own grey
def hero_canvas(d):
    src = Image.frombytes('RGB', (1024, 768), d); grey = src.getpixel((20, 600))
    g = ImageDraw.Draw(src); g.rectangle((0, 38, 195, 62), fill=grey); g.rectangle((47, 132, 73, 158), fill=grey)
    view = src.crop((0, 44, 594, 630))
    a = np.asarray(view).astype(int); xs = np.where((np.abs(a - np.array(grey)).sum(2) > 12).any(0))[0]
    mid = (xs.min() + xs.max()) // 2; W = 1180
    c = Image.new('RGB', (W, 664), grey); c.paste(view, (W // 2 - mid, 39)); return c
def hero(c, k, dy=0.):
    w = c.width / k; h = w * 9 / 16; cx, cy = c.width / 2, c.height / 2 + dy
    h = min(h, c.height)
    return c.resize((1920, 1080), Image.Resampling.LANCZOS, box=(cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2))
final = Image.open(H + '/shots/L30.png').convert('RGB').tobytes()
HERO = hero_canvas(final)
enc = sp.Popen(['nice', '-n', '10', 'ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '1920x1080', '-r', '30', '-i', '-', '-c:v', 'libx264', '-crf', '19',
                '-preset', 'medium', '-threads', '4', '-pix_fmt', 'yuv420p', H + '/film/video.mp4'], stdin=sp.PIPE)
def put(im, t):
    f = min(1, (TOTAL - t) / .9)
    if f < 1: im = Image.fromarray((np.asarray(im) * max(0, f)).astype(np.uint8))
    enc.stdin.write(im.tobytes())
ni = int(round(INTRO * FPS))
for i in range(ni):                               # opening: the whole toy, coming slowly closer and back
    u = i / ni; k = 1.0 + .07 * (ease(u / .55) - ease((u - .6) / .4)); put(hero(HERO, k), i / FPS)
def play(f, log, t0, t1, T0):
    cams = sorted(log['cams']); hero_at = next((c[0] for c in cams if not c[3]), 1e18); cache = (None, None)
    for i, d in frames(f, t0, t1):
        t = t0 + i / FPS; o = T0 + i / FPS
        if t >= hero_at + .25:
            put(hero(HERO, 1.035 - .035 * np.cos(2 * np.pi * (t - hero_at - .25) / 11)), o); continue
        cx, cy, w = camera(cams, t)
        w *= 1 - .022 * (.5 - .5 * np.cos(2 * np.pi * o / 6.5))
        marks = [(px, py, t - a) for a, px, py in log['clicks'] if 0 <= t - a < .35]
        key = (d, round(cx, 2), round(cy, 2), round(w, 2), str(marks))
        if key != cache[0]:
            im, (ox, oy, s) = crop(Image.frombytes('RGB', (1024, 768), d), cx, cy, w)
            g = ImageDraw.Draw(im)
            for px, py, age in marks:
                f_ = age / .35; r = (5 + 10 * f_) * s; X, Y = (px - ox) * s, (py - oy) * s
                g.ellipse((X - r, Y - r, X + r, Y + r), outline=(255, 170, 0), width=max(2, round(2.4 * s * (1 - f_))))
            cache = (key, im)
        put(cache[1], o)
play(H + '/film/raw.mkv', A, a0, a1, TA)
play(H + '/film/raw2.mkv', B, b0, b1, TB)
enc.stdin.close(); enc.wait()
with wave.open(f'{H}/voice/01.wav') as w: R, ch = w.getframerate(), w.getnchannels()
snd = np.zeros((int(TOTAL * R) + R, ch), np.float32)
for t, n in voice:
    with wave.open(f'{H}/voice/{n}.wav') as w: a = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32).reshape(-1, ch)
    j = int(t * R); snd[j:j + len(a)] += a[:len(snd) - j]
with wave.open(H + '/film/voice.wav', 'wb') as w: w.setnchannels(ch); w.setsampwidth(2); w.setframerate(R); w.writeframes(np.clip(snd[:int(TOTAL * R)], -32768, 32767).astype(np.int16).tobytes())
sp.run(['nice', '-n', '10', 'ffmpeg', '-y', '-v', 'error', '-i', H + '/film/video.mp4', '-i', H + '/film/voice.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'copy',
        '-af', 'loudnorm=I=-15.6:TP=-2.2:LRA=11,aresample=48000', '-c:a', 'aac', '-b:a', '160k', '-movflags', '+faststart', '-map_metadata', '-1', '-shortest', out], check=True)
json.dump(dict(total=TOTAL, lines=[[round(t, 1), n] for t, n in voice]), open(H + '/film/marks.json', 'w'))
print('length', round(TOTAL, 1), 'intro', round(INTRO, 1), 'TB', round(TB, 1))
