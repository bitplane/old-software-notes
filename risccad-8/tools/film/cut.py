#!/usr/bin/env python3
"""cut.py OUT.mp4 - on the host: the take with its camera moves and click rings, the finished drawing alone at both ends,
and the voice. Reads W/raw.mkv, W/take.json, W/voice/, W/shots/final.png."""
import json, os, subprocess as sp, sys, wave
import numpy as np
from PIL import Image, ImageDraw
W = os.environ.get('W') or os.path.dirname(os.path.dirname(os.path.abspath(__file__))); out = sys.argv[1]
FPS, SW, SH = 30, 1280, 1024
CROP = (195, 125, 1050, 655)                   # the board and its sizes inside the drawing window, in screen pixels
OPEN_LINES, END_LINES = ('i1', 'i2'), ('e1', 'e2')
T = json.load(open(W + '/take.json'))
start = float(sp.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=start_time', '-of', 'csv=p=0', W + '/raw.mkv']))
def dur(n):
    with wave.open(f'{W}/voice/{n}.wav') as w: return w.getnframes() / w.getframerate()
voice = []; t = .9
for n in OPEN_LINES: voice.append((t, n)); t += dur(n) + .5
INTRO = t
a0, a1 = T['begin'], T['finish']
voice += [(INTRO + s - a0, n) for s, n in T['lines']]
voice.sort()
T_END = INTRO + (a1 - a0); t = T_END + .6
for n in END_LINES: voice.append((t, n)); t += dur(n) + .6
TOTAL = t + 2.4
for after, n in (('pol3', 'paste'), ('whl2', 'sel'), ('open2', 'x3')):
    s0 = dict((m, v) for v, m in voice)[after]; voice.append((s0 + dur(after) + .9, n))
voice.sort()
G = 4.3; knots_u, knots_o = [0.], [0.]; cut = 0; end = 0
for s0, n in voice:
    if s0 - end > G and end > 0:
        a, b = end + .6, s0 - .6                   # hurry the middle of this stretch
        knots_u += [a, b]; knots_o += [a - cut, b - cut - (s0 - end - G)]; cut += s0 - end - G
    end = s0 + dur(n)
knots_u.append(TOTAL); knots_o.append(TOTAL - cut)
new = lambda u: float(np.interp(u, knots_u, knots_o)); old = lambda o: float(np.interp(o, knots_o, knots_u))
last = 0
for s, n in voice:                                  # report overlaps and quiet stretches
    if s < last - .05 or s - last > 5: pass
    last = s + dur(n)
ease = lambda f: (lambda g: g * g * (3 - 2 * g))(min(1, max(0, f)))
page = Image.open(W + '/shots/final.png').convert('RGB').crop(CROP)
h = int(page.height * 1.05); hero = Image.new('RGB', (h * 16 // 9, h), 'white'); hero.paste(page, ((hero.width - page.width) // 2, (h - page.height) // 2))
hero = hero.resize((hero.width * 3, hero.height * 3), Image.Resampling.LANCZOS)
def herof(k):
    w, hh = hero.width / k, hero.height / k; cx, cy = hero.width / 2, hero.height / 2
    return hero.resize((1920, 1080), Image.Resampling.LANCZOS, box=(cx - w / 2, cy - hh / 2, cx + w / 2, cy + hh / 2))
# views that cut into the board are widened, and dialogue views start high enough for the title bar
WIDER = {(330, 480, 660): (330, 440, 660), (760, 500, 900): (800, 540, 940), (320, 200, 640): (320, 180, 640)}
# camera corrections made after looking at the take
_L = {n: a for a, n in T['lines']}; _C = T['cams']
for c in _C:
    if c[1:4] == [430, 500, 520] and 0 <= c[0] - _L['whl'] < 1: c[1:4] = [460, 420, 900]     # keep the line style box in view
    if c[1:4] == [320, 700, 700]: c[1:4] = [260, 530, 620]                                   # the folder windows
    if c[1:4] == [640, 360, 1280] and _L['dim2'] < c[0] < _L['dim3']:
        c[0] = min(a for a, x, y in T['clicks'] if (x, y) == (772, 772)) + .1; c[5 - 1] = .6
for c in _C:
    if c[1:4] == [640, 660, 1280] and abs(c[0] - _L['ins']) < 1: c[0] = _L['ins1'] + .8      # go down as the window is dragged
_C += [[_L['ins'], 640, 360, 1280, 1.0]]
_C += [[_L['whl2'], 430, 500, 520, 1.0], [_L['ins2'] + .3, 643, 390, 940, 1.2]]
cams = sorted([c[0], *WIDER.get(tuple(c[1:4]), c[1:4]), c[4]] for c in T['cams'])
def camera(t):
    cur = (640., 360., 1280.)
    for i, (a, x, y, w, d) in enumerate(cams):
        if a > t: break
        e = min(t, cams[i + 1][0] if i + 1 < len(cams) else t); f = ease((e - a) / d)
        cur = tuple(p + (q - p) * f for p, q in zip(cur, (x, y, w)))
    return cur
enc = sp.Popen(['nice', '-n', '10', 'ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '1920x1080', '-r', str(FPS), '-i', '-',
                '-c:v', 'libx264', '-crf', '18', '-preset', 'medium', '-threads', '4', '-pix_fmt', 'yuv420p', W + '/video.mp4'], stdin=sp.PIPE)
def put(im, o):
    f = min(1, (TOTAL - o) / .8)
    if f < 1: im = Image.fromarray((np.asarray(im) * max(0, f)).astype(np.uint8))
    enc.stdin.write(im.tobytes())
u_total = TOTAL; voice = [(new(a), n) for a, n in voice]; TOTAL = new(u_total); T_END_U = T_END; T_END = new(T_END)
last = 0
for a, n in voice:
    if a < last - .05 or a - last > 4.6: print('check', n, round(a, 1), round(a - last, 1))
    last = a + dur(n)
v2 = []; last = 0
for a_, n_ in voice:                                 # never two sentences at once
    a_ = max(a_, last + .2); v2.append((a_, n_)); last = a_ + dur(n_)
voice = v2; last = 0
print('hurried away', round(cut, 1), 's')
NI = int(round(INTRO * FPS))
for i in range(NI):                                     # opening: the finished drawing, coming slowly closer and back
    u = i / NI; im = herof(1.0 + .06 * (ease(u / .55) - ease((u - .6) / .4)))
    if u * INTRO < .5: im = Image.blend(Image.new('RGB', im.size), im, u * INTRO / .5)
    put(im, i / FPS)
n = int(round((a1 - a0) * FPS)); got = 0
src = sp.Popen(['ffmpeg', '-v', 'error', '-ss', f'{a0 - start:.3f}', '-i', W + '/raw.mkv', '-vf', f'fps={FPS}', '-frames:v', str(n), '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=sp.PIPE)
last = None; cache = (None, None)
for i in range(int(round((T_END - INTRO) * FPS))):
    o = INTRO + i / FPS; u = old(o) - INTRO; k = min(n - 1, int(round(u * FPS)))
    while got <= k:
        d = src.stdout.read(SW * SH * 3); got += 1
        if len(d) == SW * SH * 3: last = d
    t = a0 + u
    cx, cy, w = camera(t); w *= 1 - .01 * (.5 - .5 * np.cos(2 * np.pi * o / 6.0)); hh = w * 9 / 16
    cx = min(max(cx, w / 2), SW - w / 2); cy = min(max(cy, hh / 2), SH - hh / 2); ox, oy, s = cx - w / 2, cy - hh / 2, 1920 / w
    marks = [(px, py, t - a) for a, px, py in T['clicks'] if 0 <= t - a < .35]
    key = (last, round(ox, 2), round(oy, 2), round(w, 2), str(marks))
    if key != cache[0]:
        im = Image.frombytes('RGB', (SW, SH), last).resize((1920, 1080), Image.Resampling.BICUBIC, box=(ox, oy, ox + w, oy + hh))
        g = ImageDraw.Draw(im)
        for px, py, age in marks:
            f = age / .35; r = (5 + 9 * f) * s; X, Y = (px - ox) * s, (py - oy) * s
            g.ellipse((X - r, Y - r, X + r, Y + r), outline=(0, 90, 255), width=max(2, round(2.4 * s * (1 - f))))
        cache = (key, im)
    put(cache[1], o)
src.stdout.close(); src.wait()
NE = int(round((TOTAL - T_END) * FPS))
for i in range(NE):                                     # end: the finished drawing again
    o = T_END + i / FPS; im = herof(1.0 + .05 * (.5 - .5 * np.cos(2 * np.pi * i / FPS / 9)))
    put(im, o)
enc.stdin.close(); enc.wait()
with wave.open(f'{W}/voice/i1.wav') as w: R = w.getframerate()
snd = np.zeros(int(TOTAL * R) + R, np.float32)
for t, m in voice:
    with wave.open(f'{W}/voice/{m}.wav') as w: a = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32)
    j = int(t * R); snd[j:j + len(a)] += a[:len(snd) - j]
with wave.open(W + '/voice.wav', 'wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(R); w.writeframes(np.clip(snd[:int(TOTAL * R)], -32768, 32767).astype(np.int16).tobytes())
sp.run(['nice', '-n', '10', 'ffmpeg', '-y', '-v', 'error', '-i', W + '/video.mp4', '-i', W + '/voice.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'copy',
        '-af', 'loudnorm=I=-15.6:TP=-2.6:LRA=11,aresample=48000', '-c:a', 'aac', '-b:a', '160k', '-movflags', '+faststart', '-map_metadata', '-1', '-shortest', out], check=True)
json.dump(dict(total=TOTAL, intro=INTRO, lines=[[round(t, 1), m] for t, m in voice]), open(W + '/marks.json', 'w'))
print('length', round(TOTAL, 1), 'intro', round(INTRO, 1))
