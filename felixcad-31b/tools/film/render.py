"""Cut the film from the logged stills: pointer, click rings, camera moves, narration."""
import json, os, subprocess, wave, array, sys
from PIL import Image, ImageChops, ImageDraw

W = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
T = W + '/take2'
D = json.load(open(T + '/events.json'))
ev, beats = D['events'], D['beats']
FPS = 30
MOVE = 20                                   # frames for a camera move

# Lay out the film line by line: every line is at least as long as its speech; extra time goes into the holds.
extra = json.load(open(W + '/tools/extra.json')) if os.path.exists(W + '/tools/extra.json') else {}
def seconds(name):
    with wave.open('%s/voice/%s.wav' % (W, name)) as w:
        return w.getnframes() / w.getframerate()

frames = []                                 # one (still, pointer, ring, camera target) per picture
starts = []                                 # (voice file, picture number)
WHOLE = (0, 0, 1280, 720)
for b in beats:
    bid = b['id']
    part = [dict(e) for e in ev[b['start']:b['end']]]
    at = len(frames)
    starts.append((bid, at))
    need = int((seconds(bid) + 0.3) * FPS)
    if bid in ('b01', 'b02'):               # the finished drawing, flat and then in three dimensions
        if bid == 'b01':
            first = int(need * 0.6)
            frames += [('final', None, 0, WHOLE)] * first + [('three', None, 0, WHOLE)] * (need - first)
        else:
            frames += [('final', None, 0, WHOLE)] * need
        continue
    for name, after in extra.get(bid, []):  # a further line, a number of seconds after the line starts
        starts.append((name, at + int(after * FPS)))
        need = max(need, int((after + seconds(name) + 0.3) * FPS))
    if bid == 'b03':                        # back to the whole window once the dialog is gone
        for e in part[-3:]:
            e['cam'] = list(WHOLE)
    if bid in ('b10', 'b11', 'b12'):        # keep the whole circle in view while its numbers are typed
        for e in part:
            if e['cam'][2] == 768:
                e['cam'] = [40, 36, 1150, 646.875]
    if bid == 'b35':                        # close on the lettering box while it is open
        for e in part:
            if min(Image.open('%s/f/%05d.png' % (T, e['f'])).convert('RGB').getpixel((500, 300))) > 200:
                e['cam'] = [160, 90, 960, 540]
    if bid in ('b25', 'b36'):               # command line close up, with the whole drawing beside it
        for e in part:
            if e['cam'][0] == 0 and e['cam'][2] in (640, 768):
                e['cam'] = list(WHOLE)
    have = sum(e['n'] for e in part)
    if need > have:
        holds = [e for e in part if e['hold']] or [part[-1]]
        for i, e in enumerate(holds):
            e['n'] += (need - have) // len(holds) + (1 if i < (need - have) % len(holds) else 0)
    for e in part:
        for i in range(e['n']):
            ring = i + 1 if e['ring'] and i < 8 else 0
            frames.append((e['f'], tuple(e['p']), ring, tuple(e['cam'])))
    if bid == 'b03':
        cut_at = at
frames += [('final', None, 0, WHOLE)] * (FPS * 4)     # end on the finished drawing

# the clean stills: only the drawing, on black, with room for a slow push in
for name in ('final', 'three'):
    pad = Image.new('RGB', (1280, 720))
    pad.paste(Image.open('%s/%s.png' % (T, name)).convert('RGB').crop((89, 119, 1150, 717)), (109, 61))
    pad.save('%s/%s_pad.png' % (T, name))

cache = {}
def still(i):
    if i not in cache:
        if len(cache) > 40:
            cache.clear()
        path = '%s/%s_pad.png' % (T, i) if isinstance(i, str) else '%s/f/%05d.png' % (T, i)
        cache[i] = Image.open(path).convert('RGB')
    return cache[i]

ARROW = [(0, 0), (0, 17), (4, 13), (7, 20), (10, 19), (7, 12), (12, 12)]
def picture(f, p, ring, cam):
    im = still(f).copy()
    d = ImageDraw.Draw(im)
    if p:
        if ring:
            r = 4 + ring * 2
            d.ellipse([p[0] - r, p[1] - r, p[0] + r, p[1] + r], outline=(255, 150, 0), width=2)
        d.polygon([(p[0] + x, p[1] + y) for x, y in ARROW], fill=(255, 255, 255), outline=(0, 0, 0))
    x, y, w, h = cam
    return im.resize((1920, 1080), Image.BICUBIC, box=(x, y, x + w, y + h))

def mix(a, b, t):
    t = t * t * (3 - 2 * t)
    return tuple(a[i] + (b[i] - a[i]) * t for i in range(4))

looks = {}
def looks_same(a, b):
    """True if two stills differ by no more than a blinking text cursor."""
    if a == b:
        return True
    if (a, b) not in looks:
        box = ImageChops.difference(still(a), still(b)).getbbox()
        looks[a, b] = box is None or (box[2] - box[0] <= 4 and box[3] - box[1] <= 20)
    return looks[a, b]

def cameras():
    cur = src = dst = frames[0][3]
    k = MOVE
    prev, same, z, way = None, 0, 1.0, 1
    for n, fr in enumerate(frames):
        clean = isinstance(fr[0], str)
        switched = prev is not None and clean != isinstance(prev[0], str)
        if fr[3] != dst or switched:
            src, dst, k = cur, fr[3], 0
            if n == cut_at or switched:
                src, k = dst, MOVE          # hard cut to and from the stills
        if switched or (clean and prev and fr[0] != prev[0]):
            z, way = 1.0, 1
        k = min(k + 1, MOVE)
        cur = mix(src, dst, k / MOVE)
        same = same + 1 if prev and fr[1] == prev[1] and looks_same(prev[0], fr[0]) else 0
        prev = fr
        if clean:                           # a slow push in on the finished drawing
            z = min(z + 0.0006, 1.15)
        elif same > 40:                     # nothing has happened for a while: creep in, then out again
            z += 0.0005 * way
            if z >= 1.07:
                way = -1
            if z <= 1.0:
                way = 1
        else:
            z, way = max(z - 0.0012, 1.0), 1
        x, y, w, h = cur
        nw, nh = w / z, h / z
        yield (x + (w - nw) * (0.5 if clean else 0.7), y + (h - nh) * 0.5, nw, nh)

# narration track
RATE = None
track = None
for name, at in starts:
    with wave.open('%s/voice/%s.wav' % (W, name)) as w:
        if track is None:
            RATE, CH = w.getframerate(), w.getnchannels()
            track = array.array('h', bytes(2 * CH * int(RATE * (len(frames) / FPS + 1))))
        a = array.array('h', w.readframes(w.getnframes()))
    off = int(at / FPS * RATE) * CH
    track[off:off + len(a)] = a
track = track[:int(RATE * len(frames) / FPS) * CH]
with wave.open(W + '/narration.wav', 'wb') as w:
    w.setnchannels(CH); w.setsampwidth(2); w.setframerate(RATE); w.writeframes(track.tobytes())

p = subprocess.Popen(['nice', '-n', '10', 'ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '1920x1080', '-r', '30', '-i', '-',
    '-i', W + '/narration.wav', '-af', 'loudnorm=I=-15.6:TP=-2.5:LRA=11,volume=0.9dB,alimiter=limit=0.68:level=false:attack=3:release=60', '-ar', '48000',
    '-c:v', 'libx264', '-threads', '4', '-preset', 'medium', '-crf', '18', '-pix_fmt', 'yuv420p',
    '-c:a', 'aac', '-b:a', '160k', '-shortest', '-movflags', '+faststart', W + '/felixcad-31b.mp4'], stdin=subprocess.PIPE)
prev = data = None
for fr, cam in zip(frames, cameras()):
    key = (fr[0], fr[1], fr[2], cam)
    if key != prev:
        data = picture(fr[0], fr[1], fr[2], cam).tobytes()
        prev = key
    p.stdin.write(data)
p.stdin.close()
assert p.wait() == 0
json.dump({'frames': len(frames), 'starts': starts}, open(W + '/cut.json', 'w'))
print('frames', len(frames), 'seconds', len(frames) / FPS)
end = {}
for name, at in sorted(starts, key=lambda s: s[1]):
    if end and at - end['t'] > 4 * FPS:
        print('quiet %.1f s after %s' % ((at - end['t']) / FPS, end['n']))
    end = {'t': at + int(seconds(name) * FPS), 'n': name}
