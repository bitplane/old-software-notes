#!/usr/bin/env python3
"""cut.py OUT.mp4 - on the host: the take with its camera moves and click rings, the finished drawing alone at both ends,
and the voice. Reads W/raw.mkv, W/take.json, W/voice/, W/shots/final.png."""
import json, os, subprocess as sp, sys, wave
import numpy as np
from PIL import Image, ImageDraw
W = os.environ.get('W') or os.path.dirname(os.path.dirname(os.path.abspath(__file__))); out = sys.argv[1]
FPS, SW, SH = 30, 960, 540
CANVAS = (178, 43, 848, 517)                 # the page inside Vector's window at Full view, in screen pixels
OPEN_LINES, END_LINES = ('01', '02', '03'), ('end1', 'end2')
T = json.load(open(W + '/take.json'))
start = float(sp.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=start_time', '-of', 'csv=p=0', W + '/raw.mkv']))
def dur(n):
    with wave.open(f'{W}/voice/{n}.wav') as w: return w.getnframes() / w.getframerate()
voice = []; t = .9
for n in OPEN_LINES: voice.append((t, n)); t += dur(n) + .5
INTRO = t
a0, a1 = T['begin'], T['finish']
# a line cued a second time by the take is replaced (the second orange fill), with one more sentence before it
said = set(); live = []
for s, n in T['lines']:
    if n in said and n == 'seeds+box': live += [(s - 5.2, 'seeds+on'), (s, 'seeds+orange')]
    else: live.append((s, n))
    said.add(n)
voice += [(INTRO + s - a0, n) for s, n in live]
at = dict((n, s) for s, n in reversed(voice))
voice += [(at[n] - back, f) for n, back, f in (('lugs', 5.2, 'fill1'), ('backr', 4.3, 'fill2'), ('frontr', 5.0, 'fill3'), ('seeds', 4.4, 'fill4'))]
voice.sort()
T_END = INTRO + (a1 - a0); t = T_END + .6
for n in END_LINES: voice.append((t, n)); t += dur(n) + .6
TOTAL = t + 2.4
last = 0
for s, n in voice:                                  # report overlaps and quiet stretches
    if s < last - .05 or s - last > 5: print('check', n, 'at', round(s, 1), 'gap', round(s - last, 1))
    last = s + dur(n)
ease = lambda f: (lambda g: g * g * (3 - 2 * g))(min(1, max(0, f)))
final = Image.open(W + '/shots/final.png').convert('RGB')
ImageDraw.Draw(final).rectangle((794, 434, 824, 468), fill=final.getpixel((780, 450)))   # the parked pointer
page = final.crop(CANVAS)
h = int(page.height * 1.04); hero = Image.new('RGB', (h * 16 // 9, h), 'white'); hero.paste(page, ((hero.width - page.width) // 2, (h - page.height) // 2))
def herof(k):
    w, hh = hero.width / k, hero.height / k; cx, cy = hero.width / 2, hero.height / 2
    return hero.resize((1920, 1080), Image.Resampling.LANCZOS, box=(cx - w / 2, cy - hh / 2, cx + w / 2, cy + hh / 2))
# the take's camera moves, with the dialogue view a little wider and a return to the drawing after each OK
BOXV = DRUMV = (500, 278, 836)                    # dialogues are big enough at this width, and the drum stays whole
cams = []
for c in T['cams']:
    if c[1:4] in ([460, 262, 660], [500, 270, 720], [490, 278, 820]): c = [c[0], *BOXV, c[4]]
    if c[1:4] == [380, 215, 660]: c = [c[0], 470, 270, 880, c[4]]
    cams.append(c)
OKS = ((691, 430), (560, 367), (504, 300), (518, 355), (520, 307))
for a, px, py in T['clicks']:
    if (round(px), round(py)) in OKS: cams.append([a + .35, *DRUMV, .8])
cams.sort()
def camera(t):
    cur = (480., 270., 960.)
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
NI = int(round(INTRO * FPS))
for i in range(NI):                                     # opening: the finished drawing, coming slowly closer and back
    u = i / NI; im = herof(1.0 + .06 * (ease(u / .55) - ease((u - .6) / .4)))
    if u * INTRO < .5: im = Image.blend(Image.new('RGB', im.size), im, u * INTRO / .5)
    put(im, i / FPS)
n = int(round((a1 - a0) * FPS))
src = sp.Popen(['ffmpeg', '-v', 'error', '-ss', f'{a0 - start:.3f}', '-i', W + '/raw.mkv', '-vf', f'fps={FPS}', '-frames:v', str(n), '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=sp.PIPE)
last = None; cache = (None, None)
for i in range(n):
    d = src.stdout.read(SW * SH * 3)
    if len(d) == SW * SH * 3: last = d
    t = a0 + i / FPS; o = INTRO + i / FPS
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
with wave.open(f'{W}/voice/01.wav') as w: R = w.getframerate()
snd = np.zeros(int(TOTAL * R) + R, np.float32)
for t, m in voice:
    with wave.open(f'{W}/voice/{m}.wav') as w: a = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32)
    j = int(t * R); snd[j:j + len(a)] += a[:len(snd) - j]
with wave.open(W + '/voice.wav', 'wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(R); w.writeframes(np.clip(snd[:int(TOTAL * R)], -32768, 32767).astype(np.int16).tobytes())
sp.run(['nice', '-n', '10', 'ffmpeg', '-y', '-v', 'error', '-i', W + '/video.mp4', '-i', W + '/voice.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'copy',
        '-af', 'loudnorm=I=-15.6:TP=-2.2:LRA=11,aresample=48000', '-c:a', 'aac', '-b:a', '160k', '-movflags', '+faststart', '-map_metadata', '-1', '-shortest', out], check=True)
json.dump(dict(total=TOTAL, intro=INTRO, lines=[[round(t, 1), m] for t, m in voice]), open(W + '/marks.json', 'w'))
print('length', round(TOTAL, 1), 'intro', round(INTRO, 1))
