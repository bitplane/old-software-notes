#!/usr/bin/env python3
"""cut.py take.mkv take.log ffmpeg.log voice/ OUT.mp4 - camera moves and narration over the screen capture."""
import sys, json, wave, subprocess, re
import numpy as np
from PIL import Image
rec, logf, fflog, vdir, out = sys.argv[1:6]
FPS = 30; OW, OH = 1920, 1080
CAM = dict(full=(0,0,800,600), sizebox=(60,0,720,405), work=(0,130,700,394), patio=(245,215,480,270),
           sbox=(0,0,640,360), yard=(188,148,612,344), dlg=(100,160,600,338), restext=(131,185,540,304),
           insp=(117,143,560,315), est=(77,58,640,360), estlow=(77,176,640,360), v3d=(0,66,800,450), big3d=(188,122,590,332))
dur = json.load(open(vdir + '/dur.json'))
ev = [(float(a), b, c) for a, b, c in (l.rstrip('\n').split('\t') for l in open(logf))]
t0 = float(open(fflog).read())

def frames():
    p = subprocess.Popen(['nice', 'ffmpeg', '-v', 'error', '-threads', '2', '-i', rec, '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
    n = 800*600*3
    while True:
        b = p.stdout.read(n)
        if len(b) < n: break
        yield b
    p.wait()
def drawn(a):    # the tree and the roof are drawn last in each step of Over a Day: are both there?
    im = a.reshape(600, 800, 3).astype(np.int16)
    def own(c):      # share of pixels that are not plain lawn, black or white
        r, g, b = c[..., 0], c[..., 1], c[..., 2]
        return 1 - float((((r + g + b) < 30) | ((r + g + b) > 735) | ((r == 0) & (g == 170) & (b == 85))).mean())
    def white(c): return float(((c[..., 0] > 240) & (c[..., 1] > 240) & (c[..., 2] > 240)).mean())
    def black(c): return float((c.sum(axis=2) < 30).mean())
    return (own(im[305:355, 275:325]) > .33 and own(im[300:390, 480:590]) > .9 and white(im[346:360, 411:426]) > .5   # table: drawn last
            and white(im[482:494, 230:620]) < .05 and black(im[190:490, 230:630]) > .045)                              # not half cleared, shadows there
moved = []; done_ = []; prev = None; last = None
for b in frames():
    a = np.frombuffer(b, np.uint8)
    moved.append(0 if prev is None else int(np.count_nonzero(a != prev))); prev = a; last = b
    done_.append(drawn(a))
total = len(moved)

says = [(t - t0, c) for t, k, c in ev if k == 'say']
tend = [t - t0 for t, k, c in ev if k == 'end'][0]
rest = [(t, c) for t, c in says]
start = rest[0][0] - .6
A = .6 + dur['hook'] + .5 + dur['intro'] + .5          # opening over the finished yard
knots = [(start, A)]                                   # (capture s, film s)
def add(src):
    s0, o0 = knots[-1]
    if src > s0: knots.append((src, o0 + src - s0))
for (v, c), nxt in zip(rest, rest[1:] + [(tend, None)]):
    g0, g1 = v + dur[c] + .3, nxt[0]
    if nxt[1] and g1 - g0 > 3.2:                       # a long wait with nothing said: play it faster
        add(g0 + .6); knots.append((g1, knots[-1][1] + 2.4)); print('faster after', c, round(g1 - g0, 1))
add(tend)
ks, ko = [a for a, b in knots], [b for a, b in knots]
o_of = lambda s: float(np.interp(s, ks, ko))
length = ko[-1] + 1.0
cues = [(.6, 'hook'), (.6 + dur['hook'] + .5, 'intro')] + [(o_of(v), c) for v, c in rest]
cams = [(o_of(t - t0), c) for t, k, c in ev if k == 'cam']

def ease(u): u = min(1, max(0, u)); return u*u*(3 - 2*u)
def rect(t):
    r = np.array(CAM['full'], float)
    for tc, name in cams:
        if t < tc: break
        r = r + (np.array(CAM[name], float) - r) * ease((t - tc) / .8)
    return r
def render(big, r):
    x, y, w, h = r
    ow = min(OW, int(round(OH * w / h / 2)) * 2)
    im = big.resize((ow, OH), Image.BILINEAR, box=(x*3, y*3, (x+w)*3, (y+h)*3))
    if ow == OW: return im.tobytes()
    c = Image.new('RGB', (OW, OH), (0, 0, 0)); c.paste(im, ((OW - ow)//2, 0)); return c.tobytes()
up = lambda b: Image.frombytes('RGB', (800, 600), b).resize((2400, 1800), Image.NEAREST)

sr = wave.open(vdir + '/hook.wav').getframerate()
track = np.zeros(int(length*sr) + sr); lastv = 0
for t, c in cues:
    w = wave.open(vdir + '/' + c + '.wav'); a = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(float)
    i = max(int(t*sr), lastv + int(.2*sr))
    if i - int(t*sr) > int(.3*sr): print('late', c, (i - int(t*sr))/sr)
    track[i:i+len(a)] += a; lastv = i + len(a)
length = max(length, lastv/sr + 2.2)
track = np.resize(np.concatenate([track, np.zeros(int(4*sr))]), int(round(length*sr)))
with wave.open(out + '.voice.wav', 'wb') as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes(np.clip(track, -32768, 32767).astype(np.int16).tobytes())
json.dump(cues, open(out + '.cues.json', 'w'))

nout = int(round(length*FPS))
src_t = [float(np.interp(o/FPS, ko, ks)) if o/FPS >= A else None for o in range(nout)]
want = [None if s is None else min(total - 1, max(0, int(round(s*FPS)))) for s in src_t]
rects = [rect(o/FPS) for o in range(nout)]
# the day animation: show only finished steps, so the picture does not flash
day = o_of([v for v, c in rest if c == 'day'][0]); young = o_of([v for v, c in rest if c == 'young'][0])
good = None
first = next((o for o in range(int(day*FPS), int(young*FPS)) if want[o] is not None and moved[want[o]] > 20000), None)
if first is not None:
    held = want[first - 1]; states = 0
    good = [i for i in range(total) if done_[i]]
    for o in range(first, int(young*FPS) - 30):
        j = np.searchsorted(good, want[o], 'right') - 1
        if good[j] > held:
            states += sum(moved[held+1:good[j]+1]) > 1500
            held = good[j]
        want[o] = held
    print('animation from %.1f s, %d changes of picture' % (first/FPS, states))
# opening: the finished yard, a slow push toward the table and tree, and back
big3 = np.array(CAM['big3d'], float); close = np.array((230, 135, 440, 247.5))
for o in range(nout):
    if want[o] is None:
        t = o/FPS
        rects[o] = big3 + (close - big3) * ((t/(A*.6)) if t < A*.6 else max(0, 1 - (t - A*.6)/(A*.4)))
# gentle breathing where nothing moves for a while
busy = [True]*nout
for o in range(1, nout):
    if want[o] is not None and want[o-1] is not None:
        busy[o] = sum(moved[want[o-1]+1:want[o]+1]) > 1500 or bool(np.abs(rects[o] - rects[o-1]).max() > .3)
o = 0
while o < nout:
    if busy[o] or want[o] is None: o += 1; continue
    e = o
    while e < nout and not busy[e]: e += 1
    if e - o > 2.2*FPS:
        for j in range(o, e):
            z = 1 - .06*np.sin(np.pi*(j - o)/(e - o)); x, y, w, h = rects[j]
            rects[j] = np.array((x + w*(1 - z)/2, y + h*(1 - z)/2, w*z, h*z))
    o = e

enc = subprocess.Popen(['nice', '-n', '10', 'ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '%dx%d' % (OW, OH), '-r', str(FPS), '-i', '-',
    '-i', out + '.voice.wav', '-af', 'loudnorm=I=-15.7:TP=-2.5:LRA=11', '-ar', '48000', '-c:a', 'aac', '-b:a', '160k',
    '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-pix_fmt', 'yuv420p', '-threads', '4', '-movflags', '+faststart', '-shortest', out], stdin=subprocess.PIPE)
fin = up(last); src = frames(); idx = -1; cur = None; key = None; data = None
for o in range(nout):
    r = rects[o]
    if want[o] is None:
        data = render(fin, r)
    else:
        while idx < want[o]: cur = next(src); idx += 1
        kk = (idx, tuple(np.round(r, 2)))
        if kk != key: data = render(up(cur), r); key = kk
    enc.stdin.write(data)
enc.stdin.close(); enc.wait()
print('length %.1f s, %d frames, capture %d frames' % (length, nout, total))
print(' '.join('%s %.1f;' % (c, t) for t, c in cues))
