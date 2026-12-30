#!/usr/bin/env python3
"""edit.py TAKE OUT.mp4 [--stills DIR] : cut the film from rec/TAKE.mkv + .json and the voice lines in wavs/.
Every picture is the emulator's own screen (640x512); the key shown beside it comes from the logged key presses."""
import argparse, bisect, json, math, os, subprocess, wave, zlib
from PIL import Image, ImageDraw, ImageFont

W = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ap = argparse.ArgumentParser(); ap.add_argument('take'); ap.add_argument('out'); ap.add_argument('--stills')
ap.add_argument('--plan', action='store_true'); A = ap.parse_args()
FPS = 30
ev = json.load(open(W + '/rec/%s.json' % A.take))
M = {e['name']: e['t'] for e in ev if e['kind'] == 'mark'}
KEYS = [e for e in ev if e['kind'] == 'key']
def keyt(label, after, n=0):
    return [e['t'] for e in KEYS if e['label'] == label and e['t'] >= after][n]

# views: rectangles of the 640x512 screen
FULL = (0, 0, 640, 512)
PROMPT = (0, 0, 300, 176)
BOX = (226, 236, 410, 252)          # the knitted panel with the questions
DRAW = (0, 0, 384, 512)
TEXT = (384, 0, 256, 352)           # the right-hand column of words
TEXTLOW = (384, 160, 256, 352)
NECK = (8, 56, 368, 200)
CORNER = (22, 196, 190, 156)       # the left underarm corner of the back, big enough to see one stitch move
ASK = (388, 0, 252, 200)

def wav(name):
    with wave.open(W + '/wavs/%s.wav' % name) as w:
        return w.getnframes() / w.getframerate(), w.readframes(w.getnframes()), w.getframerate()

def last_page(tag):
    n = 0
    while '%s_page%d' % (tag, n) in M: n += 1
    return n

# ---- the cut: per spoken line, a list of pieces
# ('hold', t, secs, view)          the screen at time t (the flashing cursor keeps flashing)
# ('play', a, b, secs or None, view)   source a..b, squeezed or stretched into secs (None = real speed)
def H(t, secs, view): return ('hold', t, secs, view)
def P(a, b, view, secs=None): return ('play', a, b, secs, view)

pg = lambda tag, i: M['%s_page%d' % (tag, i)]
CUES = []
def cue(name, *pieces): CUES.append((name, list(pieces)))

title = M['printouts'] - .4
cue('03-title', H(title, 8.4, FULL))
# while the reason is told: a look ahead at the finished back filling in (no keys shown)
cue('01-moths', ('look', pg('back', 0) + .9, M['back_end'] - .3, 10.0, DRAW))
b0 = keyt('*', 0)
cue('02-boot', H(b0 - .2, 1.6, PROMPT), P(b0 - .1, M['boot_ret'] + .2, PROMPT), P(M['boot_ret'] + .2, M['boot_ret'] + .9, PROMPT),
    P(M['boot_ret'] + 1.6, title, FULL, 1.8))
cue('04-printouts', H(M['printouts'] - .1, 1.2, BOX), P(M['printouts'] - .1, M['menu'] + .3, BOX, 2.2))
cue('05-menu', H(M['menu'] + .5, 2.0, BOX), P(M['menu'] + .5, M['choose'] + .2, BOX, 6.0), H(M['choose'] + .2, 1.0, BOX),
    P(M['choose'] + .2, M['units'] - .2, BOX, 1.6))
i = keyt('I', M['units'])
cue('06-units', H(M['units'], 2.4, BOX), P(i - .1, M['sts'] - .1, BOX, 1.6))
cue('07-tension', H(M['sts'], 4.2, BOX), P(M['sts'] - .1, M['rows'] - .2, BOX, 2.4), H(M['rows'], 1.2, BOX), P(M['rows'] - .1, M['save'] - .2, BOX, 2.2))
y = keyt('Y', M['save'])
cue('08-save', H(y - .15, 1.4, BOX), P(y - .1, y + 1.0, BOX), P(y + 1.0, M['chest'] - .1, FULL, 3.0))
cue('09-chest', H(M['chest'], 1.0, ASK), P(M['chest'], keyt('RETURN', M['chest']) - .05, ASK, 2.2),
    P(keyt('RETURN', M['chest']) - .05, M['rib'] - .1, FULL, 2.6))
for name, m, nxt, secs in (('10-rib', 'rib', 'arm', 3.4), ('11-arm', 'arm', 'neck', 2.6)):
    cue(name, P(M[m], M[nxt] - .1, FULL, secs))
r = keyt('RETURN', M['neck'])
cue('12-neck', P(M['neck'], r + .2, FULL, 2.6), P(r + .2, M['back_draws'] - .1, FULL))
cue('13-knit', H(M['back_draws'] - .1, 2.4, FULL), P(M['back_draws'] - .1, pg('back', 0) - .1, DRAW, 4.0),
    H(pg('back', 0), 4.2, TEXT), H(pg('back', 0), 2.6, FULL))
cue('15-raglan', H(pg('back', 0), 4.0, TEXT), H(pg('back', 0), 4.8, FULL))
nb = last_page('back')
cue('14-shift', H(pg('back', 0), 2.2, FULL), P(pg('back', 0) + .9, pg('back', 1) - .1, FULL, 2.8),
    P(pg('back', 1) - .1, M['back_end'] - .2, FULL, 2.6))
sp = M['back_space']
cue('16-backend', H(M['back_end'], 3.6, TEXTLOW), H(M['back_end'], 1.2, FULL), P(sp - .1, M['neckline'] + 1.0, FULL, 2.0))
n0 = keyt('/', M['neckline'])
cue('17-neck', H(M['neckline'] + .5, 1.4, FULL), H(M['neckline'] + 1.0, 4.4, ASK), P(n0 - .2, M['neck_up'] + .5, NECK, 5.0))
cue('18-colon', P(M['neck_up'] + .3, M['neck_down'] + .1, NECK, 3.6), P(M['neck_down'] + .1, M['neck_ret'], NECK, 4.8),
    H(M['neck_ret'], .8, FULL))
# the front: the screen after the fifth SHIFT is the one that casts off across the neck
rn = keyt('RETURN', M['neck_ret'] - .05)
cast = pg('front', 5)
cue('19-front', P(rn - .05, pg('front', 0) - .1, FULL, 2.6), P(pg('front', 0), pg('front', 4), FULL, 2.6),
    P(pg('front', 4), cast - .2, FULL, 1.2), H(cast - .2, 5.6, TEXTLOW))
w2 = keyt('2', M['wrist'])
cue('20-wrist', P(cast - .2, M['front_end'] - .2, FULL, 1.4), H(M['front_end'], .8, FULL), P(M['front_space'] - .1, M['wrist'] + 1.2, FULL, 1.2),
    H(w2 - .2, 2.2, ASK), P(w2 - .2, keyt('RETURN', M['wrist']) - .05, ASK, 1.8), P(keyt('RETURN', M['wrist']) - .05, M['sleeve_draws'] - .1, FULL, 1.4))
cue('21-sleeve', P(M['sleeve_draws'] - .1, pg('sleeve', 0) - .1, FULL, 3.0), H(pg('sleeve', 0), 4.0, TEXT),
    P(pg('sleeve', 0), pg('sleeve', 4), FULL, 3.6))
cue('22-top', P(pg('sleeve', 4), M['sleeve_end'] - .2, FULL, 4.2))
ss = M['sleeve_space']
cue('23-making', P(ss - .1, pg('rib', 0) - .1, FULL, 1.6), H(pg('rib', 0), 4.2, TEXT), P(pg('rib', 0), M['rib_end'] - .2, FULL, 1.4),
    H(M['rib_end'], .6, FULL))
cue('24-reopen', P(M['rib_space'] - .1, M['loaded'] - .1, FULL, 2.2), H(M['title2'], .8, BOX), P(M['title2'], M['menu2'], BOX, 1.2),
    H(M['menu2'] + .2, 1.6, BOX), P(M['menu2'] + .2, M['filename'] - .4, BOX, 4.0))
rf = keyt('RETURN', M['filename'])
cue('25-read', H(rf - .2, 1.8, PROMPT), P(rf - .1, M['reopened'] - .1, FULL, 3.0), H(M['reopened'], 1.6, FULL))
ey = keyt('Y', M['edit_y'])
n1 = keyt('N', M['next'])
cue('26-editkeys', H(ey - .2, .8, FULL), P(ey - .1, M['editkeys'], FULL, 1.6), H(M['editkeys'] + .2, 1.2, FULL),
    P(n1 - .2, M['move1'], DRAW, 1.6), H(M['move1'] - .1, .6, CORNER), P(M['move1'], M['move2'] - .1, CORNER, 3.2), P(M['move2'] - .1, M['edit_ret'] - .1, CORNER, 2.6),
    H(M['edit_ret'] - .1, .6, DRAW))
er = M['edit_ret']
cue('27-rewrite', P(er, M['edit_again'], FULL, 1.8), P(M['edit_again'], M['new_text'] - .1, FULL, 3.0),
    H(M['new_text'], 1.2, FULL), H(M['new_text'], 7.6, TEXT), H(M['new_text'], 4.4, FULL))
cue('28-end', H(M['new_text'], 1.6, FULL), H(M['new_text'], 3.0, DRAW))

# ---- expand into output frames: (source frame, view, fast)
LEAD, TRAIL = .25, .5
frames, spans, voice = [], [], bytearray()
rate = None
for name, pieces in CUES:
    dur, pcm, rate = wav(name)
    start = len(frames)
    for p in pieces:
        if p[0] == 'hold':
            _, t, secs, view = p
            base = int(round(t * FPS))
            for i in range(int(round(secs * FPS))):
                frames.append((base - 19 + 1 + (i % 19), view, False, True))
        else:
            a, b, secs, view = p[1:]
            if b <= a: raise SystemExit('%s: piece runs backwards %.1f..%.1f' % (name, a, b))
            secs = secs or (b - a)
            n = max(1, int(round(secs * FPS)))
            fast = (b - a) / secs > 2.0 and p[0] != 'look'
            for i in range(n):
                frames.append((int(round((a + (b - a) * i / n) * FPS)), view, fast, p[0] == 'look'))
    need = int(math.ceil((LEAD + dur + TRAIL) * FPS))
    if len(frames) - start < need:
        last = frames[-1]
        for i in range(need - (len(frames) - start)):
            frames.append((last[0] - (i % 19) if last[3] else last[0], last[1], False, last[3]))
    if name == CUES[-1][0]:
        last = frames[-1]
        frames += [(last[0], last[1], False, False)] * int(1.5 * FPS)
    want = int(round(len(frames) / FPS * rate)) * 2
    at = int(round((start / FPS + LEAD) * rate)) * 2
    voice += bytes(at - len(voice)) + pcm + bytes(want - at - len(pcm))
    spans.append((name, start / FPS, len(frames) / FPS, dur))
for n, a, b, d in spans:
    print('%-14s %6.1f %6.1f  line %4.1f  shot %4.1f' % (n, a, b, d, b - a))
print('length %.1f s' % (len(frames) / FPS))
if A.plan: raise SystemExit

# ---- the source frames that are wanted
wanted = sorted({max(0, f[0]) for f in frames})
mkv = W + '/rec/%s.mkv' % A.take
pts = [float(x.strip(',')) for x in subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v', '-show_entries', 'packet=pts_time', '-of', 'csv=p=0', mkv],
    capture_output=True, text=True, check=True).stdout.split()]
first = lambda t: min(len(pts) - 1, bisect.bisect_left(pts, t - .001))      # the first picture at or after t
need = {}                      # recorded frame number -> the 30-a-second times that show it
for k in wanted:
    need.setdefault(first(k / FPS), []).append(k)
win = {e['t']: (max(0, first(e['t'] - .05) - 1), first(e['t'] + 4.0)) for e in KEYS}
seek = {i for a, b in win.values() for i in range(a, b + 1)}
dec = subprocess.Popen(['ffmpeg', '-v', 'error', '-threads', '4', '-i', mkv, '-fps_mode', 'passthrough', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
src, seen = {}, {}
for i in range(max(max(need), max(seek)) + 1):
    raw = dec.stdout.read(640 * 512 * 3)
    if len(raw) < 640 * 512 * 3: break
    if i in need or i in seek:
        z = zlib.compress(raw, 1)
        if i in seek: seen[i] = z
        for k in need.get(i, []): src[k] = z
dec.kill()
if len(src) != len(wanted): raise SystemExit('recording ends early')
# a busy machine answered some keys late: show each key when the screen answers it, not when it was sent
times = [e['t'] for e in KEYS]
for n, e in enumerate(KEYS):
    a, b = win[times[n]]
    if a not in seen: continue
    old = zlib.decompress(seen[a])
    stop = times[n + 1] - .02 if n + 1 < len(times) else times[n] + 4
    for i in range(a + 1, b + 1):
        if i not in seen: break
        new = zlib.decompress(seen[i])
        if sum(old[r * 1920:(r + 1) * 1920] != new[r * 1920:(r + 1) * 1920] for r in range(512)) > 4:
            e['t'] = max(times[n], min(pts[i] - .02, stop)); break

FONT = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def font(n): return ImageFont.truetype(FONT, n)

_title = Image.frombytes('RGB', (640, 512), open(W + '/scripts/printouts.rgb', 'rb').read())
NAME_DOTS = [(x, y) for y in range(243, 260) for x in range(487, 593) if _title.getpixel((x, y)) == (255, 255, 0)]

def screen(k):
    im = Image.frombytes('RGB', (640, 512), zlib.decompress(src[max(0, k)]))
    # the title picture carries its author's name; films name no people, so it is painted over in the picture's own blue
    # (also wherever the name itself is on screen, for the odd picture caught while the screen was changing over)
    name = sum(im.getpixel(xy) == (255, 255, 0) for xy in NAME_DOTS) > len(NAME_DOTS) // 2
    if name or (im.getpixel((5, 5)) == (0, 0, 255) and im.getpixel((300, 505)) in ((0, 0, 255), (255, 255, 0))):
        ImageDraw.Draw(im).rectangle((483, 241, 597, 262), fill=(0, 0, 255))
    return im

def ease(x): return x * x * (3 - 2 * x)
STAGE_W, STAGE_H = 1500, 1080
def compose(k, view, label, typed, fast):
    out = Image.new('RGB', (1920, 1080), (14, 14, 18))
    x, y, w, h = view
    s = min((STAGE_W - 40) / w, (STAGE_H - 24) / h)
    ow, oh = int(round(w * s)), int(round(h * s))
    big = screen(k).resize((2560, 2048), Image.NEAREST)
    part = big.resize((ow, oh), Image.BOX if s < 4 else Image.NEAREST, box=(x * 4, y * 4, (x + w) * 4, (y + h) * 4))
    out.paste(part, ((STAGE_W - ow) // 2, (STAGE_H - oh) // 2))
    d = ImageDraw.Draw(out)
    cx = 1710
    d.text((cx, 392), 'KEY', font=font(30), fill=(120, 120, 135), anchor='mm')
    box = (cx - 165, 430, cx + 165, 590)
    if label:
        d.rounded_rectangle((box[0], box[1] + 8, box[2], box[3] + 8), 22, fill=(70, 70, 84))
        d.rounded_rectangle(box, 22, fill=(236, 232, 220))
        sz = 96 if len(label) <= 2 else 52 if len(label) <= 6 else 40
        d.text((cx, 510), label, font=font(sz), fill=(20, 20, 26), anchor='mm')
    else:
        d.rounded_rectangle(box, 22, outline=(58, 58, 70), width=3)
    if typed:
        sz = 40
        while d.textlength(typed, font=font(sz)) > 340: sz -= 2
        d.text((cx, 650), typed, font=font(sz), fill=(255, 220, 80), anchor='mm')
    if fast:
        d.text((cx, 760), '\u25b6\u25b6 speeded up', font=font(30), fill=(150, 150, 165), anchor='mm')
    return out

# ---- which key to show on each output frame: the newest press whose source time has been reached
shown, pressed_at, label, typed, prev_src = [], -99, None, '', None
ki = 0
TYPING = []
out_frames = []
for n, (k, view, fast, held) in enumerate(frames):
    t = k / FPS
    if not held:
        if prev_src is not None and prev_src < t:
            for e in KEYS:
                if prev_src < e['t'] <= t:
                    l = e['label']
                    if len(l) == 1 or l == 'space bar':
                        typed = (typed if n - pressed_at < 45 else '') + (' ' if l == 'space bar' else l)
                    elif l == 'RETURN':
                        pass
                    else:
                        typed = ''
                    label, pressed_at = l, n
        prev_src = t
    live = label if n - pressed_at < 30 else None
    word = typed if n - pressed_at < 60 and len(typed) > 1 and not set(typed) <= set('/:N') else ''
    out_frames.append((k, view, live, word, fast))

# ease between views over 0.6 s
views = [f[1] for f in out_frames]
smooth = list(views)
i = 1
while i < len(views):
    if views[i] != views[i - 1]:
        a, b = smooth[i - 1], views[i]
        j = 0
        while j < 18 and i + j < len(views) and views[i + j] == b:
            q = ease((j + 1) / 18)
            smooth[i + j] = tuple(a[c] + (b[c] - a[c]) * q for c in range(4))
            j += 1
        i += max(j, 1)
    else:
        i += 1

for n in range(int(spans[0][2] * FPS)):
    q = ease(n / (spans[0][2] * FPS))
    a, b = FULL, (10, 8, 614, 491)
    smooth[n] = tuple(a[c] + (b[c] - a[c]) * q for c in range(4))
for n in range(int(spans[0][2] * FPS), int(spans[0][2] * FPS) + 18):
    smooth[n] = smooth[int(spans[0][2] * FPS) - 1] if out_frames[n][1] == FULL else smooth[n]

def render(n):
    k, _, live, word, fast = out_frames[n]
    return (k, tuple(round(v, 2) for v in smooth[n]), live, word, fast)

if A.stills:
    os.makedirs(A.stills, exist_ok=True)
    for n in range(75, len(out_frames), 150):
        compose(*render(n)).save('%s/%05d.png' % (A.stills, n // FPS))
    cells = sorted(f for f in os.listdir(A.stills) if f[0].isdigit())
    per = 30
    for s in range(0, len(cells), per):
        sheet = Image.new('RGB', (5 * 384, 6 * 216))
        for i, f in enumerate(cells[s:s + per]):
            im = Image.open(A.stills + '/' + f).resize((384, 216))
            ImageDraw.Draw(im).text((330, 4), f[:5].lstrip('0') + 's', fill=(0, 255, 0))
            sheet.paste(im, ((i % 5) * 384, (i // 5) * 216))
        sheet.save('%s/sheet%d.png' % (A.stills, s // per))
    raise SystemExit

wd = W + '/cut'; os.makedirs(wd, exist_ok=True)
with wave.open(wd + '/voice.wav', 'wb') as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(rate); w.writeframes(bytes(voice))
af = 'aresample=48000,loudnorm=I=-16.5:TP=-2:LRA=7'
m = subprocess.run(['ffmpeg', '-hide_banner', '-i', wd + '/voice.wav', '-af', af + ':print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr
m = json.loads(m[m.rindex('{'):m.rindex('}') + 1])
af += ':measured_I=%s:measured_TP=%s:measured_LRA=%s:measured_thresh=%s:offset=%s:linear=true' % (
    m['input_i'], m['input_tp'], m['input_lra'], m['input_thresh'], m['target_offset'])
enc = subprocess.Popen(['nice', '-n', '10', 'ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '1920x1080', '-r', '30', '-i', '-',
    '-i', wd + '/voice.wav', '-af', af, '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-threads', '4', '-pix_fmt', 'yuv420p',
    '-c:a', 'aac', '-b:a', '160k', '-ar', '48000', '-ac', '2', '-t', '%.4f' % (len(out_frames) / FPS), '-movflags', '+faststart', A.out], stdin=subprocess.PIPE)
was, data = None, None
for n in range(len(out_frames)):
    r = render(n)
    if r != was: was, data = r, compose(*r).tobytes()
    enc.stdin.write(data)
enc.stdin.close()
if enc.wait(): raise SystemExit('encode failed')
print('wrote', A.out)
