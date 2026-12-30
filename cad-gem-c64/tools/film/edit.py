"""edit.py OUT.mp4 (from the work folder): the emulated-time scenes in raw/em, paced to the spoken lines in em/voice."""
import array, json, struct, subprocess, sys, wave, zlib
import numpy as np
from PIL import Image, ImageDraw

out = sys.argv[1]
PAL = np.array(json.load(open('raw/em/pal.json'))[:16], np.uint8)
FPS, CAP = 30, 24
FULL, MENU = (0, 8, 384, 224), (24, 12, 264, 147)
CLOSE = (20, 24, 364, 217.5)
TIGHT = (14, 16, 370, 216.25)
HOLD = {'02': 0.3, '22': 0.6, '27': 0.3}

def load_voice(i):
    with wave.open('em/voice/%s.wav' % i) as w:
        return w.getframerate(), array.array('h', w.readframes(w.getnframes()))
def pad(a):
    return np.pad(a, ((0, 0), (8, 8)), mode='edge')

spin = np.load('raw/em/spin.npy')
arrows = json.load(open('raw/em/arrows.json'))
for k in range(len(spin)):              # no arrow over the turning tote
    x, y = arrows[k][0] - 24, arrows[k][1] - 50
    if y > 8:
        spin[k][16 + y - 1:16 + y + 22, 24 + max(x - 1, 0):24 + x + 14] = spin[k][16 + 150, 26]
turn = [pad(f).tobytes() for f in spin]

# cue -> pictures [bytes, frames, still?, rings, view]
cues, order = {}, []
for scene in ['title', 'create', 'points', 'join', 'edit', 'save', 'view']:
    ev = json.load(open('raw/em/%s.json' % scene))
    frames = []
    with open('raw/em/%s.raw' % scene, 'rb') as f:
        while (h := f.read(4)):
            a = np.frombuffer(zlib.decompress(f.read(struct.unpack('<I', h)[0])), np.uint8).reshape(232, 368)
            frames.append(pad(a).tobytes())
    rings, view, cur, n = [], FULL, None, 0
    if scene == 'title':            # while it loads, the program writes over its own title screen: hold the clean one
        frames = [b if b[100 * 384 + 18] != frames[0][100 * 384 + 18] else frames[0] for b in frames]
    ev.sort(key=lambda e: e[0])
    for i, b in enumerate(frames):
        while n < len(ev) and ev[n][0] <= i:
            _, kind, value = ev[n]; n += 1
            if kind == 'cue':
                cur = value; cues[cur] = []; order.append(cur)
            elif kind == 'ring':
                rings = rings + [tuple(value)]
            elif kind == 'rings':
                rings = []
            elif kind == 'view':
                view = MENU if value in ('menu', 'box') else FULL
        if cur is None:
            continue
        r = tuple(rings) if scene == 'points' else ()
        c = cues[cur]
        if c and c[-1][0] == b and c[-1][2] == r and c[-1][3] == view:
            c[-1][1] += 1
        else:
            c.append([b, 1, r, view])

plan, start, total = [], {}, 0          # plan: (picture, rings, view)
def add(cue, pics):
    global total
    start[cue] = total; plan.extend(pics); total += len(pics)
def need(cue):
    rate, data = load_voice(cue)
    return int(round((len(data) / rate + 0.75 + HOLD.get(cue, 0)) * FPS))
# the opening: the finished tote, turned by the program, ten degrees a picture
add('00', [(turn[(k // 4) % len(turn)], (), FULL) for k in range(max(need('00'), 2 * 4 * len(turn)))])
for cue in order:
    runs = cues[cue]
    still = [r[1] >= 6 for r in runs]
    count = [min(r[1], CAP) if s else r[1] for r, s in zip(runs, still)]
    short = need(cue) - sum(count)
    if short > 0:
        where = [i for i, s in enumerate(still) if s] or [len(runs) - 1]
        if cue == '04':               # linger before the press, not on the empty box while the program loads
            where = where[:1]
        elif cue == '05' and len(where) > 1:
            where = where[1:]
        for j, i in enumerate(where):
            count[i] += short * (j + 1) // len(where) - short * j // len(where)
    pics = []
    for (b, _, r, v), k in zip(runs, count):
        pics += [(b, r, v)] * k
    add(cue, pics)
    print(cue, 'voice %.1f  film %.1f' % (len(load_voice(cue)[1]) / load_voice(cue)[0], len(pics) / FPS))

last = plan[-1]                        # the last line: a moment on the last view, then round it goes again
add('30', [last] * 45 + [(turn[(k // 4) % len(turn)], (), FULL) for k in range(max(need('30') - 45, 2 * 4 * len(turn)))])
rate = load_voice('00')[0]
track = array.array('h', bytes(2 * int(rate * total / FPS)))
for cue, at in start.items():
    _, data = load_voice(cue)
    i = int((at / FPS + 0.2) * rate); data = data[:len(track) - i]; track[i:i + len(data)] = data
with wave.open('raw/em/voice.wav', 'wb') as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(rate); w.writeframes(track.tobytes())
json.dump({c: a / FPS for c, a in start.items()}, open('raw/em/cuetimes.json', 'w'))
err = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', 'raw/em/voice.wav', '-af', 'ebur128', '-f', 'null', '-'], stderr=subprocess.PIPE).stderr.decode()
gain = -15.6 - float(err.split('I:')[-1].split()[0])

def ease(a, b, t):
    t = min(1.0, max(0.0, t)); t = t * t * (3 - 2 * t)
    return tuple(x + (y - x) * t for x, y in zip(a, b))

enc = subprocess.Popen(['nice', '-n', '10', 'ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '1920x1080', '-r', '30', '-i', '-',
    '-i', 'raw/em/voice.wav', '-af', 'volume=%.2fdB,alimiter=limit=0.70:level=false,aresample=48000' % gain, '-ac', '2',
    '-c:v', 'libx264', '-preset', 'medium', '-crf', '17', '-pix_fmt', 'yuv420p', '-threads', '4', '-c:a', 'aac', '-b:a', '160k',
    '-map_metadata', '-1', '-movflags', '+faststart', out], stdin=subprocess.PIPE)
box, src, dst, t0 = FULL, FULL, FULL, -99
order_all = list(start); prev = None
seen, born, key, pic = None, {}, None, None
for n, (b, rings, view) in enumerate(plan):
    if view != dst:
        src, dst, t0 = box, view, n
    box = ease(src, dst, (n - t0) / 20)
    # the camera drifts slowly in and out over each line, never so far that any of the screen is lost;
    # it goes right in on the title while the program is named
    at = max((a_, c) for c, a_ in start.items() if a_ <= n)
    k_ = order_all.index(at[1])
    end = start[order_all[k_ + 1]] if k_ + 1 < len(order_all) else total
    if at[1] == '01':
        box = ease(FULL, CLOSE, (n - at[0]) / (end - at[0]))
    elif view == FULL and at[1] not in ('00', '02'):
        t = (n - at[0]) / (end - at[0])
        t = t if k_ % 2 else 1 - t
        box = tuple(x + (y - x) * t for x, y in zip(FULL, TIGHT))
        if n - at[0] < 12 and prev is not None:
            box = ease(prev, box, (n - at[0]) / 12)
        else:
            prev_live = box
    if at[1] == '02' and b == plan[start['02']][0]:
        box = CLOSE                  # hold on the title until the menu comes
    if n + 1 == end:
        prev = box
    if rings != seen:
        for p in rings[len(seen or ()):]:
            born[p] = n
        seen = rings
    pulse = tuple((p, min(n - born.get(p, n), 24)) for p in rings)
    k = (b, box, pulse)
    if key is None or k != key:
        a = np.frombuffer(b, np.uint8).reshape(232, 384)
        im = Image.fromarray(PAL[a]).resize((1920, 1080), Image.NEAREST, box=box)
        if pulse:
            d = ImageDraw.Draw(im); sx = 1920 / (box[2] - box[0]); sy = 1080 / (box[3] - box[1])
            for (px, py), age in pulse:
                x, y = (32 + px + .5 - box[0]) * sx, (16 + py + .5 - box[1]) * sy
                r = 30 + max(0, 24 - age) * 2.2
                d.ellipse([x - r, y - r, x + r, y + r], outline=(255, 255, 90), width=6 if age < 24 else 4)
        pic, key = im.tobytes(), k
    enc.stdin.write(pic)
enc.stdin.close()
assert enc.wait() == 0
run = best = 0; where = 0
for i in range(1, len(plan)):
    run = run + 1 if plan[i][0] == plan[i - 1][0] else 0
    if run > best: best, where = run, (i - run) / FPS
print('longest unchanged screen %.1f s at %.1f' % (best / FPS, where))
print('seconds', total / FPS, 'gain', round(gain, 2))
