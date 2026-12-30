#!/usr/bin/env python3
"""edit.py TAKE VOICEDIR OUT.mp4 [--sheet]: cut the recorded screens to the narration.

TAKE holds f/FRAME.png (every changed screen, 50 frames a second of CPC time) and events.log.
Key presses are spread through each line of narration; loading and calculating are squeezed."""
import sys, os, glob, wave, bisect, subprocess, array, re
from functools import lru_cache
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import film

take, voicedir, out = sys.argv[1:4]
FPS, W, H = 30, 1920, 1080
SX, SY, SW, SH = 24, 40, 1400, 1000
frames = sorted(int(os.path.basename(p)[:-4]) for p in glob.glob(take + '/f/*.png'))
events = []
for line in open(take + '/events.log'):
    f, _, step = line.rstrip('\n').partition('\t')
    if step: events.append((int(f), step))
marks = [(f, s[2:]) for f, s in events if s.startswith('M ')]
span = {name: (f, marks[i + 1][0]) for i, (f, name) in enumerate(marks[:-1])}
KEYN = {'Return': 'ENTER', 'Esc': 'ESC', '↑': '↑', '↓': '↓', '←': '←', '→': '→'}

def state(f):                    # number of the screen showing at emulated frame f
    return frames[max(0, bisect.bisect_right(frames, f) - 1)]
def changes(a, b):
    return frames[bisect.bisect_right(frames, a):bisect.bisect_left(frames, b)]

def keys_of(a, b):               # [(emulated frame, keycap)] for a cue
    res = []
    for i, (f, s) in enumerate(events):
        if not (a <= f < b): continue
        if s.startswith('K '): res.append((f, KEYN[s[2:]]))
        elif s.startswith('T '):
            end = events[i + 1][0]
            ch = changes(f, end)
            text = s[2:]
            for n, c in enumerate(text):
                res.append((ch[n] - 1 if n < len(ch) else f + n * 8, 'SPACE' if c == ' ' else c))
    return res

def wavlen(n):
    p = os.path.join(voicedir, n + '.wav')
    if not os.path.exists(p): return 0.0
    w = wave.open(p); return w.getnframes() / w.getframerate()

# ---- timing: for every cue a list of (seconds into film, emulated frame) points
pts, cues, voice, T, vend = [], [], [], 0.0, 0.0
for c in film.CUES:
    n = c['name']; a, b = span[n]; L = wavlen(n)
    start = T
    if L:
        vs = max(start + 0.15, vend + 0.3); voice.append((vs, n)); vend = vs + L
    need = max(vend - start + 0.25, 0)
    keys = keys_of(a, b)
    p, keyt = [], []
    if c['mode'] == 'keys':
        beats = []                                  # per key: (frame, screens that answer it, squeezed length)
        for i, (kf, label) in enumerate(keys):
            nxt = keys[i + 1][0] if i + 1 < len(keys) else b
            ch = changes(kf, nxt)
            last = ch[-1] if ch else kf + 2
            emu = (last - kf) / 50
            dur = min(emu, 0.45) if emu < 6 else 1.6
            beats.append((kf, label, last, max(dur, 0.04), nxt))
        n_k = len(beats)
        lead = c.get('lead', 0.6)
        redraw = sum(x[3] for x in beats)
        hold = 0.3
        if n_k:
            hold = (max(need, 1.2) - lead - redraw - 0.3) / n_k
            hold = min(1.3, max(0.2 if n_k > 6 else 0.35, hold))
        hold = c.get('hold', hold)
        D = max(need, lead + redraw + hold * n_k + 0.4 - (hold - c['last'] if 'last' in c else 0), 1.0)
        t = start
        p.append((t, a))
        if beats: p.append((t + 0.5, beats[0][0] - 1))     # loading is squeezed: show what the key is pressed on
        t += lead
        for kf, label, last, dur, nxt in beats:
            p.append((t, kf)); keyt.append((t, label))
            p.append((t + dur, last + 0.5))
            t += dur + (c['last'] if 'last' in c and kf == beats[-1][0] else hold)
            p.append((t - 0.001, min(nxt - 1, last + 2)))
        p.append((start + D, b - 1))
    elif c['mode'] == 'run':
        ch = changes(a, b)
        last = (ch[-1] if ch else a) + 1
        emu = (last - a) / 50
        tail = c.get('tail', 1.2)
        D = max(need, min(emu, c.get('max', 5.0)) + tail + 0.1, 3.0)
        first = ch[0] if ch else a
        p = [(start, a), (start + 0.3, first), (start + D - tail, last), (start + D, min(b - 1, last + 30))]
    else:                                           # real time, for the moving picture
        D = max(need + 0.8, 6.0)
        p = [(start, a), (start + D, a + D * 50)]
    pts += p
    cues.append(dict(c, t0=start, t1=start + D, keys=keyt, a=a, b=b))
    T = start + D
TOTAL = T
print('length', round(TOTAL, 1))
for c in cues: print('  %6.1f %-8s %4.1f' % (c['t0'], c['name'], c['t1'] - c['t0']))
ptt = [x[0] for x in pts]
def emu_at(t):
    i = bisect.bisect_right(ptt, t) - 1
    i = max(0, min(i, len(pts) - 2))
    (t0, f0), (t1, f1) = pts[i], pts[i + 1]
    if t1 <= t0: return f1
    return f0 + (f1 - f0) * min(1, max(0, (t - t0) / (t1 - t0)))

# ---- drawing
F = '/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf'
font = lambda s, b=False: ImageFont.truetype(F % ('-Bold' if b else ''), s)
BG, INK, DIM, ACC = (14, 20, 22), (236, 232, 218), (140, 156, 152), (232, 190, 92)

@lru_cache(maxsize=64)
def screen(n, box):
    im = Image.open('%s/f/%06d.png' % (take, n)).convert('RGB')
    x, y, w, h = box
    big = im.resize((w * 4, h * 8), Image.NEAREST, box=(x, y, x + w, y + h)) if False else \
        im.resize((int(round(w * 4)), int(round(h * 8))), Image.NEAREST, box=(x, y, x + w, y + h))
    return big.resize((SW, SH), Image.LANCZOS)

def wrap(d, text, f, width):
    lines, cur = [], ''
    for word in text.split():
        t = (cur + ' ' + word).strip()
        if d.textlength(t, font=f) > width and cur: lines.append(cur); cur = word
        else: cur = t
    return lines + [cur]

@lru_cache(maxsize=8)
def panel(ci, nkeys, hot):
    c = cues[ci]
    im = Image.new('RGB', (W, H), BG); d = ImageDraw.Draw(im)
    x, width = 1452, 440
    d.rectangle((SX - 2, SY - 2, SX + SW + 1, SY + SH + 1), outline=(70, 90, 88), width=2)
    d.text((x, 44), '3D Studio', font=font(58, True), fill=INK)
    d.text((x, 118), 'Cobra Soft  ·  Amstrad CPC', font=font(27), fill=DIM)
    d.text((x, 154), '1987', font=font(27), fill=DIM)
    d.line((x, 204, x + width, 204), fill=(60, 78, 76), width=2)
    y = 232
    for l in wrap(d, c['head'], font(40, True), width): d.text((x, y), l, font=font(40, True), fill=ACC); y += 52
    y += 12
    for l in wrap(d, c['note'], font(29), width): d.text((x, y), l, font=font(29), fill=INK); y += 40
    if c['keys']:
        d.text((x, 516), 'KEYS', font=font(24, True), fill=DIM)
        shown = c['keys'][:nkeys]
        cx, cy, rows = x, 556, []
        for i, (_, lab) in enumerate(shown):
            w = max(56, int(d.textlength(lab, font=font(28, True))) + 30)
            if cx + w > x + width: cx, cy = x, cy + 66
            rows.append((cx, cy, w, lab, i)); cx += w + 9
        drop = max(0, (rows[-1][1] - 754)) if rows else 0
        for kx, ky, w, lab, i in rows:
            ky -= drop
            if ky < 556: continue
            on = hot and i == len(shown) - 1
            d.rounded_rectangle((kx, ky, kx + w, ky + 56), 9, fill=ACC if on else (42, 54, 56), outline=(120, 140, 136), width=2)
            d.text((kx + w / 2, ky + 28), lab, font=font(28, True), fill=BG if on else INK, anchor='mm')
    if c['t0'] > 1:
        d.line((x, 848, x + width, 848), fill=(60, 78, 76), width=2)
        d.text((x, 868), 'THE STAND, in inches', font=font(24, True), fill=DIM)
        for i, (k, v) in enumerate((('wide (x)', '20'), ('deep (y)', '24'), ('high (z)', '18'), ('each step', '9 up, 12 deep'))):
            d.text((x, 906 + i * 36), k, font=font(27), fill=DIM)
            d.text((x + 170, 906 + i * 36), v, font=font(27, True), fill=INK)
    return im

ct = [c['t0'] for c in cues]
def even(box):
    return tuple(round(v * 2) / 2 for v in box)
def crop_at(t):
    i = bisect.bisect_right(ct, t) - 1
    z = cues[i]['z']
    if i and t - ct[i] < 0.7:
        u = (t - ct[i]) / 0.7; u = u * u * (3 - 2 * u)
        a = drift(i - 1, cues[i - 1]['z'], cues[i - 1]['t1']); b = drift(i, z, t)
        return i, tuple(round(p + (q - p) * u, 2) for p, q in zip(a, b))
    return i, tuple(round(v, 2) for v in drift(i, z, t))

peek = state(span['draw'][1] - 1)
PEEKZ = film.DRAWN
def drift(i, z, t):               # a slow push in or out, so no picture stands still
    c = cues[i]; u = (t - c['t0']) / (c['t1'] - c['t0'])
    k = 1 + 0.05 * (u if i % 2 == 0 else 1 - u)
    x, y, w, h = z
    return (x + w * (1 - 1 / k) / 2, y + h * (1 - 1 / k) / 2, w / k, h / k)
def picture(t):
    i, z = crop_at(t)
    c = cues[i]
    n = state(emu_at(t))
    if c['name'] == 'boot' or (c['name'] == 'end' and t > (c['t0'] + c['t1']) / 2):
        n, z = peek, tuple(round(v, 2) for v in drift(i, PEEKZ, t))
    nk = sum(1 for k, _ in c['keys'] if k <= t)
    hot = bool(nk) and t - c['keys'][nk - 1][0] < 0.3
    mag = bool(c.get('mag') and nk and t - c['keys'][0][0] > 0.8)
    return i, n, z, nk, hot, mag

def render(key):
    i, n, z, nk, hot, mag = key
    im = panel(i, nk, hot).copy()
    im.paste(screen(n, z), (SX, SY))
    if mag:                       # the marker is a few dots: show it close up
        mx, my = cues[i]['mag']
        src = Image.open('%s/f/%06d.png' % (take, n)).convert('RGB').crop((mx - 22, my - 7, mx + 22, my + 9))
        inset = src.resize((440, 320), Image.NEAREST)
        d = ImageDraw.Draw(im)
        d.rectangle((1446, 660, 1900, 1045), fill=BG)
        d.text((1452, 668), 'THE MARK ON POINT J', font=font(24, True), fill=DIM)
        im.paste(inset, (1452, 712))
        d.rectangle((1450, 710, 1893, 1033), outline=ACC, width=3)
    return im

if '--sheet' in sys.argv:
    tiles = []
    for k in range(int(TOTAL // 5) + 1):
        t = min(k * 5 + 2.5, TOTAL - 0.1)
        tile = render(picture(t)).resize((384, 216), Image.LANCZOS)
        ImageDraw.Draw(tile).text((4, 2), '%d:%02d' % (t // 60, t % 60), font=font(14, True), fill=(255, 255, 0))
        tiles.append(tile)
    sheet = Image.new('RGB', (384 * 5, 216 * ((len(tiles) + 4) // 5)), 'white')
    for k, tile in enumerate(tiles): sheet.paste(tile, (k % 5 * 384 + 0, k // 5 * 216))
    sheet.save(out)
    sys.exit()

# ---- sound
RATE = wave.open(os.path.join(voicedir, voice[0][1] + '.wav')).getframerate()
mix = array.array('h', bytes(2 * int(TOTAL * RATE)))
for vs, n in voice:
    w = wave.open(os.path.join(voicedir, n + '.wav'))
    assert w.getframerate() == RATE and w.getnchannels() == 1
    data = array.array('h', w.readframes(w.getnframes()))
    o = int(vs * RATE); mix[o:o + len(data)] = data[:len(mix) - o]
wavpath = out + '.wav'
o = wave.open(wavpath, 'wb'); o.setnchannels(1); o.setsampwidth(2); o.setframerate(RATE); o.writeframes(mix.tobytes()); o.close()

# one gain for the whole track, to the loudness of the other films, with the peaks held down
r = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', wavpath, '-af', 'ebur128', '-f', 'null', '-'], capture_output=True, text=True)
gain = -15.1 - float(re.findall(r'I:\s+(-?[\d.]+) LUFS', r.stderr)[-1])
nframes = int(TOTAL * FPS)
ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '%dx%d' % (W, H), '-r', str(FPS),
    '-i', '-', '-i', wavpath, '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-pix_fmt', 'yuv420p', '-threads', '4',
    '-af', 'volume=%.2fdB,alimiter=limit=0.89:level=false' % gain, '-ar', '48000', '-ac', '2', '-c:a', 'aac', '-b:a', '160k', '-t', '%.3f' % (nframes / FPS),
    '-movflags', '+faststart', out], stdin=subprocess.PIPE)
last, raw = None, None
for k in range(nframes):
    key = picture(k / FPS)
    if key != last: last, raw = key, render(key).tobytes()
    ff.stdin.write(raw)
ff.stdin.close()
if ff.wait(): sys.exit('ffmpeg failed')
os.remove(wavpath)
