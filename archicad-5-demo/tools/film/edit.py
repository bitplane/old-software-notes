#!/usr/bin/env python3
"""Cut the take: eased zooms with a slow drift, narration placed at the logged beat times.
Usage: edit.py TAKEDIR/NAME OUT.mp4   (reads NAME.mkv and NAME.json from TAKEDIR; voice/ beside scripts/)"""
import json, subprocess as sp, sys, wave
from pathlib import Path
from PIL import Image

sys.dont_write_bytecode = True
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here))
from script import BEATS, PRELUDE, CODA

W, H, FPS = 1280, 720, 30
FULL = (0, 0, 1239)
voice = here.parent / 'voice'
dur = json.loads((voice / 'dur.json').read_text())
base = Path(sys.argv[1])
output = Path(sys.argv[2])
work = here.parent / 'edit'
work.mkdir(exist_ok=True)
log = json.loads(base.with_suffix('.json').read_text())
lines = {b[0]: b[1] for b in BEATS}
# zoom for the stills at the start and end: the finished picture, large
FINAL = json.loads((here / 'final.json').read_text())  # {"t": source second, "rect": [x, y, w]}
# per beat overrides: replace the logged zooms ([[seconds after the beat starts, x, y, w], ...]), or play faster
OVER = json.loads((here / 'over.json').read_text()) if (here / 'over.json').exists() else {}

plan = []    # (source seconds, rect, pace of drift) for every output frame
speech = []  # (output seconds, wav)


def ease(u):
    return u * u * (3 - 2 * u)


def mix(a, b, u):
    return tuple(p + (q - p) * u for p, q in zip(a, b))


def zoomed(rect, k):
    x, y, w = rect
    h = w * 9 / 16
    nw = w * (1 - k)
    nh = nw * 9 / 16
    return (x + (w - nw) / 2, y + (h - nh) / 2, nw)


def now():
    return len(plan) / FPS


def still(seconds, src, start, end):
    n = round(seconds * FPS)
    for i in range(n):
        plan.append((src, mix(start, end, i / max(1, n - 1))))


# opening: the finished bridge, large
rect = tuple(FINAL['rect'])
for i, _ in enumerate(PRELUDE):
    speech.append((now() + 0.25, voice / f'pre{i}.wav'))
    a, b = (rect, zoomed(rect, 0.05)) if i % 2 == 0 else (zoomed(rect, 0.05), zoomed(rect, 0.01))
    still(dur[f'pre{i}'] + 0.6, FINAL['t'], a, b)

# the work
current = FULL
glide_from, glide_at, held_since = FULL, 0.0, 0.0
for bi, beat in enumerate(log):
    name = beat['name']
    over = OVER.get(name, {})
    start = beat['t0']
    end = log[bi + 1]['t0'] if bi + 1 < len(log) else beat['t1']
    keys = over.get('z')
    keys = [(start + k[0], tuple(k[1:])) for k in keys] if keys else [(t, (x, y, w)) for t, x, y, w in beat['z']]
    # widen for a dialog as it opens, not after it
    keys = [(t - 1.7 if w in (820, 780) else t, (x, y, w)) for t, (x, y, w) in keys]
    if bi == 0:
        held_since = glide_at = now()
    # the list of materials is taller than the dialog: show all of it while it is open
    marks = beat['marks']
    for j, (mt, mx, my) in enumerate(marks[:-1]):
        if (mx, my) in ((254, 118), (239, 113), (247, 113)):
            keys += [(mt - 0.6, (0, 0, 1146)), (marks[j + 1][0] + 0.3, (30, 40, 820))]
    keys.sort(key=lambda k: k[0])
    speech.append((now() + 0.15, voice / f'{name}.wav'))
    speed = over.get('speed', 1)
    length = max((end - start) / speed, dur[name] + 0.35)
    if f'x_{name}' in dur:
        spare = length - 0.15 - dur[name] - dur[f'x_{name}']
        speech.append((now() + 0.15 + dur[name] + max(0.4, spare / 2), voice / f'x_{name}.wav'))
    for i in range(round(length * FPS)):
        src = min(end - 1 / FPS, start + i / FPS * speed)
        t = now()
        while keys and keys[0][0] <= src:
            target = keys.pop(0)[1]
            if target != current:
                shown = plan[-1][1] if plan else current
                current, glide_from, glide_at, held_since = target, shown, t, t
        drift = min(0.07, max(0.0, t - held_since - 0.7) * 0.007)
        if current[2] < 700:
            drift *= 0.5
        r = zoomed(current, drift)
        u = (t - glide_at) / 0.7
        if u < 1:
            r = mix(glide_from, zoomed(current, 0), ease(max(0, u)))
        plan.append((src, r))

# the program plays its camera walk in under two seconds: show that part at a quarter of the speed
beats = {b['name']: b for b in log}
click = beats['anim']['marks'][-1][0]
stop = beats['corner']['t0']
i0 = next(i for i, (src, _) in enumerate(plan) if src >= click and src != FINAL['t'])
for i in range(i0, len(plan)):
    src, r = plan[i]
    if src >= stop:
        break
    plan[i] = (min(src, click + (i - i0) / FPS * 0.22), r)

# ending: the finished bridge again
speech.append((now() + 0.4, voice / 'coda.wav'))
still(dur['coda'] + 2.2, FINAL['t'], zoomed(rect, 0.05), rect)

total = len(plan) / FPS
track = bytearray(round(total * 22050) * 2)
last = 0.0
for at, path in speech:
    with wave.open(str(path)) as w:
        data = w.readframes(w.getnframes())
        rate = w.getframerate()
        assert rate == 22050 and w.getnchannels() == 1
        assert at >= last - 0.02, (path, at, last)
        if at - last > 4.5:
            print(f'quiet {at - last:.1f}s before {path.name} at {at:.1f}')
        last = at + w.getnframes() / rate
    s = round(at * 22050) * 2
    data = data[:len(track) - s]
    track[s:s + len(data)] = data
with wave.open(str(work / 'narration.wav'), 'wb') as w:
    w.setparams((1, 2, 22050, 0, 'NONE', 'not compressed'))
    w.writeframes(bytes(track))
(work / 'speech.json').write_text(json.dumps([(round(a, 2), p.stem) for a, p in speech]))
print(f'{total:.1f}s, {len(plan)} frames', flush=True)

# render
decode = sp.Popen(['ffmpeg', '-nostdin', '-loglevel', 'error', '-threads', '2', '-i', str(base.with_suffix('.mkv')),
                   '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=sp.PIPE)
encode = sp.Popen(['nice', '-n', '10', 'ffmpeg', '-nostdin', '-loglevel', 'error', '-y', '-f', 'rawvideo',
                   '-pix_fmt', 'rgb24', '-s', '1920x1080', '-r', str(FPS), '-i', '-', '-an', '-c:v', 'libx264',
                   '-threads', '4', '-preset', 'medium', '-crf', '18', '-pix_fmt', 'yuv420p',
                   str(work / 'video.mp4')], stdin=sp.PIPE)
size = W * H * 3
final_index = round(FINAL['t'] * FPS)
# the final picture is needed first: fetch it on its own
final = sp.run(['ffmpeg', '-nostdin', '-loglevel', 'error', '-ss', f"{FINAL['t']:.3f}", '-i',
                str(base.with_suffix('.mkv')), '-frames:v', '1', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'],
               stdout=sp.PIPE, check=True).stdout
index, frame = -1, None
previous = (None, None)
for src, (x, y, w) in plan:
    if src == FINAL['t']:
        raw, key = final, 'final'
    else:
        want = round(src * FPS)
        while index < want:
            chunk = decode.stdout.read(size)
            if len(chunk) < size:
                break
            frame, index = chunk, index + 1
        raw, key = frame, index
    h = w * 9 / 16
    x = min(max(0, x), W - w)
    y = min(max(0, y), 697 - h)
    state = (key, round(x, 2), round(y, 2), round(w, 2))
    if state != previous[0]:
        picture = Image.frombuffer('RGB', (W, H), raw, 'raw', 'RGB', 0, 1)
        previous = (state, picture.resize((1920, 1080), Image.BICUBIC, box=(x, y, x + w, y + h)).tobytes())
    encode.stdin.write(previous[1])
encode.stdin.close()
assert encode.wait() == 0
decode.kill()
sp.run(['ffmpeg', '-nostdin', '-loglevel', 'error', '-y', '-i', str(work / 'video.mp4'), '-i',
        str(work / 'narration.wav'), '-map', '0:v', '-map', '1:a', '-c:v', 'copy',
        '-af', 'loudnorm=I=-16.4:TP=-2.4:LRA=8', '-ar', '48000', '-c:a', 'aac', '-b:a', '160k',
        '-movflags', '+faststart', str(output)], check=True)
