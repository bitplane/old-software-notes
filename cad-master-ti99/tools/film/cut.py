#!/usr/bin/env python3
"""cut.py WORK OUT.mp4 [--preview]: joins the recorded pieces, moves the camera, shows the keys pressed, lays the voice under it.
The picture is MAME's own (280 x 216 at 60 a second, every second one used). WORK holds r1/ r2/ (logs, AVI) and voice/."""
import sys, os, subprocess, wave, array, bisect
from multiprocessing import Pool
from PIL import Image, ImageDraw, ImageFont
W, OUT = sys.argv[1], sys.argv[2]
ORDER = [('r2','p01',1), ('r1','p02',1), ('r1','p02c',1), ('r1','p06',0), ('r1','p09',0), ('r1b','p12',0), ('r1b','p14',0), ('r2','p16a',1), ('r2','p16b',1)]
FONT = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 40)
EXTRA = {'p06': [('06b', 5.6, '06d')]}   # piece: after this line began, seconds, line to add in the edit
SKIP = {'p12': ('13a', '13b')}     # from this line to that one is left out (the floor line did not draw)
SW, SH, X = 280, 216, 6
FAST = 2.0          # silent stretches of drawing run at this speed, after LEAD and before TAIL seconds of the voice
LEAD, TAIL = 0.7, 0.35

def pieces():
    logs = {}
    for r in ('r1', 'r1b', 'r2'):
        cur = None
        if not os.path.exists(f'{W}/{r}/log.tsv'): continue
        for l in open(f'{W}/{r}/log.tsv'):
            f = l.rstrip('\n').split('\t')
            if len(f) > 2 and f[1] == 'REC': cur = logs.setdefault(f[2], []); continue
            if cur is None: continue
            cur.append((int(f[0]), f[1:]))
            if f[1] == 'STOP': cur = None
    return logs

def wavlen(k):
    w = wave.open(f'{W}/voice/{k}.wav'); return w.getnframes() / w.getframerate()

def plan():
    """for every film picture: (piece, avi frame, camera, keys); and the voice starts in seconds"""
    logs = pieces(); shots = []; says = []; starts = []
    cam = (140, 108, 384.0)
    for run, name, _ in ORDER:
        ev = logs[name]; end = max(f for f, e in ev)
        talk = [(f / 60, f / 60 + wavlen(e[1]), e[1]) for f, e in ev if e[0] == 'SAY']
        talk = sorted(talk + [(a + d, a + d + wavlen(n), n) for k, d, n in EXTRA.get(name, []) for a, b, i in talk if i == k])
        skip = None
        if name in SKIP:
            at = {k: a for a, b, k in talk}; skip = (at[SKIP[name][0]] - .1, at[SKIP[name][1]] - .25); talk = [x for x in talk if x[2] != SKIP[name][0]]
        cams = [(f / 60, float(e[1]), float(e[2]), float(e[3]), float(e[4])) for f, e in ev if e[0] == 'CAM']
        keys = []; open_ = {}
        for f, e in ev:
            if e[0] == 'down': open_[e[1]] = f / 60
            elif e[0] == 'up' and e[1] in open_:
                a = open_.pop(e[1]); keys.append((a, max(f / 60, a + .3), e[1]))
            elif e[0] == 'tap': keys.append((f / 60, f / 60 + .22, e[1]))
        keys.sort()
        starts.append(len(shots)); t = 0.0; ci = 0; move = None; said = set()
        while t < end / 60 - 0.03:
            for a, b, k in talk:
                if k not in said and t >= a - 1e-6: says.append((len(shots) / 30, k)); said.add(k)
            while ci < len(cams) and cams[ci][0] <= t:
                c = cams[ci]; ci += 1
                if c[4] == 0: cam = c[1:4]; move = None
                else: move = (len(shots) / 30, c[4], cam, c[1:4])
            if skip and skip[0] <= t < skip[1]: t = skip[1]; continue
            now = len(shots) / 30
            if move:
                u = min(1, (now - move[0]) / move[1]); u = u * u * (3 - 2 * u)
                cam = tuple(a + (b - a) * u for a, b in zip(move[2], move[3]))
                if u >= 1: move = None
            k = [x for x in keys if x[0] <= t < x[1]]
            shots.append((run, name, int(round(t * 60)), tuple(round(v, 3) for v in cam), k[-1][2] if k else ''))
            quiet = all(t < a - TAIL * 1.0 or t > b + LEAD for a, b, _ in talk)
            nxt = min([a for a, b, _ in talk if a > t], default=end / 60 if name == 'p12' else None)
            quiet = quiet and nxt is not None and name not in ('p02',)
            gap = nxt - max([b for a, b, _ in talk if b < t], default=0) if quiet else 0
            t += (1.0 if not quiet else FAST if gap < 8 else 3.0) / 30
    return shots, says, starts

def base(raw):
    im = Image.frombytes('RGB', (SW, SH), raw)
    big = Image.new('RGB', (SW + 240, SH + 80), im.getpixel((0, 0))); big.paste(im, (120, 40)); return big

def caps(im, spec):
    d = ImageDraw.Draw(im); x, y = 56, 56
    for k in spec.split('+'):
        k = {'S': 'S'}.get(k, k); w = max(76, int(d.textlength(k, font=FONT)) + 44)
        d.rounded_rectangle((x, y + 6, x + w, y + 82), 12, fill=(24, 24, 28))
        d.rounded_rectangle((x, y, x + w, y + 74), 12, fill=(58, 58, 64), outline=(214, 214, 206), width=3)
        d.text((x + w / 2, y + 37), k, font=FONT, fill=(250, 250, 244), anchor='mm'); x += w + 14

def draw(raw, cam, key):
    b = base(raw); cx, cy, w = cam; h = w * 9 / 16
    x0, y0 = cx + 120 - w / 2, cy + 40 - h / 2
    a, c = max(0, int(x0)), max(0, int(y0)); e, f = min(b.width, int(x0 + w) + 2), min(b.height, int(y0 + h) + 2)
    p = b.crop((a, c, e, f)); p = p.resize((p.width * X, p.height * X), Image.NEAREST)
    bx = ((x0 - a) * X, (y0 - c) * X, min(p.width, (x0 - a + w) * X), min(p.height, (y0 - c + h) * X))
    im = p.resize((1920, 1080), Image.BILINEAR, box=bx)
    if key: caps(im, key)
    return im

def reader(run, name, i0):
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', f'{W}/{run}/{name}.avi', '-an', '-fps_mode', 'passthrough', '-pix_fmt', 'rgb24', '-f', 'rawvideo', '-'], stdout=subprocess.PIPE)
    n, raw = -1, None
    def get(i):
        nonlocal n, raw
        while n < i:
            r = p.stdout.read(SW * SH * 3)
            if len(r) < SW * SH * 3: break
            raw = r; n += 1
        return raw
    get.p = p; return get

def part(a):
    """one contiguous piece of film -> an mp4"""
    i, shots, prev = a
    out = f'{W}/cut/part{i}.mp4'
    enc = subprocess.Popen(['nice', '-n', '10', 'ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '1920x1080', '-r', '30', '-i', '-',
        '-c:v', 'libx264', '-threads', '1', '-preset', 'veryfast', '-crf', '17', '-pix_fmt', 'yuv420p', '-g', '150', out], stdin=subprocess.PIPE)
    fade = None
    if prev:
        g = reader(prev[0], prev[1], prev[2]); fade = draw(g(prev[2]), prev[3], ''); g.p.kill()
    get = reader(shots[0][0], shots[0][1], 0); last = None; data = None
    for n, (_, _, f, cam, key) in enumerate(shots):
        raw = get(f); tag = (raw, cam, key)
        if fade is not None and n < 14:
            data = Image.blend(fade, draw(raw, cam, key), (n + 1) / 15).tobytes(); last = None
        elif last != tag: data = draw(raw, cam, key).tobytes(); last = tag
        enc.stdin.write(data)
    enc.stdin.close(); enc.wait(); get.p.kill(); return out

if __name__ == '__main__':
    os.makedirs(f'{W}/cut', exist_ok=True)
    shots, says, starts = plan(); starts.append(len(shots))
    print('length', len(shots) / 30)
    for (r, n, d), a in zip(ORDER, starts): print(f'{a/30:7.1f} {n}')
    for a, b in zip(says, says[1:] + [(len(shots) / 30, '')]):
        print(f'{a[0]:7.2f} {a[1]} speaks {wavlen(a[1]):5.2f} then silent {b[0]-a[0]-wavlen(a[1]):5.2f}')
    if '--plan' in sys.argv: sys.exit()
    rate = 22050; mix = array.array('h', bytes(2 * int(len(shots) / 30 * rate)))
    for t, k in says:
        w = wave.open(f'{W}/voice/{k}.wav'); assert (w.getframerate(), w.getnchannels()) == (rate, 1)
        s = array.array('h', w.readframes(w.getnframes())); a = int(t * rate); mix[a:a + len(s)] = s
    # the computer's own beeps while it starts (the program itself is silent), kept low under the voice
    b = subprocess.run(['ffmpeg', '-v', 'error', '-i', f'{W}/r1/p02.avi', '-vn', '-ac', '1', '-ar', str(rate), '-af', 'highpass=f=100,volume=0.10', '-f', 's16le', '-'], stdout=subprocess.PIPE).stdout
    b = array.array('h', b[:len(b) // 2 * 2]); a = int(starts[1] / 30 * rate)
    for i, v in enumerate(b[:(starts[2] - starts[1]) * rate // 30]): mix[a + i] = max(-32768, min(32767, mix[a + i] + v))
    o = wave.open(f'{W}/cut/voice.wav', 'wb'); o.setparams((1, 2, rate, 0, 'NONE', '')); o.writeframes(mix.tobytes()); o.close()
    jobs = [(i, shots[starts[i]:starts[i + 1]], shots[starts[i] - 1] if i and ORDER[i][2] else None) for i in range(len(ORDER))]
    if '--stills' in sys.argv:
        g = {}
        for j in map(int, sys.argv[sys.argv.index('--stills') + 1].split(',')):
            s = shots[j * 30 if j * 30 < len(shots) else -1]; r = reader(s[0], s[1], 0); draw(r(s[2]), s[3], s[4]).save(f'{W}/cut/still{j}.png'); r.p.kill()
        sys.exit()
    todo = [int(x) for x in sys.argv[sys.argv.index('--parts') + 1].split(',')] if '--parts' in sys.argv else range(len(jobs))
    with Pool(4) as p: p.map(part, [jobs[i] for i in todo], 1)
    files = [f'{W}/cut/part{i}.mp4' for i in range(len(jobs))]
    open(f'{W}/cut/list.txt', 'w').write(''.join(f"file '{f}'\n" for f in files))
    subprocess.run(['nice', '-n', '10', 'ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', f'{W}/cut/list.txt', '-i', f'{W}/cut/voice.wav',
        '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-af', 'loudnorm=I=-16.7:TP=-1.5:LRA=11', '-ar', '48000', '-c:a', 'aac', '-b:a', '128k',
        '-map_metadata', '-1', '-movflags', '+faststart', OUT], check=True)
