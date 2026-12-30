#!/usr/bin/env python3
"""Cut the take: eased zooms with a slow drift, narration placed at the logged beat times.
Usage: edit.py TAKEDIR/NAME OUT.mp4   (reads NAME.mkv and NAME.json; voice/ beside scripts/)"""
import json, subprocess as sp, sys, wave
from pathlib import Path
from PIL import Image
sys.dont_write_bytecode = True
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here))
from script import PRELUDE
W, H, FPS = 1280, 720, 30
voice = here.parent / 'voice'
dur = json.loads((voice / 'dur.json').read_text())
base, output = Path(sys.argv[1]), Path(sys.argv[2])
work = here.parent / 'edit'; work.mkdir(exist_ok=True)
log = json.loads(base.with_suffix('.json').read_text())
final_t = log[-1]['t1'] - 0.4          # the finished drawing, pointer out of the way
WIDE, NEAR = (370, 165, 905), (415, 190, 815)     # bank and both lines of lettering

plan, speech = [], []
def ease(u): return u * u * (3 - 2 * u)
def mix(a, b, u): return tuple(p + (q - p) * u for p, q in zip(a, b))
def zoomed(r, k):
    x, y, w = r; h = w * 9 / 16; nw = w * (1 - k); nh = nw * 9 / 16
    return (x + (w - nw) / 2, y + (h - nh) / 2, nw)
def now(): return len(plan) / FPS
def still(seconds, a, b):
    n = round(seconds * FPS)
    for i in range(n): plan.append((final_t, mix(a, b, i / max(1, n - 1))))

# opening: the finished drawing, large
speech.append((now() + 0.3, 'pre0')); still(dur['pre0'] + 0.6, WIDE, NEAR)
speech.append((now() + 0.2, 'pre1')); still(dur['pre1'] + 0.6, NEAR, WIDE)

current = (0, 0, 1280); glide_from, glide_at, held = current, now(), now()
for bi, beat in enumerate(log):
    name = beat['name']
    start = beat['t0']
    end = log[bi + 1]['t0'] if bi + 1 < len(log) else beat['t1']
    keys = [(t - (0.3 if w < 800 else 0), (x, y, w)) for t, x, y, w in beat['z']]
    # the area box stays up for half a minute: whole box every time, a different framing for each line so it never stands still
    box = {'flat': (372, 226, 540), 'slope': (330, 205, 620), 'fifth': (372, 226, 540), 'six': (320, 195, 640)}
    if name in box: keys = [(start + 0.1, box[name])]
    if name == 'done': keys = [(t, (370, 165, 905)) for t, _ in keys]
    if name == 'type': keys.append((beat['marks'][-1][0] + 0.2, (370, 165, 905)))     # lettering placed: show all of it
    speech.append((now() + 0.15, name))
    cuts = beat.get('cut', [])
    length = max(end - start - sum(b - a for a, b in cuts), dur[name] + 0.35)
    src = start
    for i in range(round(length * FPS)):
        if i: src = min(end - 1 / FPS, src + 1 / FPS)
        for a, b in cuts:
            if a <= src < b: src = b
        t = now()
        while keys and keys[0][0] <= src:
            target = keys.pop(0)[1]
            if target != current:
                shown = plan[-1][1] if plan else current
                current, glide_from, glide_at, held = target, shown, t, t
        drift = min(0.07, max(0.0, t - held - 0.7) * 0.008)
        if current[2] < 700: drift *= 0.6
        r = zoomed(current, drift)
        # menus and file dialogs start at the screen's edge: drift from that corner, not the middle
        if current[0] < 5: r = (current[0], r[1], r[2])
        if current[1] < 15: r = (r[0], current[1], r[2])
        u = (t - glide_at) / 0.7
        if u < 1: r = mix(glide_from, zoomed(current, 0), ease(max(0, u)))
        plan.append((src, r))

# ending: the finished drawing again
speech.append((now() + 0.4, 'coda')); still(dur['coda'] + 2.0, NEAR, WIDE)

total = len(plan) / FPS
track = bytearray(round(total * 22050) * 2); last = 0.0
for at, n in speech:
    with wave.open(str(voice / f'{n}.wav')) as w:
        assert w.getframerate() == 22050 and w.getnchannels() == 1
        data = w.readframes(w.getnframes())
    assert at >= last - 0.02, (n, at, last)
    if at - last > 3.5: print(f'quiet {at - last:.1f}s before {n} at {at:.1f}')
    last = at + len(data) / 2 / 22050
    s = round(at * 22050) * 2; data = data[:len(track) - s]; track[s:s + len(data)] = data
with wave.open(str(work / 'narration.wav'), 'wb') as w:
    w.setparams((1, 2, 22050, 0, 'NONE', 'not compressed')); w.writeframes(bytes(track))
(work / 'speech.json').write_text(json.dumps([(round(a, 2), n) for a, n in speech]))
print(f'{total:.1f}s, {len(plan)} frames', flush=True)

size = W * H * 3
def grab(t):
    return sp.run(['ffmpeg', '-nostdin', '-loglevel', 'error', '-ss', f'{t:.3f}', '-i', str(base.with_suffix('.mkv')),
                   '-frames:v', '1', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=sp.PIPE, check=True, timeout=120).stdout
final = grab(final_t)
Image.frombuffer('RGB', (W, H), final, 'raw', 'RGB', 0, 1).save(work / 'final.png')
decode = sp.Popen(['ffmpeg', '-nostdin', '-loglevel', 'error', '-threads', '2', '-i', str(base.with_suffix('.mkv')),
                   '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=sp.PIPE)
encode = sp.Popen(['nice', '-n', '10', 'ffmpeg', '-nostdin', '-loglevel', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24',
                   '-s', '1920x1080', '-r', str(FPS), '-i', '-', '-an', '-c:v', 'libx264', '-threads', '4', '-preset', 'medium',
                   '-crf', '18', '-pix_fmt', 'yuv420p', str(work / 'video.mp4')], stdin=sp.PIPE)
index, frame, prev = -1, None, (None, None)
still_now = False
for src, (x, y, w) in plan:
    if src == final_t: raw, key = final, 'final'
    else:
        want = round(src * FPS)
        while index < want:
            chunk = decode.stdout.read(size)
            if len(chunk) < size: break
            frame, index = chunk, index + 1
        raw, key = frame, index
    h = w * 9 / 16
    x = min(max(0, x), W - w); y = min(max(0, y), H - h)
    state = (key, round(x, 2), round(y, 2), round(w, 2))
    if state != prev[0]:
        pic = Image.frombuffer('RGB', (W, H), raw, 'raw', 'RGB', 0, 1)
        prev = (state, pic.resize((1920, 1080), Image.BICUBIC, box=(x, y, x + w, y + h)).tobytes())
    encode.stdin.write(prev[1])
encode.stdin.close(); assert encode.wait() == 0; decode.kill()
sp.run(['ffmpeg', '-nostdin', '-loglevel', 'error', '-y', '-i', str(work / 'video.mp4'), '-i', str(work / 'narration.wav'),
        '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-af', 'loudnorm=I=-16.4:TP=-2.4:LRA=8,apad', '-shortest', '-ar', '48000',
        '-c:a', 'aac', '-b:a', '160k', '-movflags', '+faststart', str(output)], check=True)
