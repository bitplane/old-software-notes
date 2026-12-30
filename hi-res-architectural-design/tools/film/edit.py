# python3 -I tools/edit.py [--stills t,t,..] : takes t1,t2 + voice -> cut/NAME.mp4, 1920x1080, 30 a second
import os, sys, wave, subprocess, bisect
import numpy as np
from PIL import Image, ImageDraw, ImageFont
W = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(W); sys.path.insert(0, W + '/tools')
from film import CUES
NAME = 'hi-res-architectural-design'
HEAD = {c[0]: c[2] for c in CUES}
for c in CUES:
    for q in c[3]:
        if q.startswith('C '): HEAD[q.split()[1]] = c[2]
def vlen(i):
    w = wave.open('voice/%s.wav' % i); return w.getnframes() / w.getframerate()
def load(take):
    ev = [l.rstrip('\n').split('\t') for l in open(take + '/events.log')]
    fr = sorted(int(n[:-4]) for n in os.listdir(take + '/f') if n.endswith('.png'))
    cues = [(p[2], float(p[0])) for p in ev if p[1] == 'cue'] + [(None, float(ev[-1][0]))]
    skips = []; on = None
    for p in ev:
        if p[1] == 'skip':
            if p[2] == '1': on = float(p[0])
            elif on is not None: skips.append((on, float(p[0]))); on = None
    texts = [(float(p[0]), p[2]) for p in ev if p[1] == 'text']
    keys = [(float(p[0]), p[1], p[2], p[3] if len(p) > 3 else '') for p in ev if p[1] in ('key', 'type')]
    pads = [(float(p[0]), int(p[2]), int(p[3])) for p in ev if p[1] == 'pad']
    return dict(dir=take, fr=fr, cues=cues, skips=skips, texts=texts, keys=keys, pads=pads)
T = {k: load(k) for k in ('t1', 't2')}
def at(lst, t):   # last entry of a time-sorted list with time <= t
    k = bisect.bisect_right([e[0] for e in lst], t) - 1
    return lst[k] if k >= 0 else None
# ---- timeline: one entry per cue: (id, take, [kept recording intervals], seconds in the film)
segs = [('open', None, [], vlen('open') + .7)]
for tk in ('t1', 't2'):
    D = T[tk]
    for (i, a), (j, b) in zip(D['cues'], D['cues'][1:]):
        iv = [(a, b)]
        for x, y in D['skips']:
            iv = [q for u, v in iv for q in ((u, min(v, x)), (max(u, y), v)) if q[1] > q[0]]
        act = sum(v - u for u, v in iv)
        f = max(1.0, min(1.4, act / (vlen(i) + .75)))
        segs.append((i, tk, iv, max(act / f, vlen(i) + .5)))
starts = []; t = 0
for s in segs: starts.append(t); t += s[3]
TOTAL = t
print('seconds', round(TOTAL, 1), ' '.join('%s@%.1f' % (s[0], a) for s, a in zip(segs, starts)))
# ---- views: (cx, cy, zoom from, zoom to) while the drawing is up; text screens use TXT
FULL = (140, 96, .97, .97); BIG = (137, 80, 1.13, 1.2)
VIEW = dict(open=BIG, cut=(80, 76, 1.65, 1.75), door=(80, 76, 1.75, 1.85), pockets=(135, 86, 2.04, 2.1), pockets2=(135, 86, 2.1, 2.15),
            rack=(135, 86, 2.15, 2.2), rack2=(135, 88, 2.15, 2.25), stick=(136, 111, 2.06, 2.11), view=BIG, load=(137, 80, 1.2, 1.21), end=(137, 80, 1.2, 1.21))
TXT = dict(title=(.9, 1.0), why=(.88, .99), menu=(.9, 1.0), dscale=(.94, 1.0), save=(.92, 1.0), restart=(.9, 1.0), load=(.93, 1.0))
FC = {}
def F(n, mono=False):
    if (n, mono) not in FC:
        FC[n, mono] = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans%s-Bold.ttf' % ('Mono' if mono else ''), n)
    return FC[n, mono]
IM = {}
def shot(path):
    if path not in IM:
        if len(IM) > 200: IM.clear()
        im = Image.open(path).convert('RGB')
        a = np.asarray(im)
        up = im.resize((2240, 1536), Image.NEAREST)
        up2 = bool(a[70, 460].sum() > 600 and a[100, 460].sum() > 600)     # the right-hand wall: the drawing is showing
        IM[path] = (up, up2)
    return IM[path]
FINAL = 't1/snap/view.png'
GOLD = (255, 208, 90); DIM = (140, 146, 162); WHITE = (240, 240, 234); BG = (30, 33, 44); GREEN = (140, 255, 160)
NAMES = {'RET': 'RETURN', 'SPC': 'SPACE', 'ESC': 'ESC'}
FIELDS = ('SIDEWAYS', 'UP/DOWN', 'DIAGONAL', 'ANGLE')
def reads(D, t0, t):
    import re
    out = {}
    k = bisect.bisect_right([e[0] for e in D['texts']], t) - 1
    if k < 0 or 'SIDEWAYS' not in D['texts'][k][1]: return None
    for q in range(k, max(-1, k - 60), -1):
        s = D['texts'][q][1].replace('|', '   ')
        for f in FIELDS:
            if f not in out:
                m = re.search(r'(?<![-\w])%s:\s*([0-9][0-9.\'"]*|\.[0-9]+)' % f, s)
                if m: out[f] = m.group(1)
        if len(out) == 4: break
    return out
def wrap(d, text, font, width):
    row = ''; rows = []
    for w in text.split():
        t = (row + ' ' + w).strip()
        if d.textlength(t, font=font) > width and row: rows.append(row); row = w
        else: row = t
    return rows + [row]
def panel(head, key, flash, typed, rd, extra, pad):
    I = Image.new('RGB', (480, 1080), BG); d = ImageDraw.Draw(I)
    d.text((240, 42), 'Hi Res', font=F(40), fill=GOLD, anchor='mm'); d.text((240, 88), 'Architectural Design', font=F(34), fill=GOLD, anchor='mm')
    d.text((240, 130), 'Don Fudge \u00b7 Apple II \u00b7 1982', font=F(24), fill=DIM, anchor='mm')
    d.line((24, 160, 456, 160), fill=(70, 76, 96), width=3)
    if head: d.text((240, 196), head, font=F(29), fill=WHITE, anchor='mm')
    if key:
        d.text((28, 250), 'KEY', font=F(26), fill=DIM, anchor='lm')
        d.rounded_rectangle((24, 272, 456, 560), 18, fill=(255, 208, 90) if flash else (8, 8, 10))
    if key:
        k, label = key; s = NAMES.get(k, k); col = (20, 20, 20) if flash else GREEN
        d.text((240, 392), s, font=F(190 if len(s) == 1 else 92, True), fill=col, anchor='mm')
        d.text((240, 522), label, font=F(32), fill=(20, 20, 20) if flash else WHITE, anchor='mm')
    if typed:
        d.text((28, 594), 'TYPED', font=F(24), fill=DIM, anchor='lm')
        for n, row in enumerate(wrap(d, typed, F(34, True), 420)[:2]):
            d.text((28, 632 + n * 42), row, font=F(34, True), fill=GREEN, anchor='lm')
    y = 726
    if rd is not None:
        d.line((24, 700, 456, 700), fill=(70, 76, 96), width=3)
        d.text((28, y), 'THE SCREEN READS', font=F(26), fill=DIM, anchor='lm'); y += 58
        for f, size, step in (('SIDEWAYS', 56, 80), ('UP/DOWN', 56, 80), ('DIAGONAL', 36, 54), ('ANGLE', 36, 54)):
            v = rd.get(f, '')
            d.text((28, y), f.lower(), font=F(26), fill=DIM, anchor='lm')
            d.text((452, y), v, font=F(size, True), fill=WHITE, anchor='rm'); y += step
    elif extra:
        d.line((24, 700, 456, 700), fill=(70, 76, 96), width=3)
        for n, (a, b) in enumerate(extra):
            d.text((28, y + 14 + n * 62), a, font=F(28), fill=DIM, anchor='lm'); d.text((452, y + 14 + n * 62), b, font=F(36), fill=WHITE, anchor='rm')
    if pad:
        d.text((28, 1052), 'paddles', font=F(20), fill=DIM, anchor='lm')
        for n, v in enumerate(pad):
            x = 140 + n * 165
            d.rectangle((x, 1048, x + 140, 1056), fill=(70, 76, 96)); d.ellipse((x + v * 140 // 255 - 9, 1043, x + v * 140 // 255 + 9, 1061), fill=GOLD)
    return I
def smooth(k): k = min(max(k, 0), 1); return k * k * (3 - 2 * k)
prevview = [None, None, 0.0]
def frame(n):
    now = n / 30
    s = bisect.bisect_right(starts, now) - 1
    i, tk, iv, dur = segs[s]; local = now - starts[s]; u = local / dur
    if tk is None:
        path = FINAL; head = 'The finished plan'; key = None; flash = False; typed = ''; rd = None; pad = None
        extra = [('room', "19' x 13'"), ('table', "8' x 4'"), ('cue', "4' 9.6\"")]
    else:
        D = T[tk]
        act = sum(v - a for a, v in iv); want = local * max(1.0, act / dur); want = min(want, act - .001)
        for a, b in iv:
            if want < b - a: break
            want -= b - a
        t = a + min(want, b - a - .001)
        k = bisect.bisect_right(D['fr'], int(t * 1000)) - 1
        path = '%s/f/%06d.png' % (tk, D['fr'][max(0, k)])
        head = HEAD[i]; key = None; flash = False; typed = ''
        for e in D['keys']:
            if e[0] > t: break
            if e[1] == 'key': key = (e[2], e[3]); flash = t - e[0] < .3; typed = typed if e[2] == 'RET' else ''
            else:
                typed = e[2]; key = (e[2][-1].replace(' ', 'SPC'), 'typing'); flash = False
        rd = reads(D, D['cues'][0][1], t)
        extra = None
        if i == 'why': extra = [r for r, w in zip((('table', "8' x 4'"), ('cue', 'near 5\''), ('room all round', '?')), (.35, .65, .85)) if u > w]
        pad = None
        if rd is not None:
            p = at(D['pads'], t); pad = p[1:] if p else None
    up, drawing = shot(path)
    cx, cy, z0, z1 = VIEW.get(i, FULL)
    if not drawing:
        cx, cy = 140, 96; z0, z1 = TXT.get(i, (1.0, 1.0))
    z = z0 + (z1 - z0) * u
    cur = (cx, cy, z, drawing)
    if prevview[0] != (s, drawing):
        same = prevview[0] is not None and prevview[0][1] == drawing
        prevview[1] = prevview[3] if (same and len(prevview) > 3) else None
        prevview[0] = (s, drawing); prevview[2] = now
    if prevview[1] is not None:
        m = smooth((now - prevview[2]) / .9)
        cx, cy, z = [a + (b - a) * m for a, b in zip(prevview[1][:3], cur[:3])]
    if len(prevview) > 3: prevview[3] = (cx, cy, z)
    else: prevview.append((cx, cy, z))
    w, h = 280 / z, 192 / z
    if z > 1: cx = min(max(cx, w / 2), 280 - w / 2); cy = min(max(cy, h / 2), 192 - h / 2)
    box = tuple(round(v * 8) for v in (cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2))
    sig = (path, box, head, key, flash, typed, tuple(sorted(rd.items())) if rd is not None else None, tuple(extra or ()), pad)
    if sig == frame.sig: return frame.buf
    I = Image.new('RGB', (1920, 1080))
    I.paste(up.crop(box).resize((1440, 1080), Image.BILINEAR, reducing_gap=2.0), (0, 0))
    I.paste(panel(head, key, flash, typed, rd, extra, pad), (1440, 0))
    ImageDraw.Draw(I).line((1440, 0, 1440, 1080), fill=(70, 76, 96), width=3)
    frame.sig = sig; frame.buf = I.tobytes()
    return frame.buf
frame.sig = None
M = int(TOTAL * 30)
if '--stills' in sys.argv:
    for t in sys.argv[sys.argv.index('--stills') + 1].split(','):
        prevview[:] = [None, None, 0.0]; frame.sig = None
        Image.frombytes('RGB', (1920, 1080), frame(int(float(t) * 30))).save('shots/still%s.png' % t)
    sys.exit()
p = subprocess.Popen(['nice', '-n', '10', 'ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '1920x1080', '-r', '30', '-i', '-',
    '-vf', 'scale=out_color_matrix=bt709:out_range=tv,format=yuv420p', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-threads', '4',
    '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-color_range', 'tv', 'cut/video.mp4'], stdin=subprocess.PIPE)
for n in range(M): p.stdin.write(frame(n))
p.stdin.close(); assert p.wait() == 0
au = np.zeros(int(TOTAL * 48000) + 48000, np.float32)
for (i, *_), a in zip(segs, starts):
    w = np.frombuffer(subprocess.check_output(['ffmpeg', '-v', 'error', '-i', 'voice/%s.wav' % i, '-f', 's16le', '-ac', '1', '-ar', '48000', '-']), np.int16).astype(np.float32)
    o = int((a + .15) * 48000); au[o:o + len(w)] += w
au = au[:int(M / 30 * 48000)]
w = wave.open('cut/voice.wav', 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(48000); w.writeframes(np.clip(au, -32767, 32767).astype(np.int16).tobytes()); w.close()
e = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', 'cut/voice.wav', '-af', 'ebur128', '-f', 'null', '-'], stderr=subprocess.PIPE).stderr.decode()
g = -16.4 - float(e.split('I:')[-1].split()[0])
subprocess.check_call(['ffmpeg', '-v', 'error', '-y', '-i', 'cut/video.mp4', '-i', 'cut/voice.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-af',
    'volume=%.2fdB,alimiter=limit=0.72:level=false,aresample=48000,aformat=channel_layouts=stereo' % g, '-c:a', 'aac', '-b:a', '160k', '-shortest',
    '-map_metadata', '-1', '-movflags', '+faststart', 'cut/%s.mp4' % NAME])
print('ok', 'gain', round(g, 2))
