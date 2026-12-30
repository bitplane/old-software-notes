"""Cut the film from the logged stills: pointer, click rings, camera moves, narration."""
import json, os, subprocess, wave, array
from PIL import Image, ImageChops, ImageDraw

W = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
T = W + '/take'
D = json.load(open(T + '/events.json'))
ev, beats = D['events'], D['beats']
FPS, MOVE = 30, 20
WHOLE = (0, 0, 1280, 720)
DRAWING = (0, 0, 1120, 630)                 # the finished drawing on its own white sheet

def seconds(name):
    with wave.open('%s/voice/%s.wav' % (W, name)) as w:
        return w.getnframes() / w.getframerate()

frames, starts = [], []
def final(n): frames.extend([('final', None, 0, DRAWING)] * n)
for bid in ('b01', 'b02'):                  # open on the finished drawing
    starts.append((bid, len(frames))); final(int((seconds(bid) + 0.4) * FPS))
cut_at = len(frames)
for b in beats:
    bid = b['id']
    part = [dict(e) for e in ev[b['start']:b['end']]]
    starts.append((bid, len(frames) + 4))
    need = int((seconds(bid) + 0.45) * FPS)
    for e in part:                          # camera corrections after looking at the first cut
        c = tuple(e['cam'])
        if bid == 'b07b' and c[2] == 640: e['cam'] = [380, 170, 640, 360]
        if bid == 'b09' and c[2] == 384: e['cam'] = [475, 395, 384, 216]
        if bid.startswith('b19') and c[2] == 768: e['cam'] = [0, 0, 864, 486]
        if bid == 'b20' and c[2] == 640 and min(Image.open('%s/f/%05d.png' % (T, e['f'])).convert('RGB').getpixel((450, 300))) > 230:
            e['cam'] = list(WHOLE)
    have = sum(e['n'] for e in part)
    if have > need + 3 * FPS:               # busy stretch with little to say: shorten the holds
        holds = sum(e['n'] - 3 for e in part if e['n'] > 3)
        k = min(1.0, (have - need - 3 * FPS) / max(holds, 1))
        for e in part:
            if e['n'] > 3:
                e['n'] -= int((e['n'] - 3) * k)
        have = sum(e['n'] for e in part)
    if need > have:                         # the line is longer than the work: stretch the pauses
        stops = [e for e in part if e['hold']] or [part[-1]]
        for i, e in enumerate(stops):
            e['n'] += (need - have) // len(stops) + (1 if i < (need - have) % len(stops) else 0)
    for e in part:
        for i in range(e['n']):
            frames.append((e['f'], tuple(e['p']), i + 1 if e['ring'] and i < 8 else 0, tuple(e['cam'])))
    print(bid, 'voice %.1f picture %.1f' % (seconds(bid), sum(e['n'] for e in part) / FPS))
starts.append(('b21', len(frames) + 6))
final(int((seconds('b21') + 3.0) * FPS))

# camera moves added after watching: (from second, to second, view), where small work alone looked like a still picture
for a, b, c in ((68.0, 71.2, (60, 72, 860, 484)), (108.6, 111.8, (330, 330, 640, 360)), (111.8, 113.6, (0, 72, 1152, 648)),
                (180.2, 183.2, (230, 270, 800, 450))):
    for i in range(int(a * FPS), int(b * FPS)):
        frames[i] = frames[i][:3] + (c,)

sheet = Image.new('RGB', (1280, 720), (255, 255, 255))     # the drawing area with a margin above
sheet.paste(Image.open(T + '/final.png').convert('RGB').crop((72, 99, 1119, 689)), (36, 20))
sheet.save(T + '/final_sheet.png')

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
        clean = fr[0] == 'final'
        switched = prev is not None and clean != (prev[0] == 'final')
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
    '-c:a', 'aac', '-b:a', '160k', '-shortest', '-movflags', '+faststart', W + '/qcad-1.mp4'], stdin=subprocess.PIPE)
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
