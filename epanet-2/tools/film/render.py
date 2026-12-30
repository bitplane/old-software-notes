"""Cut the film from the take's stills and the voice lines.  render.py plan | video | sheet-free
Pointer paths are drawn from the logged positions, with the program's own cursor shapes, at 30 pictures a second."""
import os, sys, json, math, wave, subprocess, array
from PIL import Image, ImageDraw, ImageFont

W = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TAKE = W + '/take'
FPS, OW, OH, SW, SH = 30, 1920, 1080, 1024, 576
lines = [l.rstrip('\n').split('\t') for l in open(W + '/film/script.tsv')]

def vlen(i):
    w = wave.open(W + '/voice/%s.wav' % i)
    return w.getnframes() / w.getframerate()

log = []
for part in ('part1', 'part2'):
    p = TAKE + '/%s.json' % part
    if os.path.exists(p):
        log += json.load(open(p))

# group events by line; remember the picture and pointer in force when each line starts
groups, marks, cur = {}, {}, None
state, pos = None, (520, 330)
for e in log:
    if e['t'] == 'line':
        cur = e['id']
        groups[cur] = {'ev': [], 'state': state, 'pos': pos}
        continue
    if e['t'] == 'state':
        state = (e['img'], e['cur'])
        if groups and groups[cur]['state'] is None:
            groups[cur]['state'] = state
    elif e['t'] == 'move':
        pos = (e['x'], e['y'])
    elif e['t'] == 'mark':
        marks[e['name']] = state
    if e['t'] == 'zoom':                      # reframed after looking at the cut
        v = (e['x'], e['y'], e['w'])
        if cur == 'L04' and v == (0, 0, 640): e['w'] = 790
        if v == (500, 280, 500): e['x'], e['y'], e['w'] = 390, 235, 600
        if cur == 'L19' and v == (80, 190, 560): e['x'], e['y'], e['w'] = 60, 205, 620
    if cur:
        groups[cur]['ev'].append(e)

# lines that are shown over finished pictures (no live action), with their camera moves (fraction of line, x, y, w)
STILLS = {
    'L01': ('after', [(0, 0, 0, 1024), (.45, 40, 50, 930)]),
    'L02': ('seven', [(0, 0, 0, 1024), (.45, 290, 140, 700)]),
    'L03': ('seven', [(0, 40, 60, 900)]),
    'L41': ('after', [(0, 30, 45, 940), (.45, 0, 0, 1024)]),
}

def natural(e, p):
    if e['t'] == 'move':
        d = math.dist(p, (e['x'], e['y']))
        return 0.0 if d < 2 else 0.28 + 0.62 * min(d / 800, 1) ** .7
    return {'click': 0.2, 'state': 0.06, 'key': 0.12, 'pause': e.get('s', 0)}.get(e['t'], 0.11 * e.get('n', 0))

def timeline():
    states, moves, clicks, zooms, splits, starts = [], [], [], [], [], {}
    T = 0.0
    p = (520, 330)
    for lid, text in lines:
        V = vlen(lid)
        starts[lid] = T
        g = groups.get(lid, {'ev': [], 'state': None, 'pos': p})
        if lid in STILLS:
            name, cams = STILLS[lid]
            states.append((T, marks[name], False))
            for k, (f, x, y, w) in enumerate(cams):
                zooms.append((T + f * V, (x, y, w), 0.0 if k == 0 else 1.6))
            T += V + 0.35
            continue
        if lid == 'L39':
            splits.append((T, T + V + 0.9))
            T += V + 0.9
            continue
        if g['state']:
            states.append((T, g['state'], True))
        ev = g['ev']
        # spare time: what the voice needs beyond the hand's own pace, spread over the pauses before moves
        q, total, n = p, 0.0, 0
        for e in ev:
            total += natural(e, q)
            if e['t'] == 'move':
                q = (e['x'], e['y']); n += 1
        anchored = any(e['t'] == 'at' for e in ev)
        spare = max(0.0, V - total - 0.2)
        gap = min(spare / (n + 1), 0.45 if anchored else 1.6)
        t = T + 0.1
        for e in ev:
            d = natural(e, p)
            k = e['t']
            if k == 'at':
                t = max(t, T + e['f'] * V)
                continue
            if k == 'move':
                t += gap
                moves.append((t, t + d, p, (e['x'], e['y'])))
                p = (e['x'], e['y'])
            elif k == 'click':
                clicks.append((t + 0.1, p))
            elif k == 'state':
                states.append((t, (e['img'], e['cur']), True))
            elif k == 'zoom':
                zooms.append((t, (e['x'], e['y'], e['w']), e['dur']))
            t += d
        T = max(t + 0.15, T + V + 0.3)
    T += 2.0
    return states, moves, clicks, zooms, splits, starts, T

def ease(u):
    u = min(1.0, max(0.0, u))
    return u * u * (3 - 2 * u)

def clamp(x, y, w):
    h = w * 9 / 16
    return (min(max(x, 0), SW - w), min(max(y, 0), SH - h), w, h)

def video():
    states, moves, clicks, zooms, splits, starts, END = timeline()
    imgs, curs = {}, {}
    def img(n):
        if n not in imgs:
            imgs[n] = Image.open(TAKE + '/' + n).convert('RGB')
        return imgs[n]
    def curimg(n, s):
        k = (n, round(s, 1))
        if k not in curs:
            im = Image.open(TAKE + '/' + n)
            hx, hy = [int(v) for v in n[:-4].split('-')[2:]]
            curs[k] = (im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS), hx * s, hy * s)
        return curs[k]
    font = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 40)
    def split_frame():
        out = Image.new('RGB', (OW, OH), (28, 30, 34))
        d = ImageDraw.Draw(out)
        for k, (name, label) in enumerate((('graph1', 'BEFORE: 2 inch main'), ('graph2', 'AFTER: 3 inch main'))):
            c = img(marks[name][0]).crop((91, 163, 944, 493) if name == 'graph1' else (121, 190, 974, 520))
            c = c.resize((1355, 524), Image.LANCZOS)
            out.paste(c, (520, 8 + k * 540))
            d.text((34, 250 + k * 540), label.split(':')[0], font=font, fill=(255, 255, 255))
            d.text((34, 305 + k * 540), label.split(': ')[1], font=font, fill=(190, 200, 210))
        return out
    enc = subprocess.Popen(['nice', '-n', '10', 'ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24',
                            '-s', '%dx%d' % (OW, OH), '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-threads', '4',
                            '-preset', 'medium', '-crf', '18', '-pix_fmt', 'yuv420p', W + '/film/video.mp4'],
                           stdin=subprocess.PIPE)
    states.sort(key=lambda s: s[0])
    zooms.sort(key=lambda s: s[0])
    si = mi = zi = 0
    cam_from = cam_to = (0.0, 0.0, 1024.0); zt, zd = 0.0, 0.0
    def cam(t):
        u = 1.0 if zd <= 0 else ease((t - zt) / zd)
        c = tuple(a + (b - a) * u for a, b in zip(cam_from, cam_to))
        held = max(0.0, t - zt - zd)
        k = 0.045 * (1 - math.cos(min(held, 40.0) * math.pi / 6.0)) / 2     # in over 6 s, back out over 6 s
        return (c[0] + c[2] * k / 2, c[1] + c[2] * 9 / 32 * k, c[2] * (1 - k))
    pos = (520.0, 330.0)
    last_key, last = None, None
    split_img = None
    N = int(END * FPS)
    for f in range(N):
        t = f / FPS
        while si + 1 < len(states) and states[si + 1][0] <= t:
            si += 1
        while zi < len(zooms) and zooms[zi][0] <= t:
            c = cam(zooms[zi][0])
            cam_from, cam_to, zt, zd = c, tuple(float(v) for v in zooms[zi][1]), zooms[zi][0], zooms[zi][2]
            zi += 1
        while mi < len(moves) and moves[mi][1] <= t:
            pos = moves[mi][3]; mi += 1
        p = pos
        if mi < len(moves) and moves[mi][0] <= t:
            a, b, p0, p1 = moves[mi]
            u = ease((t - a) / (b - a))
            bow = math.sin(math.pi * u) * 0.04
            p = (p0[0] + (p1[0] - p0[0]) * u - (p1[1] - p0[1]) * bow, p0[1] + (p1[1] - p0[1]) * u + (p1[0] - p0[0]) * bow)
        if any(a <= t < b for a, b in splits):
            split_img = split_frame() if split_img is None else split_img
            a, b = [sp for sp in splits if sp[0] <= t < sp[1]][0]
            k = 0.05 * (t - a) / (b - a)
            enc.stdin.write(split_img.resize((OW, OH), Image.BICUBIC, box=(OW * k / 2, OH * k / 2, OW * (1 - k / 2), OH * (1 - k / 2))).tobytes())
            last_key = None
            continue
        _, (name, cname), show = states[si]
        x, y, w, h = clamp(*cam(t))
        s = OW / w
        rip = None
        for ct, cp in clicks:
            if 0 <= t - ct < 0.35:
                rip = ((t - ct) / 0.35, cp)
        key = (name, cname, show, round(x, 2), round(y, 2), round(w, 2), round(p[0] * s), round(p[1] * s),
               None if rip is None else (round(rip[0], 2), rip[1]))
        if key != last_key:
            out = img(name).resize((OW, OH), Image.BICUBIC, box=(x, y, x + w, y + h))
            if rip:
                u, cp = rip
                lay = Image.new('RGBA', (160, 160), (0, 0, 0, 0))
                r = 14 + 46 * u
                ImageDraw.Draw(lay).ellipse((80 - r, 80 - r, 80 + r, 80 + r), outline=(235, 120, 0, int(230 * (1 - u))), width=6)
                out.paste(lay, (round((cp[0] - x) * s) - 80, round((cp[1] - y) * s) - 80), lay)
            if show:
                c, hx, hy = curimg(cname, min(max(s, 2.0), 2.6))
                out.paste(c, (round((p[0] - x) * s - hx), round((p[1] - y) * s - hy)), c)
            last, last_key = out.tobytes(), key
        enc.stdin.write(last)
    enc.stdin.close()
    enc.wait()
    # voice track laid at the line starts
    rate = None
    track = None
    for lid, _ in lines:
        w = wave.open(W + '/voice/%s.wav' % lid)
        if rate is None:
            rate, ch = w.getframerate(), w.getnchannels()
            track = array.array('h', bytes(2 * ch * int(END * rate)))
        assert w.getframerate() == rate and w.getnchannels() == ch and w.getsampwidth() == 2
        a = array.array('h', w.readframes(w.getnframes()))
        i = int((starts[lid] + 0.12) * rate) * ch
        track[i:i + len(a)] = a
    del track[int(N / FPS * rate) * ch:]
    o = wave.open(W + '/film/voice.wav', 'wb')
    o.setnchannels(ch); o.setsampwidth(2); o.setframerate(rate); o.writeframes(track.tobytes()); o.close()
    subprocess.run(['nice', '-n', '10', 'ffmpeg', '-v', 'error', '-y', '-i', W + '/film/video.mp4', '-i', W + '/film/voice.wav',
                    '-c:v', 'copy', '-af', 'loudnorm=I=-16.8:TP=-3:LRA=11', '-ar', '48000', '-ac', '2', '-c:a', 'aac',
                    '-b:a', '160k', '-movflags', '+faststart', '-shortest', W + '/film/epanet-2.mp4'], check=True)
    json.dump(starts, open(W + '/film/starts.json', 'w'))
    print('frames', N, 'seconds', N / FPS)

if sys.argv[1] == 'plan':
    states, moves, clicks, zooms, splits, starts, END = timeline()
    ids = [l for l, _ in lines]
    for i, l in enumerate(ids):
        d = (starts[ids[i + 1]] if i + 1 < len(ids) else END) - starts[l]
        print(l, '%.1f %.1f' % (vlen(l), d), end='; ')
    print('total %.0f s' % END)
else:
    video()
