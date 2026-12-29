#!/usr/bin/env python3
"""Cut the film from the stills and the pointer log (scenes.json), timed to the narration.
edit.py WORK OUT.mp4 [--sheet]   (the ad strip in each still is replaced by one message, WORK/banner.png)"""
import json, math, os, subprocess, sys, wave, re
from PIL import Image, ImageDraw, ImageChops
W, OUT = sys.argv[1], sys.argv[2]
FPS, LEAD, TAIL, RATE, LUFS = 30, 0.45, 0.55, 22050, -16.6
S = json.load(open(W + '/scenes.json'))
ORDER = ['01'] + [f'{i:02d}' for i in range(2, 27)]
S['25'] = S.get('25', []) + S.pop('25b', [])
ONLY = os.environ.get('ONLY')
if ONLY: ORDER = [ONLY]

def voice(i):
    w = wave.open(f'{W}/voice/{i}.wav'); return w.getnframes() / w.getframerate(), w.readframes(w.getnframes())

BOX = (6, 138, 600, 155)
BG = None
ref = Image.open(W + '/banner.png').convert('RGB')
cache, lastgood = {}, [None]
def still(name):
    """load a still; freeze the scrolling ad on one message, wherever it isn't covered"""
    if name in cache: return cache[name]
    im = Image.open(f'{W}/stills/{name}').convert('RGB')
    if max(im.resize((32, 18)).convert('L').getdata()) < 30: im = None       # screen with no program on it
    elif im.getpixel((900, 146)) == ref.getpixel((590, 8)) or im.getpixel((700, 146)) == ref.getpixel((590, 8)):
        strip = im.crop(BOX); diff = ImageChops.difference(strip, ref).convert('L').point(lambda v: 255 if v else 0)
        wd = BOX[2] - BOX[0]
        same = [diff.crop((x, 0, x + 1, strip.height)).getbbox() is None for x in range(wd)]
        # find which message this still shows, then replace the parts of it that nothing covers
        best = None
        for v in VARIANTS:
            d = ImageChops.difference(strip, v).convert('L').point(lambda p: 255 if p else 0)
            eq = [d.crop((x, 0, x + 1, strip.height)).getbbox() is None for x in range(wd)]
            if best is None or sum(eq) > sum(best): best = eq
        if best:
            l = 0
            while l < wd and best[l]: l += 1
            r = wd
            while r > 0 and best[r - 1]: r -= 1
            if l: im.paste(ref.crop((0, 0, l, strip.height)), (BOX[0], BOX[1]))
            if r < wd and r >= l: im.paste(ref.crop((r, 0, wd, strip.height)), (BOX[0] + r, BOX[1]))
    cache[name] = im
    if len(cache) > 60: cache.pop(next(iter(cache)))
    return im

def variants():
    seen = {}
    for f in sorted(os.listdir(W + '/stills')):
        if not f.startswith('s'): continue
        im = Image.open(f'{W}/stills/{f}').convert('RGB')
        r, g, b = im.getpixel((500, 12)); r2, g2, b2 = im.getpixel((500, 121))
        if not (b > 200 and r < 100 and b2 > 200 and r2 < 100): continue
        st = im.crop(BOX)
        if any(st.getpixel((x, 0)) != st.getpixel((590, 0)) for x in range(0, 594, 2)): continue
        k = st.tobytes(); seen.setdefault(k, [0, st, f]); seen[k][0] += 1
    return [v[1] for v in seen.values() if v[0] >= 2]
VARIANTS = variants()

def smooth(f): f = min(1, max(0, f)); return f * f * (3 - 2 * f)

# ---- timeline: per scene lists of (time, value)
timeline = []; cam = (130, 180, 640) if ONLY == '17' else (0, 0, 960)
for sid in ORDER:
    L, pcm = voice(sid)
    stills, moves, cams, clicks = [], [], [], []
    t = 0.0
    if sid == '01':
        stills.append((0, 'hero.png')); cam = (0, 0, 960); cams.append((0.3, L, (95, 118, 750)))
        t = 0
    for e in S.get(sid, []):
        k = e['k']
        if k == 'still':
            stills.append((t, e['still']))
            if 'pos' in e and not moves: moves.append((t, 0, tuple(e['pos']), tuple(e['pos'])))
        elif k == 'at': t = max(t, LEAD + e['f'] * L)
        elif k == 'zoom': cams.append((t, e['dur'], tuple(e['rect'])))
        elif k == 'move':
            moves.append((t, e['dur'], tuple(e['a']), tuple(e['b'])))
            for f, n in e['frames']: stills.append((t + f * e['dur'], n))
            t += e['dur']
        elif k == 'click':
            if e['down']: stills.append((t + .08, e['down']))
            clicks.append((t + .08, tuple(e['p'])))
            if e['after']: stills.append((t + .3, e['after']))
            t += .5 if e['after'] else .25
        elif k == 'type':
            for n in e['stills']:
                t += 1 / e['cps']; stills.append((t, n))
            t += .2
        elif k == 'show':
            if e['still']: stills.append((t, e['still']))
            t += e['dur']
    dur = math.ceil(max(LEAD + L + TAIL, t + .35) * FPS) / FPS
    if sid == '26': dur += 2.0
    timeline.append((sid, dur, L, pcm, stills, moves, cams, clicks))

def ptr_at(moves, t, last):
    p = last
    for t0, d, a, b in moves:
        if t < t0: break
        f = smooth((t - t0) / d) if d else 1
        p = (a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f)
    return p

ARROW = [(0, 0), (0, 16), (3.6, 12.8), (6.2, 18.6), (9, 17.4), (6.5, 11.8), (11.4, 11.6)]
def draw_pointer(frame, x, y, k):
    ss = 3; n = int(24 * k)
    a = Image.new('RGBA', (n * ss, n * ss), (0, 0, 0, 0)); d = ImageDraw.Draw(a)
    pts = [((px + 1.5) * k * ss, (py + 1.5) * k * ss) for px, py in ARROW]
    d.polygon(pts, fill=(255, 255, 255, 255)); d.line(pts + [pts[0]], fill=(0, 0, 0, 255), width=max(2, int(1.1 * k * ss)), joint='curve')
    a = a.resize((n, n), Image.LANCZOS)
    frame.paste(a, (round(x - 1.5 * k), round(y - 1.5 * k)), a)

enc = subprocess.Popen(['nice', '-n', '10', 'ffmpeg', '-hide_banner', '-loglevel', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24',
    '-s', '1920x1080', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-threads', '4', '-preset', 'fast', '-crf', '18', '-pix_fmt', 'yuv420p',
    W + (f'/video_{ONLY}.mp4' if ONLY else '/video.mp4')], stdin=subprocess.PIPE)
cam = (130, 180, 640) if ONLY == '17' else (0, 0, 960); bg_key = bg_im = None; ptr = None; shown = None; key_prev = None; buf = None; total = 0; marks = []
audio = bytearray()
for sid, dur, L, pcm, stills, moves, cams, clicks in timeline:
    marks.append((sid, total / FPS, dur))
    start_cam = cam; frames = round(dur * FPS)
    for i in range(frames):
        t = i / FPS
        for ts, n in stills:
            if ts <= t + 1e-6 and ts >= -1:
                pass
        cur = None
        for ts, n in stills:
            if ts <= t + 1e-6: cur = n
        if cur and still(cur) is not None: shown = cur
        c = start_cam
        for t0, d, r in cams:
            if t < t0: break
            f = smooth((t - t0) / d)
            c = tuple(c[j] + (r[j] - c[j]) * f for j in range(3))
        cam = c
        x, y, w = c; h = w * 9 / 16
        w = min(w, 960); h = w * 9 / 16; x = min(max(x, 0), 960 - w); y = min(max(y, 0), 540 - h)
        if sid != '01': ptr = ptr_at(moves, t, ptr)
        ring = None
        for tc, p in clicks:
            if 0 <= t - tc < .35: ring = (p, (t - tc) / .35)
        key = (shown, round(x, 2), round(y, 2), round(w, 2), None if (sid == '01' or ptr is None) else (round(ptr[0], 1), round(ptr[1], 1)), ring)
        if key != key_prev:
            s = 1920 / w
            bk = (shown, round(x, 2), round(y, 2), round(w, 2))
            if bk != bg_key:
                bg_im = still(shown).resize((1920, 1080), Image.BICUBIC, box=(x, y, x + w, y + h)); bg_key = bk
            fr = bg_im.copy()
            if ring:
                (px, py), f = ring; cx, cy = (px - x) * s, (py - y) * s; rr = (6 + 26 * f) * min(s, 3) / 2
                ov = Image.new('RGBA', fr.size, (0, 0, 0, 0))
                ImageDraw.Draw(ov).ellipse((cx - rr, cy - rr, cx + rr, cy + rr), outline=(230, 90, 0, int(230 * (1 - f))), width=5)
                fr.paste(ov, (0, 0), ov)
            if sid != '01' and ptr is not None:
                draw_pointer(fr, (ptr[0] - x) * s, (ptr[1] - y) * s, min(max(s, 2), 3.2))
            buf = fr.tobytes(); key_prev = key
        enc.stdin.write(buf); total += 1
    n = frames * RATE // FPS; lead = int(LEAD * RATE)
    seg = bytearray(2 * n); seg[2 * lead:2 * lead + len(pcm)] = pcm; audio += seg[:2 * n]
    print(sid, round(dur, 1), 'voice', round(L, 1), flush=True)
enc.stdin.close(); assert enc.wait() == 0
if ONLY: sys.exit()
with wave.open(W + '/narration.wav', 'wb') as o:
    o.setparams((1, 2, RATE, 0, 'NONE', '')); o.writeframes(bytes(audio))
def meter(p):
    e = subprocess.run(['ffmpeg', '-hide_banner', '-i', p, '-vn', '-af', 'ebur128', '-f', 'null', '-'], capture_output=True, text=True).stderr
    return float(re.findall(r'\bI:\s+([-\d.]+) LUFS', e)[-1])
gain = LUFS - meter(W + '/narration.wav')
subprocess.run(['ffmpeg', '-hide_banner', '-loglevel', 'error', '-y', '-i', W + '/video.mp4', '-i', W + '/narration.wav', '-map', '0:v', '-map', '1:a',
    '-c:v', 'copy', '-af', f'volume={gain:.2f}dB,alimiter=limit=0.84:level=0', '-c:a', 'aac', '-b:a', '128k', '-ar', '48000', '-movflags', '+faststart', OUT], check=True)
json.dump(marks, open(W + '/marks.json', 'w'))
print('total', total / FPS, 'loudness', meter(OUT))
