#!/usr/bin/env python3
"""Cut the film from the stills of a take and the voiced lines.

    python3 render.py TAKEDIR VOICEDIR OUT.mp4 [--plan]

TAKEDIR has the stills and log.json from take.py, VOICEDIR one wav per cue from narrate.py.
Needs Pillow, ffmpeg and ffprobe. --plan only prints the timing."""
import json, os, re, subprocess, sys, wave
from PIL import Image, ImageChops, ImageDraw, ImageFont, ImageStat

FPS = 30
LEAD, TAIL = .25, .45
here = os.path.dirname(os.path.abspath(__file__))
take, voice, out = sys.argv[1:4]
data = json.load(open(take + '/log.json'))
FONT = json.load(open(here + '/font.json'))
FULL = (0.0, 0.0, 1920.0, 1080.0)


def wav(cid):
    with wave.open(f'{voice}/{cid}.wav') as w:
        return w.getnframes() / w.getframerate(), w.getparams(), w.readframes(w.getnframes())


def scaled(k):
    """the whole frame, the picture drawn 1/k as large (nothing is ever cropped)"""
    return ((1920 - 1920 * k) / 2, (1080 - 1080 * k) / 2, 1920 * k, 1080 * k)


# ---- timing -------------------------------------------------------------
cues = [['01-intro', None]] + data['cues']
by_cue = {}
for e in data['log']:
    by_cue.setdefault(e['cue'], []).append(e)

shots = []      # (time, image, label, click)
audio = []      # (time, cue)
now = 0.0
final = 'at-33-look.png'
for cid, _ in cues:
    d = wav(cid)[0]
    audio.append((now + LEAD, cid))
    items = by_cue.get(cid, [])
    if cid == '01-intro':
        shots.append((now, final, None, None))
        now += LEAD + d + TAIL
        continue
    busy = sum(e.get('dwell', 0) for e in items)

    def lay(speed):
        t, placed = 0.0, []
        for e in items:
            if 'at' in e:
                t = max(t, LEAD + e['at'] * d)
            elif 'dwell' in e:
                placed.append((t, e['img'], e.get('label'), e.get('click')))
                t += e['dwell'] * speed
        return t, placed

    speed = 1.0
    t, placed = lay(speed)
    while t + TAIL > d + 3.6 and speed > .34:       # hurry the hands rather than leave the narrator silent
        speed -= .03
        t, placed = lay(speed)
    shots += [(now + st, *rest) for st, *rest in placed]
    length = max(t + TAIL, LEAD + d + TAIL)
    if cid == data['cues'][-1][0]:
        length += 2.0
    print(f'{cid:12s} start {now:7.2f} speech {d:5.1f} actions {busy:5.1f} speed {speed:.2f} length {length:5.1f} quiet {length - d:4.1f}')
    now += length
TOTAL = now
def visible(a, b):
    """more than an arrow or a letter or two changed: enough for the eye to call the picture moving"""
    p, q = (Image.open(f'{take}/{n}').convert('L') for n in (a, b))
    if p.size != q.size:
        return True
    return ImageStat.Stat(ImageChops.difference(p, q)).mean[0] > .6


# a picture that would stand still drifts slowly nearer or farther instead
views = []      # (from, to, scale at start, scale at end)
changes = [shots[0][0]]
for prev, cur in zip(shots, shots[1:]):
    if cur[1] != prev[1] and visible(prev[1], cur[1]):
        changes.append(cur[0])
changes.append(TOTAL)
scale = 1.07
for a, b in zip(changes, changes[1:]):
    if b - a > 3.0:
        to = 1.0 if scale > 1.03 else 1.07
        views.append((a, b, scale, to))
        scale = to
print('longest gap between changes of the picture', round(max(b - a for a, b in zip(changes, changes[1:])), 1))
print(f'total {TOTAL:.1f} s = {int(TOTAL // 60)}:{TOTAL % 60:04.1f}, {len(shots)} stills')
if '--plan' in sys.argv:
    raise SystemExit

# ---- picture ------------------------------------------------------------
BIG = {}


def big(name):
    """the program window on a double-size frame, square dots kept square and the screen kept 4:3"""
    if name not in BIG:
        if len(BIG) > 6:
            BIG.pop(next(iter(BIG)))
        im = Image.open(f'{take}/{name}').convert('RGB')
        im = im.resize((im.width * 5, im.height * 5), Image.NEAREST).resize((2880, 2160), Image.LANCZOS)
        c = Image.new('RGB', (4240, 2400), (0, 0, 0))
        c.paste(im, (680, 120))
        BIG[name] = c
    return BIG[name]


def pointer_of(name):
    """window position of the mouse arrow, from the cursor position the program prints beside the drawing"""
    im = Image.open(f'{take}/{name}').convert('L')
    if im.size != (640, 480):
        return None
    nums, cur = [], ''
    for c in range(10):
        g = im.crop((c * 8, FONT['row'] * 16, c * 8 + 8, FONT['row'] * 16 + 16)).point(lambda v: 255 if v > 100 else 0).tobytes()
        if any(g):
            cur += FONT['font'].get(g.hex(), '6')
        elif cur:
            nums.append(int(cur))
            cur = ''
    if cur:
        nums.append(int(cur))
    if len(nums) != 2:
        return None
    return (89 + 2 * nums[0], 5 + 2 * nums[1])


FDIR = '/usr/share/fonts/truetype/dejavu/'
fonts = {}


def font(size, bold=True):
    k = (size, bold)
    if k not in fonts:
        fonts[k] = ImageFont.truetype(FDIR + ('DejaVuSansMono-Bold.ttf' if bold else 'DejaVuSansMono.ttf'), size)
    return fonts[k]


def badge(label, click):
    """what the hand is doing: a key cap, or a mouse with the pressed button lit"""
    im = Image.new('RGBA', (220, 190), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    if click:
        d.rounded_rectangle((60, 8, 160, 142), 46, fill=(38, 40, 44, 235), outline=(190, 190, 190, 255), width=3)
        xs = {1: (64, 92), 2: (96, 124), 3: (128, 156)}[click]
        d.rounded_rectangle((xs[0], 14, xs[1], 70), 12, fill=(255, 196, 40, 255))
        for x in (94, 126):
            d.line((x, 10, x, 74), fill=(190, 190, 190, 255), width=2)
        d.line((62, 74, 158, 74), fill=(190, 190, 190, 255), width=2)
        d.text((110, 168), label, font=font(20), fill=(225, 225, 225, 255), anchor='mm')
    else:
        size = 40
        while size > 16 and font(size).getlength(label) > 180:
            size -= 2
        w = max(84, font(size).getlength(label) + 34)
        d.rounded_rectangle((110 - w / 2, 56, 110 + w / 2, 144), 12, fill=(70, 72, 78, 235))
        d.rounded_rectangle((110 - w / 2 + 7, 60, 110 + w / 2 - 7, 130), 9, fill=(38, 40, 44, 255), outline=(150, 150, 150, 255), width=2)
        d.text((110, 95), label, font=font(size), fill=(240, 240, 240, 255), anchor='mm')
    return im


def ease(t):
    return t * t * (3 - 2 * t)


def view_at(t):
    k = views[0][2] if views else 1.0
    for a, b, k0, k1 in views:
        if a > t:
            break
        k = k0 + (k1 - k0) * min(1.0, (t - a) / (b - a))
    return scaled(k)


silent = out + '.video.mp4'
enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '1920x1080',
                        '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-threads', '4',
                        '-pix_fmt', 'yuv420p', '-movflags', '+faststart', silent], stdin=subprocess.PIPE)
frames = round(TOTAL * FPS)
i = 0
label = None          # (label, click, shown until)
ring = None           # (start, position in the window, size of the window)
last_key, last_bytes = None, None
for n in range(frames):
    t = n / FPS
    while i < len(shots) and shots[i][0] <= t + 1e-6:
        st, img, lab, click = shots[i]
        last_img = img
        if lab:
            label = (lab, click, st + 1.1)
        if click:
            p = pointer_of(img)
            if p:
                ring = (st, p)
        i += 1
    rect = view_at(t)
    lab = label[:2] if label and t < label[2] else None
    phase = None
    if ring and t - ring[0] < .45:
        phase = int((t - ring[0]) * FPS)
    key = (last_img, tuple(round(v, 2) for v in rect), lab, phase)
    if key != last_key:
        src = big(last_img)
        if phase is not None:
            src = src.copy()
            d = ImageDraw.Draw(src)
            cx = 680 + ring[1][0] * 4.5
            cy = 120 + ring[1][1] * 4.5
            r = 18 + phase * 7
            d.ellipse((cx - r, cy - r, cx + r, cy + r), outline=(255, 196, 40), width=max(3, 12 - phase))
        box = (rect[0] * 2 + 200, rect[1] * 2 + 120, (rect[0] + rect[2]) * 2 + 200, (rect[1] + rect[3]) * 2 + 120)
        frame = src.resize((1920, 1080), Image.BICUBIC, box=box, reducing_gap=2.0)
        if lab:
            b = badge(*lab)
            frame.paste(b, (1690, 860), b)
        last_key, last_bytes = key, frame.tobytes()
    enc.stdin.write(last_bytes)
    if n % 1500 == 0:
        print(f'frame {n}/{frames}', flush=True)
enc.stdin.close()
if enc.wait():
    raise SystemExit('video encode failed')

# ---- sound --------------------------------------------------------------
mix = out + '.voice.wav'
params = wav(audio[0][1])[1]
rate, width, ch = params.framerate, params.sampwidth, params.nchannels
buf = bytearray(round(frames / FPS * rate) * width * ch)
for at, cid in audio:
    raw = wav(cid)[2]
    a = round(at * rate) * width * ch
    buf[a:a + len(raw)] = raw
with wave.open(mix, 'wb') as w:
    w.setnchannels(ch)
    w.setsampwidth(width)
    w.setframerate(rate)
    w.writeframes(bytes(buf[:round(frames / FPS * rate) * width * ch]))
base = 'pan=stereo|c0=c0|c1=c0,loudnorm=I=-16.7:TP=-2.0:LRA=8'
r = subprocess.run(['ffmpeg', '-hide_banner', '-nostdin', '-i', mix, '-af', base + ':print_format=json', '-f', 'null', '-'],
                   capture_output=True, text=True, check=True)
m = json.loads(re.findall(r'\{[^{}]+\}', r.stderr)[-1])
second = (f"{base}:measured_I={m['input_i']}:measured_LRA={m['input_lra']}:measured_TP={m['input_tp']}"
          f":measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true")
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-nostdin', '-i', silent, '-i', mix, '-map', '0:v', '-map', '1:a', '-c:v', 'copy',
                '-af', second, '-c:a', 'aac', '-b:a', '160k', '-ar', '48000', '-t', f'{frames / FPS:.3f}',
                '-movflags', '+faststart', out], check=True)
os.remove(silent)
os.remove(mix)
print('wrote', out)
