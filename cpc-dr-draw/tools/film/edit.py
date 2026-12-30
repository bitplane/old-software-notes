#!/usr/bin/env python3
# edit.py TAKE SCRIPT VOICEDIR OUT.mp4 : cut the recorded screens to the narration.
# TAKE has events.log and f/FRAME.png (every changed screen, frame numbers at 50 a second).
import sys, os, bisect, subprocess, wave
import numpy as np
from PIL import Image
take, script, vdir, out = sys.argv[1:5]
FPS = 30; W, H = 1920, 1080
lines = [l.rstrip('\n').split('|', 1) for l in open(script) if '|' in l]
frames = sorted(int(f[:-4]) for f in os.listdir(take + '/f') if f.endswith('.png'))
cues = {}; order = []
for l in open(take + '/events.log'):
    p = l.rstrip('\n').split('\t')
    if len(p) > 1 and p[1].startswith('M '): cues[p[1][2:]] = int(p[0]); order.append(p[1][2:])
def shown(F): return frames[max(0, bisect.bisect_right(frames, F) - 1)]
def dur(n):
    with wave.open('%s/%s.wav' % (vdir, n)) as w: return w.getnframes() / w.getframerate()

# camera rectangles: centre x, centre y, width, in the 768x272 screen (lines count double)
F = (384, 134, 696); FIN = (384, 119, 690)
def Z(x, y, w): return (x, y, w)
# zoom only where nothing drawn so far gets cut: the wheel alone, or the wheel with the first name
WHEEL = Z(384,150,470); LEFT = Z(290,140,540)
CAM = {
 'peas_q': [(0, F), (.74, WHEEL)], 'peas_q_style': [(0, F), (.72, WHEEL)],
 'corn_q': [(0, F)], 'corn_q_style': [(0, F), (.7, WHEEL)],
 'squash_q': [(0, F), (.7, WHEEL)], 'squash_q_style': [(0, F), (.7, WHEEL)],
 'roots_q': [(0, F)], 'roots_q_style': [(0, F), (.6, WHEEL)],
 'peas': [(0, F), (.6, LEFT)], 'peas_style': [(0, F)], 'peas_scale': [(0, F), (.75, LEFT)],
 'output': [(0, F), (.55, FIN)],
}
MOVE = {'open': (Z(384,119,724), Z(384,119,640)), 'intro': (Z(384,119,640), Z(384,119,716)),
        'why': (Z(384,119,716), Z(384,119,640)), 'end': (Z(384,119,724), Z(384,119,645))}

# the finished picture, as the program draws it from the saved file
final = shown(cues['outdone'] - 1)

# which frames belong to the hand: arrow keys, PICK/DONE and typing. The rest is the machine thinking.
steps = [(int(l.split('\t')[0]), l.rstrip('\n').split('\t')[1]) for l in open(take + '/events.log') if '\t' in l and not l.split('\t')[1].startswith(('quiet', 'load'))]
stepf = [s[0] for s in steps]
def hand(F):
    j = bisect.bisect_right(stepf, F - 1) - 1
    op = steps[max(0, j)][1]
    return op.startswith('K ') and any(c in op for c in '←→↑↓')
def timeline(a, b, want):
    """(time, frame) list for emulated frames a..b fitted to about `want` seconds"""
    ch = frames[bisect.bisect_right(frames, a):bisect.bisect_left(frames, b)]
    pts = [a] + ch + [b]
    g = []; h = []
    for i in range(len(pts) - 1):
        x = (pts[i+1] - pts[i]) / 50
        mv = x <= .2 and hand(pts[i+1])
        h.append(mv); g.append(x if mv else min(x, .3))
    M = sum(x for x, m in zip(g, h) if m); O = sum(g) - M
    kO = max(min((want - M) / max(O, .01), 4.0), .07)          # the machine's redraws: as fast as needed
    kM = max(min((want - O*kO) / max(M, .01), 1.8), 1 / 2.4)   # the hand: never silly fast
    t = 0; res = []
    for p, x, m in zip(pts[:-1], g, h): res.append((t, shown(p))); t += x * (kM if m else kO)
    res.append((t, shown(b - 1)))
    print('   moves %.1f redraw %.1f -> %.1f' % (M, O, t))
    return res, t

segs = []
for n, text in lines:
    v = dur(n)
    if n in ('open', 'intro', 'why', 'end'):
        fr = final
        d = v + (.5 if n != 'end' else 2.0)
        segs.append((n, v, d, [(0, fr)]))
    else:
        names = [order[i+1] for i in range(len(order)-1) if order[i] == n]
        a = cues[n]; b = cues[names[0]]
        if n == 'output': b = cues['outdone'] - 2
        tl, act = timeline(a, b, v + .3)
        d = max(act, v + .3)
        lead = min((d - act) * .5, 2.5)
        tl = [tl[0]] + [(t + lead, fr) for t, fr in tl[1:]]
        if d - act > 1: print('hold %s %.1f' % (n, d - act))
        segs.append((n, v, d, tl))
        if d - v > 2: print('slack %s %.1f' % (n, d - v))

if os.environ.get('DRY'):
    print('total', sum(x[2] for x in segs)); sys.exit()
def lerp(p, q, u):
    u = max(0, min(1, u)); u = u*u*(3-2*u)
    return tuple(a + (b - a) * u for a, b in zip(p, q))

cache = {}
def load(fr):
    if fr not in cache:
        if len(cache) > 40: cache.clear()
        cache[fr] = Image.open('%s/f/%06d.png' % (take, fr)).convert('RGB').resize((1536, 1088), Image.NEAREST)
    return cache[fr]
def render(fr, rect):
    cx, cy, w = rect; h = w * H / W / 2
    x0 = min(max(cx - w/2, 0), 768 - w); y0 = min(max(cy - h/2, 0), 272 - h)
    return load(fr).resize((W, H), Image.BILINEAR, box=(x0*2, y0*4, (x0+w)*2, (y0+h)*4)).tobytes()

enc = subprocess.Popen(['nice', '-n', '10', 'ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '1920x1080', '-r', '30', '-i', '-',
    '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-pix_fmt', 'yuv420p', '-threads', '4', out + '.v.mp4'], stdin=subprocess.PIPE)
rate = 44100; audio = []; clock = 0; nf = 0; cam = FIN; lastkey = None; buf = None
for n, v, d, tl in segs:
    start = nf; count = round((clock + d) * FPS) - start; clock += d
    times = [t for t, _ in tl]; begin = cam
    keys = CAM.get(n, [(0, F)])
    for i in range(count):
        t = i / FPS; fr = tl[max(0, bisect.bisect_right(times, t) - 1)][1]
        if n in MOVE: cam = lerp(MOVE[n][0], MOVE[n][1], t / d)
        else:
            u = t / d; prev = begin; rect = begin
            for j, (at, r) in enumerate(keys):
                if u >= at:
                    rect = lerp(prev, r, (t - at*d) / .9); prev = r
            cam = rect
        key = (fr, tuple(round(c, 2) for c in cam))
        if key != lastkey: buf = render(fr, cam); lastkey = key
        enc.stdin.write(buf); nf += 1
    print('%-16s at %6.1f  voice %4.1f  lasts %4.1f' % (n, start / FPS, v, count / FPS))
    audio.append((start / FPS + .12, '%s/%s.wav' % (vdir, n)))
enc.stdin.close(); enc.wait()
total = nf / FPS
cmd = ['ffmpeg', '-v', 'error', '-y']
for _, f in audio: cmd += ['-i', f]
fc = ''.join('[%d:a]aresample=48000,adelay=%d:all=1[a%d];' % (i, int(s*1000), i) for i, (s, _) in enumerate(audio))
fc += ''.join('[a%d]' % i for i in range(len(audio)))
fc += 'amix=inputs=%d:normalize=0,apad,atrim=0:%.4f,loudnorm=I=-14.6:TP=-2.5:LRA=11,volume=0.9dB,aresample=48000[a]' % (len(audio), total)
subprocess.run(cmd + ['-filter_complex', fc, '-map', '[a]', '-ac', '2', out + '.a.wav'], check=True)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', out + '.v.mp4', '-i', out + '.a.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-t', '%.4f' % total, '-movflags', '+faststart', out], check=True)
print('total %.1f s' % total)
