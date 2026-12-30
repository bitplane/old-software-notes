#!/usr/bin/env python3
"""render.py TAKEDIR SCRIPT.tsv VOICEDIR OUT.mp4 - cut the stills of film.py to the narration.
The finished drawing (last picture of the take) opens the film under the first three lines."""
import hashlib, json, os, subprocess, sys, wave
from PIL import Image

FPS, RATE = 30, 22050
OPENING = ['intro', 'reason', 'shop']
FULL = (0.0, 0.0, 800.0)
take, script, voices, out = sys.argv[1:5]
T = {s['name']: s for s in json.load(open(take + '/timeline.json'))}
lines = [l.rstrip('\n').split('\t') for l in open(script) if '\t' in l]


def length(name):
    with wave.open(f'{voices}/{name}.wav') as w:
        return w.getnframes() / w.getframerate()


last = [e[1] for s in T.values() for e in s['ev'] if e[0] == 'f'][-1]
pictures, cues = [], []          # (hash, rect, shrink) per picture; (line, first picture)
view = goal = start = FULL
step = 24
run, prev, creep = 0, None, 0.0


def emit(h, n):
    """Show still h for n pictures. A still that would sit there drifts slowly instead."""
    global view, step, run, prev, creep, start, goal
    for _ in range(n):
        if due and len(pictures) >= due[0][0]:
            start, goal, step = view, due.pop(0)[1], 0
        if step < 24:
            step += 1
            t = step / 24
            s = t * t * (3 - 2 * t)
            view = tuple(a + (b - a) * s for a, b in zip(start, goal))
        run = run + 1 if h == prev else 0
        prev = h
        creep = min(0.09, creep + 0.0012) if run > 30 else max(0.0, creep - 0.004)
        x, y, w = view
        if w < 760:          # zoomed: back off a little, which cuts nothing
            gw = w * (1 + creep)
            pictures.append((h, (x - (gw - w) / 2, y - (gw - w) * 0.375, gw), 0.0))
        else:
            pictures.append((h, view, creep * 0.8))


# closer looks while the words run on with little happening: part -> (how far through it, rectangle)
ALL = (115, 122, 550)
LOOKS = {'size': [(0.6, (0, 0, 432))], 'fillet2': [(0.55, (175, 140, 490))], 'break_': [(0.68, (175, 140, 490))],
         'ends': [(0.22, (175, 140, 490)), (0.66, (130, 112, 560))], 'hatch2': [(0.45, (175, 140, 490))],
         'done': [(0.30, ALL), (0.68, (0, 0, 800))]}
due = []


def mix(keys, s):
    for (s0, r0), (s1, r1) in zip(keys, keys[1:]):
        if s <= s1:
            t = (s - s0) / (s1 - s0)
            t = 0.25 * t + 0.75 * t * t * (3 - 2 * t)
            return tuple(a + (b - a) * t for a, b in zip(r0, r1))
    return keys[-1][1]


# the opening looks round the finished drawing: whole window, the crank, the sizes, the title
CRANK = (115, 122, 550)
KEYS = [(0, FULL), (0.2, (0, 0, 760)), (0.34, CRANK), (0.5, (30, 50, 710)), (0.64, CRANK), (0.78, (10, 10, 750)), (0.9, (80, 90, 610)), (1.0, CRANK)]
opening = [round((length(n) + 0.7) * FPS) for n in OPENING]
total, done = sum(opening), 0
for name, n in zip(OPENING, opening):
    cues.append((name, len(pictures)))
    for i in range(n):
        pictures.append((last, mix(KEYS, done / total), 0.0))
        done += 1

report = []
meant = FULL
for name, _ in lines:
    if name in OPENING or '~' in name:
        continue
    ev = [list(e) for e in T[name]['ev']]
    more = name + '~2'
    said = dict(lines)
    voice_n = round((length(name) + 0.7) * FPS)
    if more in said:
        voice_n += round((length(more) + 0.8) * FPS)
    action = sum(e[2] for e in ev if e[0] == 'f')
    # long waits in the recording are cut down where the drawing runs far ahead of the words
    cap = 24
    while action > voice_n + 4 * FPS and cap > 3:
        for e in ev:
            if e[0] == 'f':
                e[2] = min(e[2], cap)
        action = sum(e[2] for e in ev if e[0] == 'f')
        cap -= 3
    want = max(action, voice_n)
    beats = sum(1 for e in ev if e[0] == 'b')
    slack = want - action
    each = slack // (beats + 1)
    first = len(pictures)
    cues.append((name, first))
    shown = None
    due[:] = [(first + int(f * want), r) for f, r in LOOKS.get(name, [])]
    if goal != meant:
        start, goal, step = view, meant, 0
    for e in ev:
        if e[0] == 'f':
            shown = e[1]
            emit(e[1], e[2])
        elif e[0] == 'v':
            new = FULL if e[1] in (None, 'full') or name == 'title2' else tuple(float(v) for v in e[1])
            meant = new
            if new != goal:
                start, goal, step = view, new, 0
        elif e[0] == 'b' and shown:
            emit(shown, each)
            slack -= each
    emit(shown, max(0, slack))
    if more in said:
        a_end = first + round((length(name) + 0.8) * FPS)
        late = len(pictures) - round((length(more) + 0.7) * FPS)
        cues.append((more, max(a_end, min(late, (first + len(pictures)) // 2))))
    report.append((name, round(action / FPS, 1), round(voice_n / FPS, 1), round((len(pictures) - first) / FPS, 1)))
emit(pictures[-1][0], 60)
print('part action voice length:', report, flush=True)

# the voice
track = bytearray(int(len(pictures) / FPS * RATE) * 2)
timing = []
for name, first in cues:
    with wave.open(f'{voices}/{name}.wav') as w:
        data = w.readframes(w.getnframes())
    at = int((first / FPS + 0.3) * RATE) * 2
    track[at:at + len(data)] = data
    timing.append((first / FPS + 0.3, name, len(data) / 2 / RATE))
voice = out + '.voice.wav'
with wave.open(voice, 'wb') as w:
    w.setparams((1, 2, RATE, 0, 'NONE', 'not compressed'))
    w.writeframes(bytes(track[:int(len(pictures) / FPS * RATE) * 2]))
said = dict(lines)
with open(out + '.timing.tsv', 'w') as f:
    for at, name, dur in timing:
        f.write(f'{at:.2f}\t{dur:.2f}\t{name}\t{said[name]}\n')
print('length', len(pictures) / FPS, flush=True)

target = 'I=-16.7:TP=-3:LRA=9'
m = subprocess.run(['ffmpeg', '-hide_banner', '-i', voice, '-af', f'loudnorm={target}:print_format=json', '-f', 'null', '-'],
                   capture_output=True, text=True, check=True).stderr
v = json.loads(m[m.rindex('{'):m.rindex('}') + 1])
af = (f'loudnorm={target}:measured_I={v["input_i"]}:measured_TP={v["input_tp"]}:measured_LRA={v["input_lra"]}'
      f':measured_thresh={v["input_thresh"]}:offset={v["target_offset"]}:linear=true,aresample=48000')
enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '1920x1080', '-r', str(FPS), '-i', '-',
                        '-i', voice, '-map', '0:v', '-map', '1:a', '-map_metadata', '-1', '-af', af,
                        '-c:v', 'libx264', '-threads', '4', '-preset', 'medium', '-crf', '18', '-pix_fmt', 'yuv420p',
                        '-c:a', 'aac', '-b:a', '160k', '-shortest', '-movflags', '+faststart', out], stdin=subprocess.PIPE)
big, key, buf = {}, None, None
for h, r, shrink in pictures:
    k = (h, tuple(round(v, 2) for v in r), round(shrink, 4))
    if k != key:
        key = k
        if h not in big:
            if len(big) > 40:
                big.clear()
            big[h] = Image.open(f'{take}/f/{h}.png').convert('RGB').resize((2400, 1800), Image.NEAREST)
        x, y, w = r
        w = min(w, 800.0)
        x, y = max(0.0, min(x, 800 - w)), max(0.0, min(y, 600 - w * 0.75))
        ow, oh = round(1440 * (1 - shrink)), round(1080 * (1 - shrink))
        im = Image.new('RGB', (1920, 1080))
        im.paste(big[h].resize((ow, oh), Image.BICUBIC, box=(x * 3, y * 3, (x + w) * 3, (y + w * 0.75) * 3)), ((1920 - ow) // 2, (1080 - oh) // 2))
        buf = im.tobytes()
    enc.stdin.write(buf)
enc.stdin.close()
assert enc.wait() == 0
os.remove(voice)
