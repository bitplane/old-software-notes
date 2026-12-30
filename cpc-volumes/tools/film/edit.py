#!/usr/bin/env python3
"""edit.py TAKE1 TAKE2 VOICEDIR OUT.mp4 [--sheet SHEET.png]: cut the recorded screens to the narration.

Each TAKE holds f/FRAME.png (every changed screen, 50 frames a second of CPC time) and events.log.
Waiting is squeezed; loading and painting are time-lapsed."""
import sys, os, glob, wave, bisect, subprocess, array, re
from functools import lru_cache
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import film

take1, take2, voicedir, out = sys.argv[1:5]
FPS, W, H = 30, 1920, 1080
SX, SY, SW, SH = 24, 40, 1400, 1000

class Take:
    def __init__(self, d):
        self.d = d
        self.frames = sorted(int(os.path.basename(p)[:-4]) for p in glob.glob(d + '/f/*.png'))
        self.events = [(int(f), x) for f, x in (l.rstrip('\n').split('\t', 1) for l in open(d + '/events.log') if '\t' in l)]
        marks = [(f, x[2:]) for f, x in self.events if x.startswith('M ')]
        self.span = {n: (f, marks[i + 1][0]) for i, (f, n) in enumerate(marks[:-1])}
        self.views = [(f, x[2:]) for f, x in self.events if x.startswith('V ')]
        x, y = 10, 30
        self.cur = [(0, x, y, '', 0)]
        for f, e in self.events:
            if e.startswith('P '):
                _, k, sh = e.split(); step = (10 if sh == '1' else 1) if k in 'LR' else (20 if sh == '1' else 2)
                if k == 'R': x += step
                if k == 'L': x -= step
                if k == 'U': y += step
                if k == 'D': y -= step
                self.cur.append((f, x, y, k, int(sh)))
    def state(self, f): return self.frames[max(0, bisect.bisect_right(self.frames, f) - 1)]
    def png(self, n): return '%s/f/%06d.png' % (self.d, n)
TK = {1: Take(take1), 2: Take(take2)}
FINAL = TK[2].frames[-1]

@lru_cache(maxsize=None)
def white(take, n, box):
    return (255, 255, 255) in [c for _, c in Image.open(TK[take].png(n)).convert('RGB').crop(box).getcolors(100000)]

def wavlen(n):
    w = wave.open(os.path.join(voicedir, n + '.wav')); return w.getnframes() / w.getframerate()

KEYSTEP = ('SPACE', 'ENTER', 'PLAY', 'REC')
cues, voice, T = [], [], 0.0
for c in film.CUES:
    n = c['name']; L = wavlen(n); t = TK[c['take']]
    vs = T + (0.5 if n == 'open' else 0.25); voice.append((vs, n))
    D = L + (0.9 if n in ('open', 'end', 'seen') else 0.6)
    pts = []
    if c['steps']:
        a, b = t.span[n]
        ev = [(f, e) for f, e in t.events if a <= f < b]
        changes = [x for x in t.frames if a < x < b]
        sig = sorted(set([a, b] + changes + [f for f, _ in ev]))
        if c['lin']:
            keys = [f for f, e in ev if e.split()[0] in KEYSTEP or e.startswith('T ')]
            k1 = max([a] + [f for f in keys if f < a + 0.6 * (b - a)])
            if n == 'save': keys, k1 = [], a
            if n == 'reload':
                k1 = [f for f, e in ev if e == 'PLAY'][0]
            last = max([k1 + 1] + changes)
            if n in ('working', 'save'): last = b
            pre = [min((y - x) / 50, 0.25) for x, y in zip(sig, sig[1:]) if y <= k1]
            predur = min(sum(pre), 0.4 * D)
            minD = {'paint': 22.0, 'paint2': 12.0, 'load': 11.0, 'reload': 12.0}.get(n, 0)
            D = max(D, minD)
            tail = {'paint': 1.2, 'paint2': 1.0, 'load': 0.5, 'reload': 1.2}.get(n, 0.2)
            pts = [(T, a), (T + predur, k1), (T + D - tail, last), (T + D - 0.001, last)]
            if n == 'reload':        # hurry over the tape's blank lead-in
                first = [x for x in changes if x > k1 and white(c['take'], x, (260, 40, 520, 232))][0]
                pts[2:2] = [(T + predur + 0.7, first)]
        else:
            anchor = None            # (frame, seconds before the end): spare time goes before it, not after
            if n == 'title': anchor = ([f for f, x in ev if x.startswith('T ')][0], 2.3)
            if n in ('sweep', 'light', 'light2'):
                anchor = ([x for x in changes if white(c['take'], x, (64, 36, 704, 236))][-1], 0.7)
            base = [min((y - x) / 50, 0.4) for x, y in zip(sig, sig[1:])]
            k = min((D - 0.5) / sum(base), 2.6)
            x_t = T
            for x, g in zip(sig, base):
                pts.append((x_t, x)); x_t += g * k
            pts.append((x_t, b - 1)); pts.append((T + D - 0.001, b - 1))
            if anchor:
                fa, rest = anchor; before = [x for x in sig if x < fa]
                g0 = [min((y - x) / 50, 0.4) for x, y in zip(before, before[1:] + [fa])]
                pts, x_t = [], T
                for x, g in zip(before, g0):
                    pts.append((x_t, x)); x_t += g * (D - rest) / sum(g0)
                pts += [(T + D - rest, fa), (T + D - 0.2, b - 1), (T + D - 0.001, b - 1)]
    cues.append(dict(c, t0=T, t1=T + D, pts=pts))
    T += D
TOTAL = T + 1.2
print('length', round(TOTAL, 1))
print(' '.join('%s %.0f+%.1f' % (c['name'], c['t0'], c['t1'] - c['t0']) for c in cues))
def emu_at(c, t):
    p = c['pts']; ptt = [x[0] for x in p]
    i = max(0, min(bisect.bisect_right(ptt, t) - 1, len(p) - 2))
    (t0, f0), (t1, f1) = p[i], p[i + 1]
    if t1 <= t0: return f1
    return f0 + (f1 - f0) * min(1, max(0, (t - t0) / (t1 - t0)))
def time_of(c, f):
    lo, hi = c['t0'], c['t1']
    for _ in range(30):
        m = (lo + hi) / 2
        if emu_at(c, m) < f: lo = m
        else: hi = m
    return hi

# typed keys and pressed keys with the film time they happen
for c in cues:
    keyt = []
    if c['pts']:
        t = TK[c['take']]; a, b = t.span[c['name']]
        for f, e in t.events:
            if not (a <= f < b): continue
            if e in ('SPACE', 'ENTER'): keyt.append((time_of(c, f), e))
            elif e.startswith('T '):
                text = e[2:].replace('\\n', '\n')
                ch = [x for x in t.frames if f < x < f + 30 + 12 * len(text)]
                for k, ch_ in enumerate(text):
                    fk = ch[k] - 1 if k < len(ch) and len(text) > 2 else f + 2 + k * 5
                    keyt.append((time_of(c, fk), {'\n': 'ENTER', ' ': 'SPACE'}.get(ch_, ch_)))
    c['keyt'] = [] if c['name'] == 'reload' else keyt
    c['prest'] = [(time_of(c, f), k, sh) for f, x, y, k, sh in TK[c['take']].cur[1:] if c['pts'] and TK[c['take']].span[c['name']][0] <= f < TK[c['take']].span[c['name']][1]]

# ---- views: centre and width on the 768x272 screen; shown 1400x1000, rows twice as high as wide
def view(cx, cy, w): h = w / 2.8; return (cx - w / 2, cy - h / 2, w, h)
VIEW = dict(boot=view(376, 105, 660), boot2=view(376, 105, 704), edit=view(382, 137, 656), ask=view(340, 172, 470),
            ask2=view(262, 130, 370), wide=view(384, 136, 660), light=view(392, 205, 420), light2=view(350, 160, 600),
            paint=view(364, 137, 640), save=view(364, 137, 640), hero=view(384, 145, 500))
ct = [c['t0'] for c in cues]
nframes = int(TOTAL * FPS)
raw_views, shots, vname = [], [], 'hero'
for k in range(nframes):
    t = k / FPS
    i = bisect.bisect_right(ct, t) - 1
    c = cues[i]
    if not c['pts']:
        n, take, v = FINAL, 2, VIEW['hero']
    else:
        take = c['take']; tk = TK[take]; f = emu_at(c, t); n = tk.state(f)
        j = bisect.bisect_right([x[0] for x in tk.views], f) - 1
        vname = tk.views[j][1] if j >= 0 else 'boot'
        ed = white(take, n, (176, 36, 528, 46)) and vname == 'edit'
        if vname == 'edit' and not ed: vname = 'ask'
        if vname.startswith('ask') and white(take, n, (66, 120, 100, 152)): vname = 'wide'
        v = VIEW[vname]
    raw_views.append(v); shots.append((i, take, n, vname if c['pts'] else 'hero'))
views, cur, frm, to, t0 = [], raw_views[0], raw_views[0], raw_views[0], -99
for k, v in enumerate(raw_views):
    if v != to:
        jump = shots[k][1] != shots[k - 1][1] or cues[shots[k][0]]['name'] == 'title' or v == VIEW['wide']
        frm, to, t0 = (v if jump else cur), v, k
    u = min(1, (k - t0) / (0.7 * FPS)); u = u * u * (3 - 2 * u)
    cur = tuple(a + (b - a) * u for a, b in zip(frm, to))
    views.append(cur)

# ---- drawing
F = '/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf'
font = lambda s, b=False: ImageFont.truetype(F % ('-Bold' if b else ''), s)
BG, INK, DIM, ACC = (14, 16, 30), (236, 232, 218), (150, 156, 172), (232, 190, 92)

@lru_cache(maxsize=16)
def big(take, n):                  # the screen with its border carried on round it, four times as wide, eight as high
    im = Image.open(TK[take].png(n)).convert('RGB')
    pad = Image.new('RGB', (968, 372), im.getpixel((2, 2))); pad.paste(im, (100, 50))
    return pad.resize((968 * 4, 372 * 8), Image.NEAREST)

def screen(take, n, v):
    x, y, w, h = v
    return big(take, n).resize((SW, SH), Image.LANCZOS, box=((x + 100) * 4, (y + 50) * 8, (x + 100 + w) * 4, (y + 50 + h) * 8))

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
    d.text((x, 40), 'Volumes', font=font(58, True), fill=INK)
    d.text((x, 116), 'Hervé Masson', font=font(29), fill=DIM)
    d.text((x, 154), 'Science & Vie Micro 9/86', font=font(29), fill=DIM)
    d.text((x, 192), 'Amstrad CPC 464  ·  1986', font=font(29), fill=DIM)
    d.line((x, 244, x + width, 244), fill=(64, 70, 100), width=2)
    y = 266
    for l in wrap(d, c['head'], font(36, True), width): d.text((x, y), l, font=font(36, True), fill=ACC); y += 46
    y += 10
    for l in wrap(d, c['note'], font(28), width): d.text((x, y), l, font=font(28), fill=INK); y += 38
    return im

@lru_cache(maxsize=8)
def lens(take, n, mx, my):
    im = Image.open(TK[take].png(n)).convert('RGB')
    return im.resize((440, 352), Image.NEAREST, box=(mx - 19, my - 8, mx + 21, my + 8))

def render(key):
    ci, take, n, v, mode, nk, hot, held, shift, curxy, clock, prog = key
    c = cues[ci]
    im = base(ci).copy()
    im.paste(screen(take, n, v), (SX, SY))
    d = ImageDraw.Draw(im)
    x = 1452
    if curxy:                       # in the editor: the keys and a close look at the cursor
        d.text((x, 440), 'KEYS', font=font(22, True), fill=DIM)
        for lab, k, bx, by in (('↑', 'U', 70, 0), ('←', 'L', 0, 66), ('↓', 'D', 70, 66), ('→', 'R', 140, 66)):
            cap(d, (x + bx, 474 + by, x + bx + 62, 474 + by + 58), lab, held == k, 32)
        cap(d, (x + 232, 474, x + 444, 532), 'SHIFT', shift)
        cap(d, (x + 232, 540, x + 444, 598), 'SPACE', hot == 'SPACE')
        cap(d, (x + 232, 606, x + 444, 664), 'RETURN', hot == 'ENTER')
        d.text((x, 694), 'THE CURSOR, CLOSE UP', font=font(22, True), fill=DIM)
        mx, my = 384 + curxy[0], 136 - curxy[1] // 2
        im.paste(lens(take, n, mx, my), (x, 728))
        d.rectangle((x - 2, 726, x + 441, 1080 - 1), outline=ACC, width=3)
        px = SX + (mx + 0.5 - v[0]) / v[2] * SW; py = SY + (my + 0.5 - v[1]) / v[3] * SH
        d.ellipse((px - 22, py - 22, px + 22, py + 22), outline=ACC, width=2)
        return im
    if nk:
        d.text((x, 440), 'TYPED', font=font(22, True), fill=DIM)
        cx, cy = x, 476
        labs = [lab for _, lab in c['keyt'][:nk]]
        for j, lab in enumerate(labs[-32:]):
            w = max(46, int(font(24, True).getlength(lab)) + 24)
            if cx + w > x + 446: cx, cy = x, cy + 58
            cap(d, (cx, cy, cx + w, cy + 50), lab, hot and j == len(labs[-32:]) - 1, 24)
            cx += w + 6
    if clock:
        d.text((x, 880), 'TIME-LAPSE', font=font(30, True), fill=ACC)
        d.text((x, 924), clock, font=font(28), fill=INK)
    if prog >= 0:
        d.text((x, 780), 'RECORDING ON THE TAPE', font=font(22, True), fill=DIM)
        d.rectangle((x, 816, x + 440, 846), outline=(122, 128, 156), width=2)
        d.rectangle((x + 3, 819, x + 3 + int(434 * prog / 100), 843), fill=ACC)
    return im

def key_at(k):
    t = k / FPS
    i, take, n, mode = shots[k]
    c = cues[i]
    u = (t - c['t0']) / (c['t1'] - c['t0'])          # a slow push in or out, so no picture stands still
    z = 1 + 0.045 * min(1, max(0, u if i % 2 == 0 else 1 - u))
    x, y, w, h = views[k]
    v = tuple(round(a, 2) for a in (x + w * (1 - 1 / z) / 2, y + h * (1 - 1 / z) / 2, w / z, h / z))
    nk = sum(1 for kt, _ in c['keyt'] if kt <= t)
    hot = c['keyt'][nk - 1][1] if nk and t - c['keyt'][nk - 1][0] < 0.35 else ''
    held, shift, curxy, clock, prog = '', False, None, '', -1
    if mode == 'edit' and c['pts']:
        f = emu_at(c, t); tk = TK[take]
        j = bisect.bisect_right([a[0] for a in tk.cur], f) - 1
        curxy = (tk.cur[j][1], tk.cur[j][2])
        for kt, kk, sh in c['prest']:
            if 0 <= t - kt < 0.16: held, shift = kk, bool(sh)
    if c['name'] in ('load', 'paint', 'paint2', 'reload', 'working', 'save') and c['pts']:
        f = emu_at(c, t)
        p = c['pts']
        start = p[1][1]
        rate = (p[-2][1] - p[-3][1]) / 50 / max(p[-2][0] - p[-3][0], 0.1)
        if rate > 2.5 and f > start:
            s = int((f - start) / 50)
            clock = 'on a real CPC: %d min %02d s' % (s // 60, s % 60)
    if c['name'] == 'save':
        tk = TK[take]; a, b = tk.span['save']; f = emu_at(c, t)
        r0 = [q for q, e in tk.events if a <= q < b and e == 'REC'][0]
        r1 = [q for q, e in tk.events if a <= q < b and e == 'STOPREC'][0]
        if f >= r0: prog = int(100 * min(1, (f - r0) / (r1 - r0)))
    return i, take, n, v, mode, nk, hot, held, shift, curxy, clock, prog

if len(sys.argv) > 5 and sys.argv[5] == '--sheet':
    tiles = []
    for s in range(int(TOTAL // 5) + 1):
        t = min(s * 5 + 2.5, TOTAL - 0.1)
        tile = render(key_at(int(t * FPS))).resize((384, 216), Image.LANCZOS)
        ImageDraw.Draw(tile).text((4, 2), '%d:%02d' % (t // 60, t % 60), font=font(14, True), fill=(255, 255, 0))
        tiles.append(tile)
    sheet = Image.new('RGB', (384 * 5, 216 * ((len(tiles) + 4) // 5)), 'white')
    for k, tile in enumerate(tiles): sheet.paste(tile, (k % 5 * 384, k // 5 * 216))
    sheet.save(sys.argv[6])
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
