#!/usr/bin/env python3
"""edit.py TAKE.avi TAKE.log VOICEDIR OUT.mp4  - cuts the film from one take.
Waits are squeezed, the revolve and the hidden-line removal run as time-lapse, the pointer's hops are redrawn as smooth
travel with the program's own arrow or crosshair, each view is zoomed to what is being talked about, voices laid on top."""
import sys, os, io, json, re, wave, struct, subprocess
from pathlib import Path
import numpy as np
from PIL import Image
sys.path.insert(0, str(Path(__file__).parent))
exec(open(Path(__file__).parent / 'emu.py').read().split('class Emu')[0])
take, logf, vdir, out = sys.argv[1], sys.argv[2], Path(sys.argv[3]), sys.argv[4]
SRC, FPS = 71.0, 30
avi = Avi(take); avi.n()
ev = [json.loads(l) for l in open(logf)]
NF = len(avi.idx)
cache = {}
def raw(i): return avi.png(max(0, min(NF - 1, i)))
def pic(i):
    b = raw(i)
    if b not in cache:
        if len(cache) > 400: cache.clear()
        cache[b] = np.array(Image.open(io.BytesIO(b)).convert('L'))
    return cache[b]
def vlen(c):
    w = wave.open(str(vdir / f'{c}.wav')); return w.getnframes() / w.getframerate()

# pointer
DATA = [0x0000,0x4000,0x6000,0x7000,0x7800,0x7C00,0x7E00,0x7F00,0x7F80,0x7C00,0x6C00,0x4600,0x0600,0x0300,0x0300,0x0000]
MASK = [0xC000,0xE000,0xF000,0xF800,0xFC00,0xFE00,0xFF00,0xFF80,0xFFC0,0xFFE0,0xFE00,0xEF00,0xCF00,0x8780,0x0780,0x0380]
SX0, SX1, SY0, SY1 = 133, 636, 46, 377
def insheet(x, y): return SX0 <= x < SX1 and SY0 <= y < SY1
def arrow(img, x, y):
    for r in range(16):
        for c in range(16):
            bit = 0x8000 >> c
            if MASK[r] & bit and 0 <= y + r < 400 and 0 <= x + c < 640:
                img[y + r, x + c] = 0 if DATA[r] & bit else 255
def crosslines(a, b):
    """rows and columns of the sheet that are dark in a and not in b: a's full crosshair"""
    da = (a[SY0:SY1, SX0:SX1] < 128); db = (b[SY0:SY1, SX0:SX1] < 128)
    rows = np.where(da.mean(1) - db.mean(1) > .5)[0] + SY0
    cols = np.where(da.mean(0) - db.mean(0) > .5)[0] + SX0
    return rows, cols
def travel_frames(A, B, p0, p1, dur):
    n = max(1, round(dur * FPS))
    x0, y0 = map(round, p0); x1, y1 = map(round, p1)
    c = A.copy()
    ra, ca = crosslines(A, B); rb, cb = crosslines(B, A)
    for r in ra: c[r, SX0:SX1] = B[r, SX0:SX1]
    for q in ca: c[SY0:SY1, q] = B[SY0:SY1, q]
    if abs(x1 - x0) > 30 or abs(y1 - y0) > 34:
        ys, xs = slice(max(0, y0 - 16), y0 + 28), slice(max(0, x0 - 16), x0 + 26)
        c[ys, xs] = B[ys, xs]
    cross = len(ra) + len(ca) + len(rb) + len(cb) > 0
    res = []
    for i in range(n):
        t = (i + 1) / n; t = t * t * (3 - 2 * t)
        x, y = round(x0 + (x1 - x0) * t), round(y0 + (y1 - y0) * t)
        f = c.copy()
        if cross and insheet(x, y):
            f[y, SX0:SX1] = 255 - f[y, SX0:SX1]; f[SY0:SY1, x] = 255 - f[SY0:SY1, x]
        else: arrow(f, x, y)
        res.append(f)
    return res

# cues and events
cues = {}; order = []
for i, e in enumerate(ev):
    if e['a'] == 'cue': order.append(e['c']); cues[e['c']] = e['f']
order.remove('end'); END = cues['end']
starts = [cues[c] for c in order] + [END]

def segments(s, e):
    """source range as a list of ('src', first, last) / ('travel', A, B, p0, p1) / ('wait', f0, f1)"""
    res = []; cur = s; j = 0; home = None; last = (320, 200)
    for k, x in enumerate(ev):
        f = x['f']
        if x['a'] == 'move1' and f < s: last = (x['x'], x['y'])
        if f < s or f >= e: continue
        a = x['a']
        if a in ('move0', 'home0', 'wait0') and f > cur and home is None: res.append(('src', cur, f)); cur = f
        if a == 'home0': home = (f, last)
        elif a == 'move1':
            if home: A, p0, home = home[0] - 1, home[1], None
            else:
                m0 = next(y for y in ev[k::-1] if y['a'] == 'move0'); A, p0 = m0['f'] - 1, (x['x0'], x['y0'])
            res.append(('travel', A, f - 1, p0, (x['x'], x['y']))); last = (x['x'], x['y']); cur = f
        elif a == 'wait1':
            w0 = next(y for y in ev[k::-1] if y['a'] == 'wait0'); res.append(('wait', w0['f'], f)); cur = f
    if e > cur: res.append(('src', cur, e))
    return res

def items(seg):
    """-> list of [frames-or-source-index, seconds, kind]; kind: p = a pause that may be lengthened"""
    res = []
    for g in seg:
        if g[0] == 'src':
            i = g[1]
            while i < g[2]:
                b = raw(i); j = i + 1
                while j < g[2] and raw(j) == b: j += 1
                n = j - i
                res.append([i, min(n / SRC, .35) if n > 25 else n / SRC, 'p' if n > 25 else '']); i = j
        elif g[0] == 'travel':
            _, A, B, p0, p1 = g
            d = ((p1[0] - p0[0]) ** 2 + (p1[1] - p0[1]) ** 2) ** .5
            res.append([('travel', A, B, p0, p1), min(.3 + d / 650, .95), 't'])
        else: res.append([('wait', g[1], g[2]), 0, 'w'])
    return res

def total(it): return sum(x[1] for x in it)
def stretch(it, D):
    A = total(it)
    if D > A:
        p = [x for x in it if x[2] == 'p'] or [it[-1]]
        # half of the spare time spread over the pauses, half kept on the finished step
        extra = D - A
        for x in p: x[1] += extra * .6 / len(p)
        it[-1][1] += extra * .4
    return it

FULL = (-35.6, 0, 711.1)
SHEET = (128, 88, 512)
ICONS = (0, 0, 400)
CALC = (0, 0, 569)
ENTRY = (70, 90, 500)
ZOOM = {  # cue: [(fraction of the block, view)]
 '02a': [(0, FULL)], '02b': [(0, (0, 30, 640))], '02c': [(0, (0, 30, 640))], '02d': [(0, (0, 30, 640)), (.75, FULL)],
 '03a': [(0, ICONS)], '03b': [(0, (0, 60, 520)), (.55, ENTRY)], '03c': [(0, ENTRY), (.8, FULL)], '03d': [(0, ICONS), (.3, FULL)],
 '04a': [(0, (0, 0, 320)), (.55, FULL)], '04b': [(0, FULL)],
 '05a': [(0, ICONS), (.7, ENTRY)], '05b': [(0, ENTRY)], '05c': [(0, ENTRY)], '05d': [(0, ENTRY)], '05e': [(0, ENTRY)],
 '06a': [(0, (0, 30, 360))], '06b': [(0, CALC)], '06c': [(0, CALC)], '06d': [(0, (0, 140, 420)), (.6, FULL)], '06e': [(0, ENTRY), (.85, FULL)],
 '07b': [(0, SHEET), (.3, (310, 135, 330))],
 '08b': [(0, SHEET)], '09a': [(0, (0, 0, 360)), (.45, SHEET)], '09b': [(0, ICONS), (.3, CALC)],
 '09c': [(0, ICONS), (.2, ENTRY), (.82, (128, 130, 440))], '09d': [(0, ICONS), (.15, ENTRY), (.75, (128, 100, 500))],
 '10a': [(0, ICONS), (.25, FULL), (.75, (130, 150, 440))],
 '11a': [(0, (0, 0, 420)), (.5, (110, 90, 420)), (.82, SHEET)], '11b': [(0, SHEET)], '12a': [(0, (0, 0, 440)), (.25, (65, 20, 520)), (.8, SHEET)], '11c': [(0, SHEET), (.4, FULL)],
}

blocks = []   # (items, [(voice, offset)], zoomkeys [(second, view)])
def keys(c, D): return [(f * D, v) for f, v in ZOOM[c]]
# opening: the finished drawing
final = pic(cues['11a'] - 3)
for c, ks in (('01a', [(0, (128, 84, 512)), (.0, (150, 124, 462))]), ('01b', [(0, (150, 124, 462)), (.0, (132, 135, 420))]), ('01c', [(0, (132, 135, 420)), (.0, (128, 90, 512))])):
    D = vlen(c) + .7
    blocks.append(([[('still', cues['11a'] - 3), D, '']], [(c, .35)], ('drift', ks[0][1], ks[1][1])))

skip = set(); names = ['01a', '01b', '01c']
for idx, c in enumerate(order):
    if c in skip: continue
    s, e = starts[idx], starts[idx + 1]
    if c in ('06f', '08a'):
        if c == '06f': e = starts[idx + 2]; skip.add('07a'); vo = ['06f', '07w', '07a', '07c']
        else: vo = ['08a', '08w', '08x']
        it = items(segments(s, e))
        w = next(i for i, x in enumerate(it) if x[2] == 'w')
        pre, post = it[:w], it[w + 1:]
        if c == '06f':
            stretch(pre, max(total(pre), 1.2))
            V = sum(vlen(v) for v in vo) + 1.6
            it[w][1] = max(V - total(pre) - total(post), 15)
            off = [.3]
            for v in vo[:-1]: off.append(off[-1] + vlen(v) + .5)
        else:
            pre = stretch(pre, max(total(pre), vlen('08a') + .5))
            it[w][1] = max(vlen('08w') + vlen('08x') + 9, 24)
            off = [.3, total(pre) + 1.0, total(pre) + it[w][1] * .55]
        stretch(post, max(total(post), .5))
        it = pre + [it[w]] + post
        D = total(it)
        zk = [(0, FULL), (total(pre) + .5, SHEET)] if c == '06f' else [(0, ICONS), (total(pre) - .4, SHEET)]
        blocks.append((it, list(zip(vo, off)), zk)); names.append(c)
    else:
        it = items(segments(s, e))
        A, V = total(it), vlen(c) + 1.0
        if A > V + 1.5:     # a little faster where the hands are slower than the words
            f = max((V + 1.5) / A, .7)
            for x in it: x[1] *= f
        D = max(total(it), V)
        if c == '11c': D = max(D, V + 4)
        stretch(it, D)
        D = total(it); vo = [(c, .3)]
        for extra, after in (('10b', '10a'), ('11d', '11b')):
            if c == after:     # one more line over the finished step
                add = vlen(extra) + .8
                stretch_end = it[-1]; stretch_end[1] += add; vo.append((extra, D))
        blocks.append((it, vo, keys(c, D)))
        names.append(c)

# the export was filmed last but belongs right after the save
b = blocks.pop(names.index('12a')); names.remove('12a'); blocks.insert(names.index('11a') + 1, b)

def ease(t): t = min(1, max(0, t)); return t * t * (3 - 2 * t)
def lerp(a, b, t): return tuple(p + (q - p) * t for p, q in zip(a, b))
def view_at(zk, t, D, prev):
    if zk[0] == 'drift': return lerp(zk[1], zk[2], ease(t / D))
    v = prev
    for start, target in zk:
        if t >= start: v = lerp(v, target, ease((t - start) / .7))
    return v

PAD = 60; K = 4
rcache = {}
def render(img, view):
    key = (img.tobytes(), tuple(round(v, 2) for v in view))
    if key not in rcache:
        if len(rcache) > 60: rcache.clear()
        canvas = np.full((400 + 2 * PAD, 640 + 2 * PAD), 29, np.uint8); canvas[PAD:PAD + 400, PAD:PAD + 640] = img
        x, y, w = view; h = w * 9 / 16
        x = min(max(x, -PAD), 640 + PAD - w); y = min(max(y, -PAD), 400 + PAD - h)
        if w <= 640: x = min(max(x, 0), 640 - w); y = min(max(y, 0), 400 - h) if h <= 400 else y
        big = Image.fromarray(canvas).resize((canvas.shape[1] * K, canvas.shape[0] * K), Image.NEAREST)
        box = ((x + PAD) * K, (y + PAD) * K, (x + PAD + w) * K, (y + PAD + h) * K)
        rcache[key] = big.resize((1920, 1080), Image.BOX if w >= 480 else Image.BILINEAR, box=box).tobytes()
    return rcache[key]

tmp = Path(out).with_suffix('.video.mp4')
enc = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'gray', '-s', '1920x1080', '-r', str(FPS), '-i', '-',
    '-c:v', 'libx264', '-threads', '4', '-preset', 'medium', '-crf', '18', '-vf', 'scale=in_range=pc:out_range=tv,format=yuv420p', str(tmp)], stdin=subprocess.PIPE)
frame = 0; t0 = 0.0; voices = []; prev = FULL; timeline = []
for it, vo, zk in blocks:
    D = total(it)
    for v, off in vo:
        voices.append((v, t0 + off)); timeline.append((v, round(t0 + off, 2), round(t0 + off + vlen(v), 2)))
    # spans of the items on the block's own clock
    acc = []; a = 0
    for x in it: acc.append((a, a + x[1], x)); a += x[1]
    nf = round((t0 + D) * FPS) - frame; j = 0; last_key = None; view = prev
    for i in range(nf):
        t = (frame + i) / FPS - t0
        while j < len(acc) - 1 and t >= acc[j][1]: j += 1
        a0, a1, (what, d, kind) = acc[j]
        u = min(max((t - a0) / d, 0), .999) if d > 0 else 0
        if isinstance(what, int): img = pic(what)
        elif what[0] == 'still': img = pic(what[1])
        elif what[0] == 'wait': img = pic(int(what[1] + u * (what[2] - what[1])))
        else:
            if last_key != j:
                tf = travel_frames(pic(what[1]), pic(what[2]), what[3], what[4], d); last_key = j
            img = tf[min(int(u * len(tf)), len(tf) - 1)]
        view = view_at(zk, t, D, prev)
        enc.stdin.write(render(img, view))
    frame += nf; t0 += D; prev = view
enc.stdin.close(); assert enc.wait() == 0

# sound
w0 = wave.open(str(vdir / '01a.wav')); rate = w0.getframerate()
mix = np.zeros(round(frame / FPS * rate), np.int16); end = 0
for v, at in voices:
    w = wave.open(str(vdir / f'{v}.wav')); pcm = np.frombuffer(w.readframes(w.getnframes()), np.int16)
    i = round(at * rate); assert i >= end, (v, 'voices overlap'); mix[i:i + len(pcm)] = pcm[:len(mix) - i]; end = i + len(pcm)
mw = Path(out).with_suffix('.wav')
with wave.open(str(mw), 'wb') as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(rate); w.writeframes(mix.tobytes())
filt = 'pan=stereo|c0=c0|c1=c0,loudnorm=I=-16.4:TP=-3:LRA=7'
rep = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', str(mw), '-af', filt + ':print_format=json', '-f', 'null', '-'], capture_output=True, text=True, check=True).stderr
m = json.loads(re.findall(r'\{[^{}]+\}', rep)[-1])
filt += f":measured_I={m['input_i']}:measured_LRA={m['input_lra']}:measured_TP={m['input_tp']}:measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true"
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', str(tmp), '-i', str(mw), '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-af', filt,
    '-c:a', 'aac', '-b:a', '160k', '-ar', '48000', '-map_metadata', '-1', '-movflags', '+faststart', out], check=True)
tmp.unlink(); mw.unlink()
with open(Path(out).with_suffix('.timeline.tsv'), 'w') as f:
    for v, a, b in timeline: f.write(f'{v}\t{a}\t{b}\n')
print('length', round(frame / FPS, 2))
