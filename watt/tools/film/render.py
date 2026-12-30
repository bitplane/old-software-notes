"""Cut the film from the take's pictures and the voice lines.   render.py plan | video
The pointer is drawn moving between the logged positions, with the program's own cursor shapes, 30 pictures a second.
'clip' events are the program's running linkage, played back at the speed it ran."""
import os, sys, json, math, wave, glob, subprocess, array, bisect
from PIL import Image, ImageDraw

W = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TAKE = W + '/take/t'
FPS, OW, OH, SW, SH = 30, 1920, 1080, 1024, 576
lines = [l.rstrip('\n').split('\t') for l in open(W + '/film/script.tsv') if l.strip()]

def vlen(i):
    w = wave.open(W + '/voice/%s.wav' % i)
    return w.getnframes() / w.getframerate()

groups, cur, state, pos = {}, None, None, (640, 420)
for path in sorted(glob.glob(TAKE + '/part*.json')):
    for e in json.load(open(path)):
        if e['t'] == 'line':
            cur = e['id']
            groups[cur] = {'ev': [], 'state': state, 'pos': pos}
            continue
        if e['t'] == 'state':
            state = (e['img'], e['cur'], e.get('quiet', 0))
            if e.get('quiet'):
                continue
        elif e['t'] == 'move':
            pos = (e['x'], e['y'])
        if cur:
            groups[cur]['ev'].append(e)

def natural(e, p):
    if e['t'] == 'move':
        d = math.dist(p, (e['x'], e['y']))
        if e.get('fast'):
            return 0.3
        return 0.0 if d < 2 else 0.28 + 0.62 * min(d / 800, 1) ** .7
    return {'click': 0.2, 'state': 0.05, 'key': 0.15, 'pause': e.get('s', 0)}.get(e['t'], 0.0)

def timeline():
    states, moves, clicks, zooms, starts, jumps = [], [], [], [], {}, []
    T, p = 0.0, (640, 420)
    for n_line, (lid, text) in enumerate(lines):
        V = vlen(lid)
        starts[lid] = T
        g = groups[lid]
        ev = g['ev']
        if g['state'] and not g['state'][2]:
            states.append((T, ('still', g['state'][0], g['state'][1])))
        if math.dist(p, g['pos']) > 2:           # the take was made in another order than the film
            jumps.append((T, g['pos']))
            p = g['pos']
        q, total, n = p, 0.0, 0
        for e in ev:
            total += natural(e, q)
            if e['t'] == 'move':
                q = (e['x'], e['y'])
                n += 0 if e.get('fast') else 1
        anchored = any(e['t'] == 'at' for e in ev)
        spare = max(0.0, V - total - 0.2)
        gap = min(spare / (n + 1), 0.4 if anchored else 1.5)
        t = T + 0.1
        clips = []
        for e in ev:
            d = natural(e, p)
            k = e['t']
            if k == 'at':
                t = max(t, T + e['f'] * V)
                continue
            if k == 'move':
                if not e.get('fast'):
                    t += gap
                moves.append((t, t + d, p, (e['x'], e['y'])))
                p = (e['x'], e['y'])
            elif k == 'click':
                clicks.append((t + 0.1, p))
            elif k == 'state':
                states.append((t, ('still', e['img'], e['cur'])))
            elif k == 'clip':
                clips.append((len(states), t, e))
                states.append(None)
            elif k == 'zoom':
                zooms.append((t, (e['x'], e['y'], e['w']), e['dur']))
            t += d
        T = max(t + 0.15, T + V + (1.6 if lid == 'L01' else 0.35))
        if n_line == len(lines) - 1:
            T += 4.0
        for i, t0, e in clips:
            speed = e['dur'] / max(T - t0, 0.1) if e['fit'] else 1.0
            states[i] = (t0, ('clip', e['frames'], e['dur'], speed, e['cur'], e.get('pp')))
    return states, moves, clicks, zooms, starts, jumps, T

def ease(u):
    u = min(1.0, max(0.0, u))
    return u * u * (3 - 2 * u)

def video():
    states, moves, clicks, zooms, starts, jumps, END = timeline()
    imgs, curs = {}, {}
    def img(n):
        if n not in imgs:
            if len(imgs) > 150:
                imgs.clear()
            imgs[n] = Image.open(TAKE + '/' + n).convert('RGB')
        return imgs[n]
    def curimg(n, s):
        k = (n, round(s, 1))
        if k not in curs:
            im = Image.open(TAKE + '/' + n)
            hx, hy = [int(v) for v in n[:-4].split('-')[2:]]
            curs[k] = (im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS), hx * s, hy * s)
        return curs[k]
    enc = subprocess.Popen(['nice', '-n', '10', 'ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24',
                            '-s', '%dx%d' % (OW, OH), '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-threads', '4',
                            '-preset', 'medium', '-crf', '18', '-pix_fmt', 'yuv420p', W + '/film/video.mp4'],
                           stdin=subprocess.PIPE)
    states.sort(key=lambda s: s[0])
    zooms.sort(key=lambda s: s[0])
    si = mi = zi = ji = 0
    cam_from = cam_to = (0.0, 0.0, 1024.0)
    zt, zd = 0.0, 0.0
    def cam(t):
        u = 1.0 if zd <= 0 else ease((t - zt) / zd)
        c = tuple(a + (b - a) * u for a, b in zip(cam_from, cam_to))
        held = max(0.0, t - zt - zd)
        k = 0.04 * (1 - math.cos(held * math.pi / 6.0)) / 2
        return (c[0] + c[2] * k / 2, c[1] + c[2] * 9 / 32 * k, c[2] * (1 - k))
    pos = (640.0, 420.0)
    last_key, last = None, None
    N = int(END * FPS)
    for f in range(N):
        t = f / FPS
        while si + 1 < len(states) and states[si + 1][0] <= t:
            si += 1
        while zi < len(zooms) and zooms[zi][0] <= t:
            c = cam(zooms[zi][0])
            cam_from, cam_to, zt, zd = c, tuple(float(v) for v in zooms[zi][1]), zooms[zi][0], zooms[zi][2]
            zi += 1
        while ji < len(jumps) and jumps[ji][0] <= t:
            pos = jumps[ji][1]; ji += 1
        while mi < len(moves) and moves[mi][1] <= t:
            pos = moves[mi][3]; mi += 1
        p = pos
        if mi < len(moves) and moves[mi][0] <= t:
            a, b, p0, p1 = moves[mi]
            u = ease((t - a) / (b - a))
            bow = math.sin(math.pi * u) * 0.04
            p = (p0[0] + (p1[0] - p0[0]) * u - (p1[1] - p0[1]) * bow, p0[1] + (p1[1] - p0[1]) * u + (p1[0] - p0[0]) * bow)
        t0, src = states[si]
        if src[0] == 'still':
            name, cname = src[1], src[2]
        else:
            frames, dur, speed, cname = src[1], src[2], src[3], src[4]
            u = ((t - t0) * speed) % dur
            if src[5] and len(frames) > 2:      # the lever pulled and pushed back: the program's pictures there and back
                a, L, hold = frames[1][0], frames[-1][0] - frames[1][0], 0.5
                half = L + 2 * hold
                v = (t - t0) % (2 * half)
                if v > half:
                    v = 2 * half - v
                u = 0.0 if v < hold else min(v - hold, L) + a
            name = frames[max(0, bisect.bisect_right([fr[0] for fr in frames], u) - 1)][1]
        x, y, w = cam(t)
        h = w * 9 / 16
        x, y = min(max(x, 0), SW - w), min(max(y, 0), SH - h)
        s = OW / w
        rip = None
        for ct, cp in clicks:
            if 0 <= t - ct < 0.35:
                rip = ((t - ct) / 0.35, cp)
        key = (name, cname, round(x, 2), round(y, 2), round(w, 2), round(p[0] * s), round(p[1] * s),
               None if rip is None else (round(rip[0], 2), rip[1]))
        if key != last_key:
            out = img(name).resize((OW, OH), Image.BICUBIC, box=(x, y, x + w, y + h))
            if rip:
                u, cp = rip
                lay = Image.new('RGBA', (160, 160), (0, 0, 0, 0))
                r = 14 + 46 * u
                ImageDraw.Draw(lay).ellipse((80 - r, 80 - r, 80 + r, 80 + r), outline=(235, 120, 0, int(230 * (1 - u))), width=6)
                out.paste(lay, (round((cp[0] - x) * s) - 80, round((cp[1] - y) * s) - 80), lay)
            c, hx, hy = curimg(cname, min(max(s, 2.0), 2.6))
            out.paste(c, (round((p[0] - x) * s - hx), round((p[1] - y) * s - hy)), c)
            last, last_key = out.tobytes(), key
        enc.stdin.write(last)
    enc.stdin.close()
    enc.wait()
    rate = track = None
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
                    '-c:v', 'copy', '-af', 'loudnorm=I=-15.5:TP=-3:LRA=11', '-ar', '48000', '-ac', '2', '-c:a', 'aac',
                    '-b:a', '160k', '-movflags', '+faststart', '-shortest', W + '/film/watt.mp4'], check=True)
    json.dump(starts, open(W + '/film/starts.json', 'w'))
    print('frames', N, 'seconds', N / FPS)

if sys.argv[1] == 'plan':
    *_, starts, jumps, END = timeline()
    ids = [l for l, _ in lines]
    for i, l in enumerate(ids):
        d = (starts[ids[i + 1]] if i + 1 < len(ids) else END) - starts[l]
        print(l, '%.1f/%.1f' % (vlen(l), d), end='; ')
    print('total %.0f s' % END)
else:
    video()
