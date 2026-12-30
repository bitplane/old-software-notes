#!/usr/bin/env python3
"""cut.py OUT.mp4 - on the host: the take with its camera moves, the pointer drawn where the script had it (the screen
grab has none), click rings, an enlarged copy of the prompt line while a point is typed; quiet stretches run faster;
the finished drawing alone at both ends; the voice. Reads W/raw.mkv, W/take.json, W/voice/, W/shots/hero.png."""
import json, math, os, subprocess as sp, sys, wave
import numpy as np
from PIL import Image, ImageDraw
W = os.environ.get('W') or os.path.dirname(os.path.dirname(os.path.abspath(__file__))); out = sys.argv[1]
FPS, SW, SH, CW, PAD, K = 30, 640, 480, 854, 107, 3          # canvas 854x480 with the screen in the middle, drawn 3x
SURROUND, PAPER = (44, 46, 52), (192, 192, 192)
T = json.load(open(W + '/take.json'))
start = float(sp.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=start_time', '-of', 'csv=p=0', W + '/raw.mkv']))
def dur(n):
    with wave.open(f'{W}/voice/{n}.wav') as w: return w.getnframes() / w.getframerate()
voice = []; t = .9
for n in ('01', '02', '03'): voice.append((t, n)); t += dur(n) + .45
INTRO = t + .2
a0, a1 = T['begin'], T['finish']
merged = []
for s, e in sorted((max(a0, s - .1), min(a1, s + dur(n) + .25)) for s, n in T['lines']):
    if merged and s <= merged[-1][1]: merged[-1][1] = max(merged[-1][1], e)
    else: merged.append([s, e])
rt, ot = [a0], [0.0]
def add(to, M): rt.append(to); ot.append(ot[-1] + M)
def quiet(to):
    g = to - rt[-1]
    if g > 0: add(to, g if g <= 1.4 else min(max(1.4, g / 2), 3.0))
for s, e in merged:
    quiet(s)
    if e > rt[-1]: add(e, e - rt[-1])
quiet(a1)
rt, ot = np.array(rt), np.array(ot)
o_of = lambda r: float(np.interp(r, rt, ot)); r_of = lambda o: float(np.interp(o, ot, rt))
BODY = float(ot[-1]); T_END = INTRO + BODY
voice += [(INTRO + o_of(s), n) for s, n in T['lines']]
t = T_END + .5
for n in ('z1', 'z2'): voice.append((t, n)); t += dur(n) + .55
TOTAL = t + 1.7
voice.sort(); last = 0
for s, n in voice:
    if s < last - .05 or s - last > 4: print('check', n, 'at', round(s, 1), 'gap', round(s - last, 1))
    last = s + dur(n)
ease = lambda f: (lambda g: g * g * (3 - 2 * g))(min(1, max(0, f)))
shot = Image.open(W + '/shots/hero.png').convert('RGB').crop((88, 14, 622, 466))
h = int(shot.height * 1.04); hw = h * 16 // 9
hero = Image.new('RGB', (hw, h), PAPER); hero.paste(shot, ((hw - shot.width) // 2, (h - shot.height) // 2))
hero = hero.resize((hw * 4, h * 4), Image.Resampling.NEAREST)
def herof(k):
    w, hh = hero.width / k, hero.height / k; cx, cy = hero.width / 2, hero.height / 2
    return hero.resize((1920, 1080), Image.Resampling.LANCZOS, box=(cx - w / 2, cy - hh / 2, cx + w / 2, cy + hh / 2))
# a dialog box opens at the click on its menu entry: the camera leaves from that click, so the whole box is seen at once
def when(c): return max([a for a, x, y in T['clicks'] if a <= c[0]], default=c[0]) if c[3] in (470, 540) else c[0]
cams = sorted([o_of(when(c)), c[1] + PAD, c[2], c[3], .8 if c[3] in (470, 540) else c[4]] for c in T['cams'])
def camera(o):
    cur = (427., 240., 854.)
    for i, (a, x, y, w, d) in enumerate(cams):
        if a > o: break
        e = min(o, cams[i + 1][0] if i + 1 < len(cams) else o); f = ease((e - a) / d)
        cur = tuple(p + (q - p) * f for p, q in zip(cur, (x, y, w)))
    return cur
path = np.array(T['path'])
def pointer(r): return float(np.interp(r, path[:, 0], path[:, 1])), float(np.interp(r, path[:, 0], path[:, 2]))
spans = []
for a, b in T['typing']:
    a, b = o_of(a), o_of(b) + .35
    if spans and a - spans[-1][1] < .9: spans[-1][1] = b
    else: spans.append([a, b])
clicks = [(o_of(a), x, y) for a, x, y in T['clicks']]
ARROW = [(0, 0), (0, 12), (3, 9.3), (5.2, 14), (7.6, 12.9), (5.4, 8.4), (9, 8.4)]
enc = sp.Popen(['nice', '-n', '10', 'ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '1920x1080', '-r', str(FPS), '-i', '-',
                '-c:v', 'libx264', '-crf', '18', '-preset', 'medium', '-threads', '4', '-pix_fmt', 'yuv420p', W + '/video.mp4'], stdin=sp.PIPE)
def put(im, o):
    f = min(1, (TOTAL - o) / .8)
    if f < 1: im = Image.fromarray((np.asarray(im) * max(0, f)).astype(np.uint8))
    enc.stdin.write(im.tobytes())
NI = int(round(INTRO * FPS))
for i in range(NI):
    u = i / NI; im = herof(1.0 + .075 * (ease(u / .6) - ease((u - .65) / .35)))
    if u * INTRO < .5: im = Image.blend(Image.new('RGB', im.size), im, u * INTRO / .5)
    put(im, i / FPS)
src = sp.Popen(['ffmpeg', '-v', 'error', '-ss', f'{a0 - start:.3f}', '-i', W + '/raw.mkv', '-vf', f'fps={FPS}', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=sp.PIPE)
have = -1; last = None; big = (None, None); cache = (None, None)
for i in range(int(round(BODY * FPS))):
    o = i / FPS; r = r_of(o); want = int(round((r - a0) * FPS))
    while have < want:
        d = src.stdout.read(SW * SH * 3)
        if len(d) != SW * SH * 3: break
        last = d; have += 1
    cx, cy, w = camera(o); w = min(w, 853.3) * (1 - .014 * (.5 - .5 * math.cos(2 * math.pi * o / 7.0))); hh = w * 9 / 16
    cx = min(max(cx, w / 2), CW - w / 2); cy = min(max(cy, hh / 2), SH - hh / 2); ox, oy, s = cx - w / 2, cy - hh / 2, 1920 / w
    px, py = pointer(r)
    marks = [(x, y, o - a) for a, x, y in clicks if 0 <= o - a < .4]
    inset = any(a <= o <= b for a, b in spans)
    key = (have, round(ox, 2), round(oy, 2), round(w, 2), round(px, 1), round(py, 1), str(marks), inset)
    if key != cache[0]:
        if big[0] != have:
            frame = Image.frombytes('RGB', (SW, SH), last)
            c = Image.new('RGB', (CW * K, SH * K), SURROUND); c.paste(frame.resize((SW * K, SH * K), Image.Resampling.NEAREST), (PAD * K, 0))
            big = (have, c, frame)
        im = big[1].resize((1920, 1080), Image.Resampling.BICUBIC, box=(ox * K, oy * K, (ox + w) * K, (oy + hh) * K))
        g = ImageDraw.Draw(im)
        for x, y, age in marks:
            f = age / .4; rad = (4 + 10 * f) * s; X, Y = (x + PAD - ox) * s, (y - oy) * s
            g.ellipse((X - rad, Y - rad, X + rad, Y + rad), outline=(255, 140, 0), width=max(2, round(1.6 * s * (1 - f))))
        X, Y = (px + PAD - ox) * s, (py - oy) * s
        g.polygon([(X + a * s, Y + b * s) for a, b in ARROW], fill=(0, 235, 235), outline=(0, 0, 150), width=max(2, round(s * .8)))
        if inset:
            src_box = (0, 470, 270, 480); b = big[2].crop(src_box).resize((270 * 5, 10 * 5), Image.Resampling.NEAREST)
            bx, by = 1920 - b.width - 40, 1080 - b.height - 36
            g.rectangle((bx - 7, by - 7, bx + b.width + 6, by + b.height + 6), fill=(255, 170, 0)); im.paste(b, (bx, by))
        cache = (key, im)
    put(cache[1], INTRO + o)
src.stdout.close(); src.kill(); src.wait()
NE = int(round((TOTAL - T_END) * FPS))
for i in range(NE):
    o = T_END + i / FPS; put(herof(1.0 + .07 * (.5 - .5 * math.cos(2 * math.pi * i / FPS / 11))), o)
enc.stdin.close(); enc.wait()
with wave.open(f'{W}/voice/01.wav') as w: R = w.getframerate()
snd = np.zeros(int(TOTAL * R) + R, np.float32)
for t, m in voice:
    with wave.open(f'{W}/voice/{m}.wav') as w: a = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32)
    j = int(t * R); snd[j:j + len(a)] += a[:len(snd) - j]
with wave.open(W + '/voice.wav', 'wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(R); w.writeframes(np.clip(snd[:int(TOTAL * R)], -32768, 32767).astype(np.int16).tobytes())
sp.run(['nice', '-n', '10', 'ffmpeg', '-y', '-v', 'error', '-i', W + '/video.mp4', '-i', W + '/voice.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'copy',
        '-af', 'loudnorm=I=-15.6:TP=-2.5:LRA=11,aresample=48000', '-c:a', 'aac', '-b:a', '160k', '-movflags', '+faststart', '-map_metadata', '-1', '-shortest', out], check=True)
json.dump(dict(total=TOTAL, intro=INTRO, body=BODY, lines=[[round(t, 1), m] for t, m in voice]), open(W + '/marks.json', 'w'))
print('length', round(TOTAL, 1), 'intro', round(INTRO, 1), 'take', round(a1 - a0, 1), '->', round(BODY, 1))
