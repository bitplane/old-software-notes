#!/usr/bin/env python3
"""cut.py TAKE.avi take.log voice/ OUT.mp4 - camera moves and narration over the DOSBox-X capture."""
import sys, json, wave, subprocess, os, numpy as np
from PIL import Image
avi, logf, vdir, out = sys.argv[1:5]
FPS = 30; OW, OH = 1920, 1080
CAM = dict(full=(0,0,640,480), setup=(96,16,448,252), colors=(0,0,544,306), calc=(0,0,480,270),
           list=(96,14,448,252), filebox=(96,20,448,252), textset=(0,0,576,324), symbols=(64,12,520,293),
           motto=(47,236,320,180), gnomon=(232,175,320,180), platedim=(20,252,400,225), enable=(0,0,640,480))
dur = json.load(open(os.path.join(vdir, 'dur.json')))
ev = [(float(a), b, c) for a, b, c in (l.rstrip('\n').split('\t') for l in open(logf))]
info = json.loads(subprocess.check_output(['ffprobe','-v','error','-select_streams','v','-show_entries','stream=r_frame_rate,width,height','-of','json',avi]))['streams'][0]
n, d = map(int, info['r_frame_rate'].split('/')); IFPS = n/d; W, H = info['width'], info['height']
assert (W, H) == (640, 480), (W, H)

def frames(scale=None):
    size = 640*480*3
    p = subprocess.Popen(['nice','ffmpeg','-v','error','-threads','2','-i',avi,'-f','rawvideo','-pix_fmt','rgb24','-'], stdout=subprocess.PIPE)
    while True:
        b = p.stdout.read(size)
        if len(b) < size: break
        yield b
    p.wait()

# how much each capture frame differs from the one before (cached beside the capture)
cache = avi + '.moved.npy'
if os.path.exists(cache) and os.path.getmtime(cache) >= os.path.getmtime(avi):
    moved = np.load(cache).tolist()
else:
    moved = []; prev = None
    for b in frames():
        a = np.frombuffer(b, np.uint8)[::21]
        moved.append(0.0 if prev is None else float(np.mean(np.abs(a.astype(int)-prev.astype(int)) > 24))); prev = a
    np.save(cache, np.array(moved))
total = len(moved)
# the capture runs at the host's pace; a dialog opening, logged as a camera cue, ties the two clocks
t0 = ev[0][0]; offs = []
for t, kd, c in ev:
    if kd == 'cam' and c in ('setup','colors','calc','list','textset','symbols','filebox'):
        h = t - t0; hit = [j for j in range(int((h+12)*IFPS), int((h+14)*IFPS)) if moved[j] > .04]
        if hit: offs.append(hit[0]/IFPS - h)
off = float(np.median(offs))
print('clock offset %.2f s from %d dialogs, spread %.2f' % (off, len(offs), max(offs)-min(offs)))
assert max(offs)-min(offs) < .4
def vt(t): return t - t0 + off

says = [(t, c) for t, kd, c in ev if kd == 'say']
tnew = [t for t, c in says if c == 'new'][0]; tend = [t for t, kd, _ in ev if kd == 'end'][0]
start = vt(tnew) - .3
A = .5 + dur['hook'] + .45 + dur['intro'] + .4                # opening over the finished drawing
end = min(vt(tend), (total-1)/IFPS, vt([t for t, c in says if c == 'outro'][0]) + dur['outro'] + 2.5)
# silences longer than 3 s are played faster, so that no quiet stretch is long
live = [(vt(t), c) for t, c in says if c not in ('hook', 'intro')]
knots = [(start, A)]                                          # (capture s, film s)
def add(src):
    s0, o0 = knots[-1]
    if src > s0: knots.append((src, o0 + src - s0))
for (v, c), nxt in zip(live, live[1:] + [(end, None)]):
    g0, g1 = v + dur[c] + .3, nxt[0] - .2
    if nxt[1] and g1 - g0 > 2.6:
        add(g0); knots.append((g1, knots[-1][1] + max(2.4, (g1-g0)/6)))
add(end)
ks, ko = [a for a, b in knots], [b for a, b in knots]
def o_of(src): return float(np.interp(src, ks, ko))
def s_of(o): return float(np.interp(o, ko, ks))
length = ko[-1]
cues = [(.5, 'hook'), (.5+dur['hook']+.45, 'intro')] + [(o_of(v), c) for v, c in live]
cams = [(o_of(vt(t)) - (.8 if c == 'full' else 0), c) for t, kd, c in ev if kd == 'cam' and vt(t) > start]

def ease(u): u = min(1, max(0, u)); return u*u*(3-2*u)
full = np.array(CAM['full'], float)
def rect(t):
    r = np.array(CAM['full'], float)
    for tc, name in cams:
        if t < tc: break
        r = r + (np.array(CAM[name], float) - r) * ease((t - tc)/.7)
    return r
def render(big_im, r):
    x, y, w, h = r
    ow = min(OW, int(round(OH*w/h/2))*2)
    im = big_im.resize((ow, OH), Image.BILINEAR, box=(x*4, y*4, (x+w)*4, (y+h)*4))
    if ow == OW: return im.tobytes()
    c = Image.new('RGB', (OW, OH), (0,0,0)); c.paste(im, ((OW-ow)//2, 0)); return c.tobytes()
def up(b): return Image.frombytes('RGB', (640,480), b).resize((2560,1920), Image.NEAREST)

# the finished drawing: last frame before the zoom at the end
tz = [t for t, c in says if c == 'zoom'][0]
fin_i = int(vt(tz)*IFPS) - 3
for i, b in enumerate(frames()):
    if i == fin_i: fin = up(b); break
fin.resize((640,480)).save(out + '.finished.png')

# voice track
sr = wave.open(os.path.join(vdir, 'hook.wav')).getframerate()
track = np.zeros(int(length*sr)+sr, np.float64); last = 0
for t, c in cues:
    w = wave.open(os.path.join(vdir, c + '.wav')); assert w.getframerate() == sr and w.getnchannels() == 1
    a = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(float)
    i = max(int(t*sr), last + int(.15*sr))
    if i - int(t*sr) > int(.3*sr): print('late', c, (i-int(t*sr))/sr)
    a = a[:len(track)-i]; track[i:i+len(a)] += a; last = i + len(a)
track = track[:int(round(length*sr))]
with wave.open(out + '.voice.wav', 'wb') as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes(np.clip(track, -32768, 32767).astype(np.int16).tobytes())
json.dump(cues, open(out + '.cues.json', 'w'))

nout = int(round(length*FPS))
enc = subprocess.Popen(['nice','-n','10','ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s','%dx%d'%(OW,OH),'-r',str(FPS),'-i','-',
    '-i', out + '.voice.wav', '-af', 'loudnorm=I=-15.7:TP=-2.5:LRA=11', '-ar','48000','-c:a','aac','-b:a','160k',
    '-c:v','libx264','-preset','medium','-crf','18','-pix_fmt','yuv420p','-threads','4','-movflags','+faststart','-shortest', out], stdin=subprocess.PIPE)
# which capture frame each film frame shows, and where nothing moves for a while
want = [min(total-1, int(s_of(o/FPS)*IFPS)) if o/FPS >= A else -1 for o in range(nout)]
rects = [rect(o/FPS) for o in range(nout)]
busy = [True]*nout
for o in range(1, nout):
    if want[o] >= 0 and want[o-1] >= 0:
        busy[o] = max(moved[want[o-1]+1:want[o]+1], default=0) > .002 or bool(np.abs(rects[o]-rects[o-1]).max() > .3)
o = 0
while o < nout:
    if busy[o]: o += 1; continue
    e = o
    while e < nout and not busy[e]: e += 1
    if e - o > 2.4*FPS:
        L = e - o
        for j in range(o, e):
            z = 1 - .045*np.sin(np.pi*(j-o)/L); x, y, w, h = rects[j]
            rects[j] = np.array((x + w*(1-z)/2, y + h*(1-z)/2, w*z, h*z))
    o = e
# opening: the finished plate, the dial close, over to the gnomon, back to the whole
dial, sheet = np.array((24,104,368,330.)), np.array((2,40,540,420.))
tour = [(0, full), (1.5, full), (4.0, dial), (6.8, dial), (9.0, full), (A-2.0, sheet), (A-.1, full)]
def opening(t):
    for (t0, r0), (t1_, r1) in zip(tour, tour[1:]):
        if t <= t1_:
            r = r0 + (r1-r0)*ease((t-t0)/(t1_-t0))
            drift = 1 - .025*np.sin(np.pi*(t-t0)/(t1_-t0))
            x, y, w, h = r
            return (x + w*(1-drift)/2, y + h*(1-drift)/2, w*drift, h*drift)
    return full
src = frames(); idx = -1; cur = None; key = None; data = None
for o in range(nout):
    if want[o] < 0:
        data = render(fin, opening(o/FPS))
    else:
        while idx < want[o]:
            cur = next(src); idx += 1
        r = rects[o]; kk = (idx, tuple(np.round(r, 2)))
        if kk != key: data = render(up(cur), r); key = kk
    enc.stdin.write(data)
enc.stdin.close(); enc.wait()
print('length %.1f s, %d frames' % (length, nout))
for t, c in cues: print('%.1f %s' % (t, c), end='; ')
