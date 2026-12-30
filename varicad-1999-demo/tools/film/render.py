"""Cut the film from the logged stills: pointer, click rings, camera moves, narration."""
import json, os, subprocess, wave, array
from PIL import Image, ImageChops, ImageDraw

W = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
T = W + '/take'
D = json.load(open(T + '/events.json'))
ev, beats = D['events'], D['beats']
FPS, MOVE = 30, 20
WHOLE = (0, 0, 1280, 720)


def seconds(name):
    with wave.open('%s/voice/%s.wav' % (W, name)) as w:
        return w.getnframes() / w.getframerate()

frames, starts = [], []
def final(n, still_name='iso'): frames.extend([('final_'+still_name, None, 0, WHOLE)] * n)
def speak(ids, at):
    for v in ids:
        starts.append((v, at)); at += int((seconds(v) + 0.35) * FPS)
    return at
for v in ('i1','i1b','i2','i3','i4'):
    starts.append((v, len(frames) + 6)); final(int((seconds(v) + 0.4) * FPS))
SEGS = [('a1','a1'),('a2','a2'),('a3','a3 a3b'),('a4','a4 a4b'),('a5','a5 a5b'),('a6','a6'),('a7','a7 a7b'),
        ('b1','b1'),('b2','b2 b2b'),('b3','b3 b3b'),('b4','b4'),('b5','b5 b5b'),('c1','c1'),('c2','c2 c2b'),('c3','c3 c3b'),('c4','c4'),('c5','c5 c5b'),
        ('d1','d1'),('d2','d2'),('d3','d3 d3b'),('d4 d5 d6','d4 d6b'),('d7 d8 d9','d5 d5b'),('d10','d6 d10b'),('e1','e1 e3 e3b')]
CAMS = {'a1': WHOLE, 'c1': (142,98,1000,562), 'c2': (142,98,1000,562), 'c3': (400,380,512,288), 'c4': (0,0,1067,600), 'd7': (0,0,1067,600)}
by = {b['id']: b for b in beats}
for ids, voices in SEGS:
    part = []
    for i in ids.split():
        p = [dict(e) for e in ev[by[i]['start']:by[i]['end']]]
        if i in CAMS:
            for e in p: e['cam'] = list(CAMS[i])
        part += p
    voices = voices.split()
    need = int(sum(seconds(v) + 0.35 for v in voices) * FPS) + 8
    speak(voices, len(frames) + 6)
    have = sum(e['n'] for e in part)
    if have > need + int(2.5 * FPS):
        holds = sum(e['n'] - 3 for e in part if e['n'] > 3)
        k = min(1.0, (have - need - int(2.5 * FPS)) / max(holds, 1))
        for e in part:
            if e['n'] > 3: e['n'] -= int((e['n'] - 3) * k)
    have = sum(e['n'] for e in part)
    if need > have:
        stops = [e for e in part if e['hold'] or e['n'] >= 8] or [part[-1]]
        for i, e in enumerate(stops):
            e['n'] += (need - have) // len(stops) + (1 if i < (need - have) % len(stops) else 0)
    for e in part:
        for i in range(e['n']):
            frames.append((e['f'], tuple(e['p']), i + 1 if e['ring'] and i < 8 else 0, tuple(e['cam'])))
    print(ids, 'voice %.1f picture %.1f' % (need / FPS, sum(e['n'] for e in part) / FPS))
starts.append(('z0', len(frames) + 8)); final(int((seconds('z0') + 0.5) * FPS))
starts.append(('z1', len(frames) + 8))
final(int((seconds('z1') + 2.5) * FPS))

iso = Image.open(W + '/sh/r_d10.png').convert('RGB').crop((79, 51, 1078, 613)).resize((1280, 720), Image.LANCZOS)
iso.save(T + '/final_iso_sheet.png')
# VariCAD leaves the sheet unpainted while it asks for the outline to spin: show the sheet as it was last painted (same view)
sheet = Image.open('%s/f/%05d.png' % (T, ev[by['a7']['end'] - 1]['f'])).convert('RGB').crop((2, 36, 1154, 628))
fixed = {}
for e in ev[by['b2']['start']:by['b2']['end']]:
    if e['f'] not in fixed:
        im = Image.open('%s/f/%05d.png' % (T, e['f'])).convert('RGB')
        fixed[e['f']] = im.crop((2, 36, 1154, 628)).getbbox() is None
        if fixed[e['f']]:
            im.paste(sheet, (2, 36)); im.save('%s/fix%05d_sheet.png' % (T, e['f']))
frames = [(('fix%05d' % f[0]) if fixed.get(f[0]) else f[0],) + f[1:] for f in frames]
print('repainted', sum(fixed.values()))

cache = {}
def still(i):
    if i not in cache:
        if len(cache) > 40:
            cache.clear()
        path = '%s/%s_sheet.png' % (T, i) if isinstance(i, str) else '%s/f/%05d.png' % (T, i)
        cache[i] = Image.open(path).convert('RGB')
    return cache[i]

ARROW = [(0, 0), (0, 17), (4, 13), (7, 20), (10, 19), (7, 12), (12, 12)]
def picture(f, p, ring, cam):
    im = still(f).copy()
    d = ImageDraw.Draw(im)
    if p:
        if ring:
            r = 4 + ring * 2
            d.ellipse([p[0] - r, p[1] - r, p[0] + r, p[1] + r], outline=(255, 140, 0), width=2)
        d.polygon([(p[0] + x, p[1] + y) for x, y in ARROW], fill=(255, 255, 255), outline=(0, 0, 0))
    x, y, w, h = cam
    return im.resize((1920, 1080), Image.LANCZOS, box=(x, y, x + w, y + h))

def mix(a, b, t):
    t = t * t * (3 - 2 * t)
    return tuple(a[i] + (b[i] - a[i]) * t for i in range(4))

looks = {}
def looks_same(a, b):
    if a == b:
        return True
    if (a, b) not in looks:
        box = ImageChops.difference(still(a), still(b)).getbbox()
        looks[a, b] = box is None or (box[2] - box[0] <= 4 and box[3] - box[1] <= 26)
    return looks[a, b]

def cameras():
    cur = src = dst = frames[0][3]
    k, prev, same, z, way = MOVE, None, 0, 1.0, 1
    for n, fr in enumerate(frames):
        clean = str(fr[0]).startswith('final')
        switched = prev is not None and clean != str(prev[0]).startswith('final')
        if fr[3] != dst or switched:
            src, dst, k = cur, fr[3], 0
            if switched:                    # hard cut to and from the clean drawing
                src, k = dst, MOVE
                z, way, same = 1.0, 1, 0
        k = min(k + 1, MOVE)
        cur = mix(src, dst, k / MOVE)
        same = same + 1 if prev and fr[1] == prev[1] and looks_same(prev[0], fr[0]) else 0
        prev = fr
        if clean:                           # a slow push in and out on the finished drawing
            z += 0.0003 * way
            if z >= 1.032: way = -1
            if z <= 1.0: way = 1
        elif same > 30:                     # nothing has happened for a while: creep in, then out again
            z += 0.0011 * way
            if z >= 1.08: way = -1
            if z <= 1.0: way = 1
        else:
            z, way = max(z - 0.003, 1.0), 1
        x, y, w, h = cur
        nw, nh = w / z, h / z
        yield (x + (w - nw) * (0.5 if clean else 0.15), y + (h - nh) * 0.5, nw, nh)

track = None
for name, at in starts:
    with wave.open('%s/voice/%s.wav' % (W, name)) as w:
        if track is None:
            RATE, CH = w.getframerate(), w.getnchannels()
            track = array.array('h', bytes(2 * CH * int(RATE * (len(frames) / FPS + 2))))
        a = array.array('h', w.readframes(w.getnframes()))
    off = int(at / FPS * RATE) * CH
    track[off:off + len(a)] = a
track = track[:int(RATE * len(frames) / FPS) * CH]
with wave.open(W + '/narration.wav', 'wb') as w:
    w.setnchannels(CH); w.setsampwidth(2); w.setframerate(RATE); w.writeframes(track.tobytes())

p = subprocess.Popen(['nice', '-n', '10', 'ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '1920x1080', '-r', '30', '-i', '-',
    '-i', W + '/narration.wav', '-af', 'loudnorm=I=-15.6:TP=-2.5:LRA=11,volume=0.9dB,alimiter=limit=0.68:level=false:attack=3:release=60', '-ar', '48000',
    '-c:v', 'libx264', '-threads', '4', '-preset', 'medium', '-crf', '18', '-pix_fmt', 'yuv420p',
    '-c:a', 'aac', '-b:a', '160k', '-shortest', '-movflags', '+faststart', W + '/varicad-1999-demo.mp4'], stdin=subprocess.PIPE)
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
