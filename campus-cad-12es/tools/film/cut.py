#!/usr/bin/env python3
"""cut.py OUT.mp4 [FROM_CUE TO_CUE] - puts the take, the camera and the spoken lines together, 1920x1080 at 30 a second."""
import json, re, subprocess, sys, wave
from array import array
from PIL import Image
from camera import CAM, OPENING, WIDE
W = __file__.rsplit('/', 2)[0] + '/'
SRC, FPS, DARK = 71.47, 30, 26
SKIP_SHOWN = .35                       # of a stretch left out, this much stays, in seconds
out = sys.argv[1]; part = sys.argv[2:4]
d = json.load(open(W + 'takes/take.json')); marks = d['marks']; skips = [s for s in d['skips'] if s[1] - s[0] > SRC * SKIP_SHOWN * 1.5]
skips = [(a + int(SRC * SKIP_SHOWN / 2), b - int(SRC * SKIP_SHOWN / 2)) for a, b in skips]
def ease(u): u = min(1, max(0, u)); return u * u * (3 - 2 * u)
def camera(keys, start, t):
    """keys: [(seconds, view[, seconds the move takes])]; start: the view before the first"""
    v = start
    for k in keys:
        at, to = k[0], k[1]; dur = k[2] if len(k) > 2 else .9
        if t < at: break
        e = ease((t - at) / dur) if dur else 1
        v = tuple(a + (b - a) * e for a, b in zip(v, to))
    return v
def wav(i):
    w = wave.open('%swav/%s.wav' % (W, i)); assert w.getnchannels() == 1 and w.getsampwidth() == 2
    return w.getframerate(), array('h', w.readframes(w.getnframes()))
plan = []; voices = []; total = 0       # plan: (source frame, view) for every picture
def lay(cue, n, source, keys, start):
    global total
    voices.append((cue, total))
    for k in range(n): plan.append((source(k / FPS), camera(keys, start, k / FPS)))
    total += n; return camera(keys, start, n / FPS)
view = OPENING[0][1][0][1]
for cue, keys in OPENING:
    r, s = wav(cue); view = lay(cue, round((len(s) / r + .5) * FPS), lambda t: -1, keys, view)
view = WIDE; first = True
for (cue, a), (_, b) in zip(marks, marks[1:]):
    inside = [s for s in skips if s[0] >= a and s[1] <= b]
    n = round((b - a - sum(y - x for x, y in inside)) / SRC * FPS)
    def source(t, a=a, b=b, inside=inside):
        f = a + t * SRC
        for x, y in inside:
            if f >= x: f += y - x
        return min(int(f), b - 1)
    view = lay(cue, n, source, CAM.get(cue, []), view)
if part:
    pos = dict(voices); order = [c for c, _ in voices]; p0 = pos[part[0]]; i = order.index(part[1]); p1 = voices[i + 1][1] if i + 1 < len(voices) else total
    plan = plan[p0:p1]; voices = [(c, p - p0) for c, p in voices if p0 <= p < p1]; total = p1 - p0
with open(W + 'timeline.tsv', 'w') as f:
    for c, p in voices: f.write('%s\t%.2f\n' % (c, p / FPS))
print('pictures', total, 'seconds', total / FPS, flush=True)
# sound
rate = wav(voices[0][0])[0]; mix = array('h', [0]) * round(total / FPS * rate); end = 0
for c, p in voices:
    r, s = wav(c); assert r == rate; at = round((p / FPS + .08) * rate)
    if at < end: print('lines overlap at', c, (end - at) / rate)
    s = s[:max(0, len(mix) - at)]; mix[at:at + len(s)] = s; end = at + len(s)
with wave.open(W + 'mix.wav', 'wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(rate); w.writeframes(mix.tobytes())
filt = 'pan=stereo|c0=c0|c1=c0,loudnorm=I=-16.5:TP=-3:LRA=6'
rep = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', W + 'mix.wav', '-af', filt + ':print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr
m = json.loads(re.findall(r'\{[^{}]+\}', rep)[-1])
filt += ':measured_I=%s:measured_LRA=%s:measured_TP=%s:measured_thresh=%s:offset=%s:linear=true' % (m['input_i'], m['input_lra'], m['input_tp'], m['input_thresh'], m['target_offset'])
# pictures
def canvas(raw):
    c = Image.new('L', (840, 400), DARK); c.paste(Image.frombytes('L', (640, 400), raw), (100, 0))
    return c.resize((2520, 1200), Image.NEAREST)
def pictures():
    dec = subprocess.Popen(['nice', '-n', '10', 'ffmpeg', '-v', 'error', '-threads', '2', '-i', W + 'takes/take.avi', '-fps_mode', 'passthrough', '-pix_fmt', 'gray', '-f', 'rawvideo', '-'], stdout=subprocess.PIPE, bufsize=1 << 22)
    at = -1; raw = None
    last = canvas(open(W + 'last.gray', 'rb').read()); key = None; pic = None; cv = None; cvn = None
    for n, v in plan:
        if n >= 0:
            while at < n: raw = dec.stdout.read(256000); at += 1; assert len(raw) == 256000, 'take ends at %d' % at
        if (n, v) != key:
            if cvn != n: new = last if n < 0 else canvas(raw); cv, cvn = new, n
            cx, cy, wd = v; hg = wd * 9 / 16; cx += 100
            x = min(max(cx - wd / 2, 0), 840 - wd); y = min(max(cy - hg / 2, 0), 400 - hg)
            pic = cv.resize((1920, 1080), Image.BILINEAR, box=(x * 3, y * 3, (x + wd) * 3, (y + hg) * 3), reducing_gap=None).tobytes(); key = (n, v)
        yield pic
    dec.kill()
need = marks[-1][1] - 5
last = subprocess.run(['ffmpeg', '-v', 'error', '-i', W + 'takes/take.avi', '-vf', "select='eq(n,%d)'" % need, '-frames:v', '1', '-pix_fmt', 'gray', '-f', 'rawvideo', '-'], capture_output=True).stdout
assert len(last) == 256000; open(W + 'last.gray', 'wb').write(last)
enc = subprocess.Popen(['nice', '-n', '10', 'ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'gray', '-s', '1920x1080', '-r', '30', '-i', '-', '-i', W + 'mix.wav',
    '-map', '0:v', '-map', '1:a', '-map_metadata', '-1', '-vf', 'scale=out_range=tv,format=yuv420p', '-c:v', 'libx264', '-threads', '4', '-preset', 'veryfast', '-crf', '17', '-g', '150',
    '-color_range', 'tv', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-af', filt, '-ar', '48000', '-c:a', 'aac', '-b:a', '160k', '-movflags', '+faststart', out], stdin=subprocess.PIPE)
for i, p in enumerate(pictures()):
    enc.stdin.write(p)
    if i % 1500 == 0: print(i, flush=True)
enc.stdin.close(); sys.exit(enc.wait())
