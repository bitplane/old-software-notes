#!/usr/bin/env python3
"""edit.py TAKE VOICEDIR OUT.mp4 [--sheet SHEET.png]: cut the recorded screens to the narration.

TAKE holds f/FRAME.png (every changed screen, 50 frames a second of CPC time), events.log and moves.log.
Waiting is squeezed, the cursor moves and the drawing run at the CPC's own speed (faster only if the line is short)."""
import sys, os, glob, wave, bisect, subprocess, array, re
from functools import lru_cache
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import film

take, voicedir, out = sys.argv[1:4]
FPS, W, H = 30, 1920, 1080
SX, SY, SW, SH = 24, 40, 1400, 1000
frames = sorted(int(os.path.basename(p)[:-4]) for p in glob.glob(take + '/f/*.png'))
events = [(int(f), s) for f, s in (l.rstrip('\n').split('\t', 1) for l in open(take + '/events.log') if '\t' in l)]
moves = []
for l in open(take + '/moves.log'):
    p = l.rstrip('\n').split(' ')
    moves.append((int(p[0]), int(p[1]), int(p[2]), p[3] if len(p) > 3 else ''))
mf = [m[0] for m in moves]
marks = [(f, s[2:]) for f, s in events if s.startswith('M ')]
span = {name: (f, marks[i + 1][0]) for i, (f, name) in enumerate(marks[:-1])}
def state(f): return frames[max(0, bisect.bisect_right(frames, f) - 1)]

def keys_of(a, b):               # [(emulated frame, keycap)] for a cue
    res = []
    for f, s in events:
        if not (a <= f < b): continue
        if s.startswith('K '): res.append((f, {'Return': 'ENTER', 'Esc': 'ESC', 'Space': 'SPACE', 'Copy': 'COPY'}[s[2:]]))
        elif s.startswith('T '):
            ch = frames[bisect.bisect_right(frames, f):bisect.bisect_left(frames, f + 30 + 12 * len(s))]
            for n, c in enumerate(s[2:]):
                res.append((ch[n] - 1 if n < len(ch) and len(s[2:]) > 1 else f + 1 + n * 4, c))
    return res

def wavlen(n):
    w = wave.open(os.path.join(voicedir, n + '.wav')); return w.getnframes() / w.getframerate()

# ---- timing: points (seconds into film, emulated frame)
pts, cues, voice, T, vend = [], [], [], 0.0, 0.0
for c in film.CUES:
    n = c['name']; a, b = span[n]; L = wavlen(n)
    vs = max(T + 0.2, vend + 0.35); voice.append((vs, n)); vend = vs + L
    need = vend - T + 0.1
    sig = sorted(set([a, b] + [x for x in frames if a < x < b] + [f for f, _ in events if a < f < b]
                     + [m[0] for m in moves if a < m[0] < b]))
    gaps = [(y - x) / 50 for x, y in zip(sig, sig[1:])]
    if c.get('run'):                         # a drawing building up: its own speed, faster if the line is shorter
        base = [min(g, 0.25) for g in gaps]
        k = min(1.0, max(0.4, (need - 1.0) / sum(base)))
        dur = [g * k for g in base]
        hold = max(need - sum(dur), 1.0)
    else:
        base = [min(g, 0.45) for g in gaps]
        slack = need - sum(base)
        dur = list(base)
        if slack > 0 and c['z'] == 'edit' and c['name'] != 'copy':      # between the points; motion stays as it was
            stretch = [g >= 0.1 for g in gaps]
            tot = sum(g for g, s in zip(base, stretch) if s)
            k = min(slack / tot, 4.0)
            dur = [g * (1 + k) if s else g for g, s in zip(base, stretch)]
        elif slack > 0 and c['name'] in ('shapes', 'copy', 'back'):     # wait before the last key, not after it
            last = [f for f, e in events if a <= f < b and e[:2] in ('K ', 'T ')][-1]
            dur[sig.index(last) - 1] += slack - 0.8
        hold = max(need - sum(dur), 0.15)
    t = T
    for x, d in zip(sig, dur):
        pts.append((t, x)); t += d
    pts.append((t, b - 1)); pts.append((t + hold - 0.001, b - 1))
    D = t - T + hold
    cues.append(dict(c, t0=T, t1=T + D, a=a, b=b, keys=keys_of(a, b)))
    T += D
TOTAL = T + 1.5
print('length', round(TOTAL, 1))
print(' '.join('%s %.0f+%.1f' % (c['name'], c['t0'], c['t1'] - c['t0']) for c in cues))
ptt = [x[0] for x in pts]
def emu_at(t):
    i = max(0, min(bisect.bisect_right(ptt, t) - 1, len(pts) - 2))
    (t0, f0), (t1, f1) = pts[i], pts[i + 1]
    if t1 <= t0: return f1
    return f0 + (f1 - f0) * min(1, max(0, (t - t0) / (t1 - t0)))
def time_of(f):                  # film time at which emulated frame f shows
    lo, hi = 0.0, TOTAL
    for _ in range(30):
        m = (lo + hi) / 2
        if emu_at(m) < f: lo = m
        else: hi = m
    return hi
for c in cues: c['keyt'] = [(time_of(f), k) for f, k in c['keys']]

# ---- views: crops of the 768x272 screen (x, y, w, h); shown 1400x1000, rows twice as high as wide
def view(cx, cy, w): h = w / 2.8; return (cx - w / 2, cy - h / 2, w, h)
EDIT = view(318, 136, 588)
VIEW = dict(fig=view(385, 145, 500), menu=view(414, 108, 560), shapes=view(378, 82, 420), wide=view(362, 135, 646),
            basic=view(392, 100, 690), again=view(370, 134, 660), list=view(280, 90, 470), text=view(414, 108, 560))
@lru_cache(maxsize=None)
def kind(n):
    im = Image.open('%s/f/%06d.png' % (take, n)).convert('RGB')
    if im.getpixel((222, 150)) == (255, 0, 0): return 'edit'
    title = im.crop((177, 50, 500, 62)).getcolors(10000)
    if any(col == (255, 0, 0) for _, col in title): return 'menu'
    return None
def view_of(c, n):
    k = kind(n)
    if k == 'edit': return EDIT if c['name'] != 'shapes' else VIEW['wide']
    if c['name'] == 'load':
        ret = [f for f, s in events if c['a'] <= f < c['b'] and s == 'K Return'][0]
        return VIEW['list'] if n < ret else VIEW['fig']
    if c['name'] in ('pic', 'back'): return VIEW['wide']
    if c['name'] == 'again': return VIEW['again']
    if k == 'menu': return VIEW['menu']
    return VIEW[c['z'] if c['z'] != 'edit' else 'fig']
ct = [c['t0'] for c in cues]
# the view at every output frame, eased over half a second whenever it changes
final = state(span['load'][1] - 1)
peek = state(span['draw'][1] - 1)
nframes = int(TOTAL * FPS)
raw_views, shots = [], []
for k in range(nframes):
    t = k / FPS
    i = bisect.bisect_right(ct, t) - 1
    c = cues[i]
    n = state(emu_at(t))
    if c['name'] == 'boot': n, v = peek, VIEW['fig']
    elif c['name'] == 'end': n, v = final, VIEW['fig']
    else: v = view_of(c, n)
    raw_views.append(v); shots.append((i, n))
views, cur, frm, to, t0 = [], raw_views[0], raw_views[0], raw_views[0], -99
for k, v in enumerate(raw_views):
    if v != to: frm, to, t0 = cur, v, k
    u = min(1, (k - t0) / (0.6 * FPS)); u = u * u * (3 - 2 * u)
    cur = tuple(a + (b - a) * u for a, b in zip(frm, to))
    views.append(cur)

# ---- drawing
F = '/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf'
font = lambda s, b=False: ImageFont.truetype(F % ('-Bold' if b else ''), s)
BG, INK, DIM, ACC = (14, 16, 30), (236, 232, 218), (150, 156, 172), (232, 190, 92)
PAPER = (0, 0, 96)

@lru_cache(maxsize=16)
def big(n):                       # the screen with its blue carried on round it, four times as wide, eight as high
    im = Image.open('%s/f/%06d.png' % (take, n)).convert('RGB')
    pad = Image.new('RGB', (968, 372), PAPER); pad.paste(im, (100, 50))
    return pad.resize((968 * 4, 372 * 8), Image.NEAREST)

def screen(n, v):
    x, y, w, h = v
    return big(n).resize((SW, SH), Image.LANCZOS, box=((x + 100) * 4, (y + 50) * 8, (x + 100 + w) * 4, (y + 50 + h) * 8))

def wrap(d, text, f, width):
    lines, cur = [], ''
    for word in text.split():
        t = (cur + ' ' + word).strip()
        if d.textlength(t, font=f) > width and cur: lines.append(cur); cur = word
        else: cur = t
    return lines + [cur]

def cap(d, box, label, on, size=28):
    d.rounded_rectangle(box, 9, fill=ACC if on else (36, 40, 62), outline=(122, 128, 156), width=2)
    d.text(((box[0] + box[2]) / 2, (box[1] + box[3]) / 2), label, font=font(size, True), fill=BG if on else INK, anchor='mm')

@lru_cache(maxsize=32)
def base(ci):
    c = cues[ci]
    im = Image.new('RGB', (W, H), BG); d = ImageDraw.Draw(im)
    x, width = 1452, 444
    d.rectangle((SX - 2, SY - 2, SX + SW + 1, SY + SH + 1), outline=(80, 86, 120), width=2)
    d.text((x, 44), '3D Mini-Painter', font=font(46, True), fill=INK)
    d.text((x, 108), 'Volker Nordhoff', font=font(27), fill=DIM)
    d.text((x, 144), 'Amstrad CPC  ·  1988', font=font(27), fill=DIM)
    d.line((x, 196, x + width, 196), fill=(64, 70, 100), width=2)
    y = 220
    for l in wrap(d, c['head'], font(36, True), width): d.text((x, y), l, font=font(36, True), fill=ACC); y += 46
    y += 10
    for l in wrap(d, c['note'], font(28), width): d.text((x, y), l, font=font(28), fill=INK); y += 38
    return im

@lru_cache(maxsize=4)
def lens(n, mx, my):
    im = Image.open('%s/f/%06d.png' % (take, n)).convert('RGB')
    return im.resize((440, 352), Image.NEAREST, box=(mx - 19, my - 8, mx + 21, my + 8))

def render(key):
    ci, n, v, nk, hot, held, cur = key
    c = cues[ci]
    im = base(ci).copy()
    im.paste(screen(n, v), (SX, SY))
    d = ImageDraw.Draw(im)
    x = 1452
    if cur:                        # in the editor: the keys held down and a close look at the cursor
        d.text((x, 440), 'KEYS', font=font(22, True), fill=DIM)
        for lab, bx, by in (('↑', 70, 0), ('←', 0, 66), ('↓', 70, 66), ('→', 140, 66)):
            cap(d, (x + bx, 474 + by, x + bx + 62, 474 + by + 58), lab, lab in held, 32)
        cap(d, (x + 232, 474, x + 440, 532), 'SPACE', hot == 'SPACE')
        cap(d, (x + 232, 540, x + 440, 598), 'COPY', hot == 'COPY')
        d.text((x, 634), 'THE CURSOR, CLOSE UP', font=font(22, True), fill=DIM)
        im.paste(lens(n, cur[0] + 64, 236 - cur[1] // 2), (x, 668))
        d.rectangle((x - 2, 666, x + 441, 1021), outline=ACC, width=3)
        px = SX + (cur[0] + 65 - v[0]) / v[2] * SW; py = SY + (236.5 - cur[1] // 2 - v[1]) / v[3] * SH
        d.ellipse((px - 24, py - 24, px + 24, py + 24), outline=ACC, width=2)
    elif nk:
        d.text((x, 440), 'KEYS', font=font(22, True), fill=DIM)
        cx, cy = x, 476
        for j, (_, lab) in enumerate(c['keyt'][:nk]):
            lab = 'SPACE' if lab == ' ' else lab
            w = max(52, int(font(26, True).getlength(lab)) + 28)
            if cx + w > x + 444: cx, cy = x, cy + 62
            cap(d, (cx, cy, cx + w, cy + 52), lab, hot and j == nk - 1, 26)
            cx += w + 7
    return im

def key_at(k):
    t = k / FPS
    i, n = shots[k]
    c = cues[i]
    u = (t - c['t0']) / (c['t1'] - c['t0'])          # a slow push in or out, so no picture stands still
    z = 1 + 0.05 * min(1, max(0, u if i % 2 == 0 else 1 - u))
    x, y, w, h = views[k]
    v = tuple(round(a, 2) for a in (x + w * (1 - 1 / z) / 2, y + h * (1 - 1 / z) / 2, w / z, h / z))
    nk = sum(1 for kt, _ in c['keyt'] if kt <= t)
    hot = c['keyt'][nk - 1][1] if nk and t - c['keyt'][nk - 1][0] < 0.35 else ''
    held, cur = '', None
    if kind(n) == 'edit' and c['name'] not in ('shapes', 'boot', 'end'):
        f = emu_at(t)
        j = bisect.bisect_right(mf, f) - 1
        if j >= 0: held, cur = moves[j][3], (moves[j][1], moves[j][2])
        else: cur = (168, 10)
    return i, n, v, nk, hot, held, cur

if len(sys.argv) > 4 and sys.argv[4] == '--sheet':
    tiles = []
    for s in range(int(TOTAL // 5) + 1):
        t = min(s * 5 + 2.5, TOTAL - 0.1)
        tile = render(key_at(int(t * FPS))).resize((384, 216), Image.LANCZOS)
        ImageDraw.Draw(tile).text((4, 2), '%d:%02d' % (t // 60, t % 60), font=font(14, True), fill=(255, 255, 0))
        tiles.append(tile)
    sheet = Image.new('RGB', (384 * 5, 216 * ((len(tiles) + 4) // 5)), 'white')
    for k, tile in enumerate(tiles): sheet.paste(tile, (k % 5 * 384, k // 5 * 216))
    sheet.save(sys.argv[5])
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
r = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', wavpath, '-af', 'ebur128', '-f', 'null', '-'], capture_output=True, text=True)
gain = -15.3 - float(re.findall(r'I:\s+(-?[\d.]+) LUFS', r.stderr)[-1])
ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '%dx%d' % (W, H), '-r', str(FPS),
    '-i', '-', '-i', wavpath, '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-pix_fmt', 'yuv420p', '-threads', '4',
    '-af', 'volume=%.2fdB,aresample=192000,alimiter=limit=0.78:level=false,aresample=48000' % gain, '-ac', '2', '-c:a', 'aac', '-b:a', '160k',
    '-t', '%.3f' % (nframes / FPS), '-movflags', '+faststart', out], stdin=subprocess.PIPE)
last, rawb = None, None
for k in range(nframes):
    key = key_at(k)
    if key != last: last, rawb = key, render(key).tobytes()
    ff.stdin.write(rawb)
ff.stdin.close()
if ff.wait(): sys.exit('ffmpeg failed')
os.remove(wavpath)
