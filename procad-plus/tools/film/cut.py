#!/usr/bin/env python3
"""cut.py OUT.mp4 - on the host: the take with its camera moves, click rings and an enlarged copy of the coordinate box
while it is typed in; the stretches with no talk are run faster; the finished drawing alone at both ends; the voice.
Reads W/raw.mkv, W/take.json, W/voice/, W/shots/final.png."""
import json, os, subprocess as sp, sys, wave
import numpy as np
from PIL import Image, ImageDraw
W = os.environ.get('W') or os.path.dirname(os.path.dirname(os.path.abspath(__file__))); out = sys.argv[1]
FPS, SW, SH = 30, 960, 540
CANVAS = (47, 96, 571, 468)                  # the sheet inside ProCAD+'s window, in screen pixels
BOX = (418, 18, 628, 39)                     # the coordinate box
DIM = (565, 0, 940, 50)                      # the little "Dimension text" box, top right
T = json.load(open(W + '/take.json'))
start = float(sp.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=start_time', '-of', 'csv=p=0', W + '/raw.mkv']))
def dur(n):
    with wave.open(f'{W}/voice/{n}.wav') as w: return w.getnframes() / w.getframerate()
voice = []; t = .8
for n in ('01', '02'): voice.append((t, n)); t += dur(n) + .5
INTRO = t + .2
a0, a1 = T['begin'], T['finish']
# time map: talk runs as recorded; a quiet gap is shortened to at most about MAXQ seconds
def dim_box(d):                              # is the "Dimension text" box open in this frame?
    return all(sum(abs(v - 119) for v in d[(y * SW + x) * 3:(y * SW + x) * 3 + 3]) > 30 for x, y in ((700, 8), (900, 25)))
def dim_spans():                             # when it is open: those moments run at their real speed too
    p = sp.Popen(['ffmpeg', '-v', 'error', '-i', W + '/raw.mkv', '-vf', 'fps=10', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=sp.PIPE)
    out, i, was = [], 0, False
    while True:
        d = p.stdout.read(SW * SH * 3)
        if len(d) < SW * SH * 3: return out
        on = dim_box(d); t = start + i / 10
        if on and not was: out.append([t - .1, t + .2])
        elif on: out[-1][1] = t + .2
        was = on; i += 1
talk = sorted((max(a0, s - .1), min(a1, s + dur(n) + .3)) for s, n in T['lines'])
merged = []
for s, e in talk:
    if merged and s <= merged[-1][1]: merged[-1][1] = max(merged[-1][1], e)
    else: merged.append([s, e])
dims = [(a, b) for a, b in dim_spans() if a0 < a < a1]
rt, ot = [a0], [0.0]
def add(to, M): rt.append(to); ot.append(ot[-1] + M)
def quiet(to):
    """a stretch without talk, shortened to 4.2 s at most; the moments with the measured size on screen get 1.1 s of it"""
    a = rt[-1]
    if to - a <= 0: return
    pieces, at_ = [], a
    for x, y in dims:
        x, y = max(x, at_), min(y, to)
        if y <= x: continue
        if x > at_: pieces.append((x, False))
        pieces.append((y, True)); at_ = y
    if to > at_: pieces.append((to, False))
    L = [p[0] - q for p, q in zip(pieces, [a] + [p[0] for p in pieces])]
    fixed = sum(min(l, 1.1) for l, p in zip(L, pieces) if p[1]); rest = sum(l for l, p in zip(L, pieces) if not p[1])
    want = rest if rest <= 1.6 else min(max(1.6, rest / 2.4), 4.2)
    want = min(want, max(.6, 4.2 - fixed))
    for l, (end, d) in zip(L, pieces): add(end, min(l, 1.1) if d else want * l / rest)
for s, e in merged:
    quiet(s)
    if e > rt[-1]: add(e, e - rt[-1])
quiet(a1)
rt, ot = np.array(rt), np.array(ot)
o_of = lambda r: float(np.interp(r, rt, ot)); r_of = lambda o: float(np.interp(o, ot, rt))
BODY = float(ot[-1])
voice += [(INTRO + o_of(s), n) for s, n in T['lines']]
T_END = INTRO + BODY; t = T_END + .5
for n in ('e1', 'e2'): voice.append((t, n)); t += dur(n) + .5
TOTAL = t + 1.6
voice.sort(); last = 0
for s, n in voice:
    if s < last - .05 or s - last > 4.8: print('check', n, 'at', round(s, 1), 'gap', round(s - last, 1))
    last = s + dur(n)
ease = lambda f: (lambda g: g * g * (3 - 2 * g))(min(1, max(0, f)))
page = Image.open(W + '/shots/final.png').convert('RGB').crop(CANVAS)
h = int(page.height * 1.04); hero = Image.new('RGB', (h * 16 // 9, h), 'white'); hero.paste(page, ((hero.width - page.width) // 2, (h - page.height) // 2))
def herof(k):
    w, hh = hero.width / k, hero.height / k; cx, cy = hero.width / 2, hero.height / 2
    return hero.resize((1920, 1080), Image.Resampling.LANCZOS, box=(cx - w / 2, cy - hh / 2, cx + w / 2, cy + hh / 2))
# a dialogue box opens as soon as its icon is clicked: move the camera from that click, not after the redraw
DIALOGS = {(220,150,520), (230,297,620), (240,235,600), (300,370,560), (240,215,540), (240,350,640), (250,350,680), (300,320,520)}
icons = [a for a, px, py in T['clicks'] if px == 12]
cams = []
for c in T['cams']:
    at_, view = c[0], tuple(c[1:4])
    if view in DIALOGS:
        at_ = max([a for a in icons if a <= c[0]], default=c[0]) + .2
        if view == (300,320,520): view = (287,320,540)
    if view == (480,270,700): view = (400,270,800)     # the refusal, with the whole drawing window
    cams.append([o_of(at_), *view, c[4]])
cams.sort()
def camera(o):
    cur = (416., 236., 832.)
    for i, (a, x, y, w, d) in enumerate(cams):
        if a > o: break
        e = min(o, cams[i + 1][0] if i + 1 < len(cams) else o); f = ease((e - a) / d)
        cur = tuple(p + (q - p) * f for p, q in zip(cur, (x, y, w)))
    return cur
typing = [[o_of(a), o_of(b)] for a, b in T['typing']]
spans = []
for a, b in typing:
    if spans and a - spans[-1][1] < 1.2: spans[-1][1] = b
    else: spans.append([a, b + .3])
clicks = [(o_of(a), px, py) for a, px, py in T['clicks']]
enc = sp.Popen(['nice', '-n', '10', 'ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '1920x1080', '-r', str(FPS), '-i', '-',
                '-c:v', 'libx264', '-crf', '18', '-preset', 'medium', '-threads', '4', '-pix_fmt', 'yuv420p', W + '/video.mp4'], stdin=sp.PIPE)
def put(im, o):
    f = min(1, (TOTAL - o) / .8)
    if f < 1: im = Image.fromarray((np.asarray(im) * max(0, f)).astype(np.uint8))
    enc.stdin.write(im.tobytes())
NI = int(round(INTRO * FPS))
for i in range(NI):                                     # opening: the finished drawing, coming slowly closer and back
    u = i / NI; im = herof(1.0 + .07 * (ease(u / .55) - ease((u - .6) / .4)))
    if u * INTRO < .5: im = Image.blend(Image.new('RGB', im.size), im, u * INTRO / .5)
    put(im, i / FPS)
src = sp.Popen(['ffmpeg', '-v', 'error', '-ss', f'{a0 - start:.3f}', '-i', W + '/raw.mkv', '-vf', f'fps={FPS}', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=sp.PIPE)
have = -1; last = None; cache = (None, None)
for i in range(int(round(BODY * FPS))):
    o = i / FPS; want = int(round((r_of(o) - a0) * FPS))
    while have < want:
        d = src.stdout.read(SW * SH * 3)
        if len(d) != SW * SH * 3: break
        last = d; have += 1
    cx, cy, w = camera(o); w *= 1 - .012 * (.5 - .5 * np.cos(2 * np.pi * o / 6.0)); hh = w * 9 / 16
    cx = min(max(cx, w / 2), SW - w / 2); cy = min(max(cy, hh / 2), SH - hh / 2); ox, oy, s = cx - w / 2, cy - hh / 2, 1920 / w
    marks = [(px, py, o - a) for a, px, py in clicks if 0 <= o - a < .35]
    inset = any(a <= o <= b for a, b in spans)
    dim = dim_box(last)
    key = (have, round(ox, 2), round(oy, 2), round(w, 2), str(marks), inset, dim)
    if key != cache[0]:
        frame = Image.frombytes('RGB', (SW, SH), last)
        im = frame.resize((1920, 1080), Image.Resampling.BICUBIC, box=(ox, oy, ox + w, oy + hh))
        g = ImageDraw.Draw(im)
        for px, py, age in marks:
            f = age / .35; r = (5 + 9 * f) * s; X, Y = (px - ox) * s, (py - oy) * s
            g.ellipse((X - r, Y - r, X + r, Y + r), outline=(0, 90, 255), width=max(2, round(2.4 * s * (1 - f))))
        if inset or dim:
            src_box, k = (DIM, 2.6) if dim else (BOX, 3.4)
            b = frame.crop(src_box).resize((int((src_box[2] - src_box[0]) * k), int((src_box[3] - src_box[1]) * k)), Image.Resampling.BICUBIC)
            X, Y = 1920 - b.width - 48, 1080 - b.height - 48
            g.rectangle((X - 8, Y - 8, X + b.width + 7, Y + b.height + 7), fill=(255, 190, 0)); im.paste(b, (X, Y))
        cache = (key, im)
    put(cache[1], INTRO + o)
src.stdout.close(); src.kill(); src.wait()
NE = int(round((TOTAL - T_END) * FPS))
for i in range(NE):                                     # end: the finished drawing again
    o = T_END + i / FPS; put(herof(1.0 + .05 * (.5 - .5 * np.cos(2 * np.pi * i / FPS / 9))), o)
enc.stdin.close(); enc.wait()
with wave.open(f'{W}/voice/01.wav') as w: R = w.getframerate()
snd = np.zeros(int(TOTAL * R) + R, np.float32)
for t, m in voice:
    with wave.open(f'{W}/voice/{m}.wav') as w: a = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32)
    j = int(t * R); snd[j:j + len(a)] += a[:len(snd) - j]
with wave.open(W + '/voice.wav', 'wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(R); w.writeframes(np.clip(snd[:int(TOTAL * R)], -32768, 32767).astype(np.int16).tobytes())
sp.run(['nice', '-n', '10', 'ffmpeg', '-y', '-v', 'error', '-i', W + '/video.mp4', '-i', W + '/voice.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'copy',
        '-af', 'loudnorm=I=-15.6:TP=-2.2:LRA=11,aresample=48000', '-c:a', 'aac', '-b:a', '160k', '-movflags', '+faststart', '-map_metadata', '-1', '-shortest', out], check=True)
json.dump(dict(total=TOTAL, intro=INTRO, body=BODY, lines=[[round(t, 1), m] for t, m in voice]), open(W + '/marks.json', 'w'))
print('dim shown at', [round(INTRO + o_of(a) + .4, 1) for a, b in dims]); print('length', round(TOTAL, 1), 'intro', round(INTRO, 1), 'take', round(a1 - a0, 1), '->', round(BODY, 1))
