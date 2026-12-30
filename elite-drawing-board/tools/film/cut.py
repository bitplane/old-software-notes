"""cut.py [plan|render OUT.mp4 [FROM TO]] - make the film from the stills, the logged pointer positions and the spoken lines.
plan prints how long the words and the work of every line take. Needs script.json, cam.json, take/, voice/."""
import json, math, os, subprocess, sys, wave
import numpy as np
from PIL import Image
W = os.path.dirname(os.path.dirname(os.path.realpath(__file__))); T = os.path.dirname(os.path.realpath(__file__))
TAKE = os.environ.get('TAKE', f'{W}/take'); FPS = 30
S = json.load(open(f'{T}/script.json'))            # [[cue, text, gap after], ...]
CAM = json.load(open(f'{T}/cam.json'))             # {cue: [[seconds or -1 = as before, x, y, width], ...]} x,y = middle
ev = json.load(open(f'{TAKE}/events.json'))
def wavlen(c):
    with wave.open(f'{W}/voice/{c}.wav') as w: return w.getnframes() / w.getframerate()
groups = {}; cur = None
for e in ev:
    if e['t'] == 'cue': cur = e['name']; groups[cur] = []
    elif cur: groups[cur].append(e)
def dist(a, b): return math.hypot(a[0] - b[0], a[1] - b[1])
def build(evs, p):
    """-> list of [kind, seconds, data]; kinds: move (from,to), hold, screen"""
    out = []; i = 0; drag = None
    for e in evs:
        t = e['t']
        if t == 'move':
            d = dist(p, e['to']); 
            if d > 1: out.append(['move', min(1.15, .4 + d / 1100), (p, e['to'])])
            p = e['to']
        elif t == 'dragto':
            d = dist(p, e['to']); drag = e.get('n', 14)
            total = max(1.0, min(2.0, .5 + e.get('len', 300) / 400))
            out.append(['lin', total / drag, (p, e['to'])]); p = e['to']
        elif t == 'click': out.append(['hold', .12 * e['n'], None])
        elif t == 'down': out.append(['hold', .18, None])
        elif t == 'up': out.append(['hold', .15, None])
        elif t == 'char': out.append(['hold', .13, None])
        elif t == 'key': out.append(['hold', .25, None])
        elif t == 'pause': out.append(['hold', e['s'], None])
        elif t == 'screen': out.append(['screen', 0, e])
    return out, p
def plan():
    p = [640, 400]; T0 = 0.6; tl = []; rows = []
    for cue, text, gap in S:
        acts, p = build(groups.get(cue, []), p); L = wavlen(cue)
        A = sum(a[1] for a in acts)
        clicks = [i for i, a in enumerate(acts) if a[0] == 'screen' and i and acts[i - 1][0] == 'hold' ]
        speed = 1.0; room = L + gap * .5
        if A > room: speed = min(1.35, A / room)
        slack = max(0, L * .92 - A / speed)
        nmove = sum(a[0] == 'move' for a in acts) or 1
        extra = min(slack / nmove, 2.2)
        rows.append((cue, round(T0, 1), round(L, 1), round(A / speed, 1), round(speed, 2), round(slack - extra * nmove, 1)))
        t = T0; first = True
        for k, s, d in acts:
            if k == 'move':
                t += extra * (.35 if first else 1); first = False
            tl.append((t, t + s / speed, k, d)); t += s / speed
        end = max(T0 + L + gap, t + min(gap, .35))
        rows[-1] += (round(end - T0 - L, 1),)
        tl.append((T0, None, 'cue', cue)); T0 = end
    return tl, rows, T0
def smooth(f): return f * f * (3 - 2 * f)
def render(out, a=0, b=None):
    tl, rows, total = plan(); total += 1.0; b = min(b or total, total)
    starts = {d: t for t, _, k, d in tl if k == 'cue'}
    keys = [(0, 640, 360, 1280)]
    for cue, _, _ in S:
        for off, x, y, w in CAM.get(cue, []): keys.append((starts[cue] + off, x, y, w))
    keys.sort()
    moves = sorted([x for x in tl if x[2] in ('move', 'lin')], key=lambda x: x[0]); screens = sorted([x for x in tl if x[2] == 'screen'], key=lambda x: x[0])
    n = int(total * FPS)
    audio = np.zeros(int((total + .2) * 22050), np.float32)
    for cue, _, _ in S:
        with wave.open(f'{W}/voice/{cue}.wav') as w: x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32)
        i = int(starts[cue] * 22050); audio[i:i + len(x)] += x
    part = audio[int(a * 22050):int(b * 22050)]
    with wave.open(f'{W}/voice/all.wav', 'wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(22050); w.writeframes(np.clip(part, -32767, 32767).astype(np.int16).tobytes())
    af = 'loudnorm=I=-16.5:TP=-2:LRA=7'
    r = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', f'{W}/voice/all.wav', '-af', af + ':print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr
    j = json.loads(r[r.rindex('{'):r.rindex('}') + 1])
    af += f":measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true"
    ff = subprocess.Popen(['nice', '-n', '10', 'ffmpeg', '-hide_banner', '-loglevel', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '1920x1080', '-r', '30', '-i', '-',
        '-i', f'{W}/voice/all.wav', '-vf', 'scale=out_color_matrix=bt709:out_range=tv,format=yuv420p', '-af', af, '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '17', '-threads', '4',
        '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-c:a', 'aac', '-b:a', '160k', '-ar', '48000', '-movflags', '+faststart', '-shortest', out], stdin=subprocess.PIPE)
    imgs = {}; curs = {}; bg = (None, None); mi = si = 0; pos = (640, 400); scr = screens[0]
    for f in range(n):
        t = f / FPS
        while si < len(screens) and screens[si][0] <= t: scr = screens[si]; si += 1
        while mi < len(moves) and moves[mi][1] <= t: pos = moves[mi][3][1]; mi += 1
        if t < a or t >= b: continue
        p = pos
        if mi < len(moves) and moves[mi][0] <= t:
            s, e, k, (p0, p1) = moves[mi]; q = (t - s) / (e - s); q = q if k == 'lin' else smooth(q)
            p = (p0[0] + (p1[0] - p0[0]) * q, p0[1] + (p1[1] - p0[1]) * q)
        ki = max(i for i, k in enumerate(keys) if k[0] <= t); c = keys[ki][1:]
        if ki:
            q = min(1, (t - keys[ki][0]) / 1.1); q = smooth(q); o = keys[ki - 1][1:]
            c = tuple(o[i] + (c[i] - o[i]) * q for i in range(3))
        cur = max((v, k) for k, v in starts.items() if v <= t)[1] if t >= min(starts.values()) else 'open1'
        cw = min(1280, c[2]) * (.97 + .03 * math.cos(2 * math.pi * t / 11) if cur[:-1] in ('open', 'end') or cur in ('lay2', 'tit1', 'duct1', 'duct8') else 1); ch = cw * 9 / 16; x0 = min(max(0, c[0] - cw / 2), 1280 - cw); y0 = min(max(0, c[1] - ch / 2), 720 - ch)
        d = scr[3]; key = (d['img'], round(x0, 3), round(y0, 3), round(cw, 3))
        if bg[0] != key:
            if d['img'] not in imgs:
                if len(imgs) > 6: imgs.clear()
                imgs[d['img']] = Image.open(f"{TAKE}/{d['img']:04}.png").convert('RGB')
            bg = (key, imgs[d['img']].resize((1920, 1080), Image.LANCZOS if cw < 1279 else Image.BICUBIC, box=(x0, y0, x0 + cw, y0 + ch)))
        im = bg[1].copy(); z = 1920 / cw
        ck = (d['cur'], round(z, 2))
        if ck not in curs:
            ci = Image.open(f"{TAKE}/cur{d['cur']}.png").convert('RGBA'); zz = z * 1.25
            curs[ck] = (ci.resize((max(1, round(ci.width * zz)), max(1, round(ci.height * zz))), Image.BICUBIC), zz)
        ci, zz = curs[ck]; hx, hy = d['hot']
        im.paste(ci, (round((p[0] - x0) * z - hx * zz), round((p[1] - y0) * z - hy * zz)), ci)
        ff.stdin.write(im.tobytes())
    ff.stdin.close(); ff.wait(); print('done', out, round(b - a, 2))
if __name__ == '__main__':
    if sys.argv[1] == 'plan':
        tl, rows, total = plan(); print('cue start words work speed idle after')
        for r in rows: print(*r)
        print('total', total)
    else: render(sys.argv[2], *map(float, sys.argv[3:5]))
