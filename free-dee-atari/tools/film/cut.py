#!/usr/bin/env python3
"""cut.py WORK OUT.mp4 - cuts the film from the recordings (Hatari AVI in emulated time), the cue lists and the voice lines.
Every output picture is taken from the recorded frame that belongs to it; the camera glides between the framings in CAM.
Small key caps show what is pressed on the keyboard, because the program itself doesn't show it.
SHEET=1 only writes a still every 5 seconds; PART=n/m renders one part, JOIN=m joins them."""
import json, os, subprocess, sys, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFont
W, OUT = sys.argv[1:3]
FPS, SRC = 30, 71.47
TAKES = ['main', 'two', 'three']           # later takes win; every cue belongs to one take, recorded frames of take n start at n * BASE
BASE, cues, keys = 10000000, {}, []
for n, name in enumerate(TAKES):
    if os.path.exists(W + '/takes/%s.json' % name):
        D = json.load(open(W + '/takes/%s.json' % name))
        cues.update({c: [v[0] + n*BASE, v[1] + n*BASE, v[2]] for c, v in D['cues'].items()}); keys += [[k[0] + n*BASE, k[1], k[2]] for k in D['keys']]
exec(open(os.path.dirname(os.path.abspath(__file__)) + '/camera.py').read())      # CAM, TRIM, ORDER
FONT = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 40)
NICE = {'Up':'↑','Down':'↓','Left':'←','Right':'→','Home':'Clr Home','Return':'Return','Shift_L+F10':'Shift F10','Escape':'Esc','Tab':'Tab'}
# ---- time line: for each output frame, the recorded frame
segs, tl, audio = [], [], []
for c in ORDER:
    f0, f1, L = cues[c]; cut = sorted(TRIM.get(c, []))                       # TRIM: (from, to, speed) in seconds of the cue
    start = len(tl); t = 0.0; end = (f1 - f0) / SRC
    while t < end:
        tl.append((c, f0 + t * SRC, t)); sp = next((s for a, b, s in cut if a <= t < b), 1); t += sp / FPS
    need = int((L + .3 + TAIL.get(c, .45)) * FPS)
    while len(tl) - start < need: tl.append(tl[-1])
    audio.append((start / FPS + .3 + SHIFT.get(c, 0), W + '/voice/%s.wav' % c)); segs.append((c, start, len(tl)))
N = len(tl)
if 'LIST' in os.environ:
    for c, a, b in segs: print('%s\t%.2f\t%.2f' % (c, a / FPS, b / FPS))
    print('length', N / FPS); sys.exit()
# ---- camera: (cx, cy, width) of the picture in Atari pixels; full view is 711 wide with dark bands
FULL = (320, 200, 711.1)
shots = []
for c, a, b in segs:
    for at, v, *g in CAM.get(c, [(0, FULL)]): shots.append((a + round(at * FPS), v, g[0] if g else GLIDE))
def camera(i):
    k = max(j for j, s in enumerate(shots) if s[0] <= i or j == 0)
    v, g = shots[k][1:]
    if k and i < shots[k][0] + g:
        u = (i - shots[k][0]) / g; u = u * u * (3 - 2 * u); p = shots[k - 1][1]
        r = (v[2] / p[2]) ** u; return (p[0] + (v[0]-p[0])*u, p[1] + (v[1]-p[1])*u, p[2] * r)
    return v
# ---- key caps
runs = []
for f, _, k in keys:
    if len(k) == 1: k = k.upper()
    if runs and runs[-1][0] == k and f - runs[-1][2] < 60 and k in ('Up','Down','Left','Right'): runs[-1][2] = f; runs[-1][3].append(f)
    else: runs.append([k, f, f, [f]])
SHOWN = set('PEYMIO') | set(NICE) - {'Tab','Escape','Return'} | {'Insert','Shift','F7'}
def caps(c, t, f):
    if c in NOCAPS: return []
    out = []
    for k, a, b, fs in runs:
        if k in SHOWN and a <= f and f < b + 75:
            n = sum(x <= f for x in fs); out.append(NICE.get(k, k) + (' × %d' % n if n > 1 else ''))
    return [n for a, b, n in NOTES.get(c, []) if a <= t < b] or out[-3:]
def draw_caps(im, texts):
    d = ImageDraw.Draw(im); x = 130
    for t in texts:
        w = d.textlength(t, font=FONT)
        d.rounded_rectangle((x, 940, x + w + 52, 1016), 14, fill=(28,)*3, outline=(235,)*3, width=3); d.text((x + 26, 954), t, font=FONT, fill=(255,)*3); x += w + 76
def render(a, b, path, step=1):
    def reader(f):
        n = f // BASE
        return subprocess.Popen(['ffmpeg','-v','error','-threads','2','-i','%s/takes/%s.avi' % (W, TAKES[n]),'-vf','select=gte(n\\,%d)' % (f - n*BASE),
            '-fps_mode','passthrough','-f','rawvideo','-pix_fmt','gray','-'], stdout=subprocess.PIPE, bufsize=1<<22)
    src = None; have = -1
    enc = None if step > 1 else subprocess.Popen(['nice','-n','10','ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1920x1080','-r','30','-i','-',
        '-c:v','libx264','-threads','2','-preset','medium','-crf','17','-pix_fmt','yuv420p','-color_range','tv','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-vf','scale=out_color_matrix=bt709:out_range=tv',path], stdin=subprocess.PIPE)
    buf, last, img = None, None, None
    for i in range(a, b):
        c, f, t = tl[i]; f = int(f)
        if src is None or f < have or f // BASE != have // BASE or f - have > 3000:
            if src: src.kill()
            src = reader(f); have = f - 1
        while have < f:
            r = src.stdout.read(256000)
            if len(r) < 256000: break
            buf = r; have += 1
        if step > 1 and i % step: continue
        cam = camera(i); cp = caps(c, t, f); key = (hash(buf), cam, tuple(cp))
        if key != last:
            last = key; cx, cy, w = cam; hgt = w * 9 / 16; z = 1920 / w
            page = np.full((400 + 400, 640 + 400), 29, np.uint8); page[200:600, 200:840] = np.where(np.frombuffer(buf, np.uint8).reshape(400, 640) > 127, 252, 8)
            x0, y0 = cx - w/2 + 200, cy - hgt/2 + 200
            ix, iy = max(0, int(x0) - 1), max(0, int(y0) - 1); part = page[iy:int(y0 + hgt) + 3, ix:int(x0 + w) + 3]
            m = 4; big = Image.fromarray(np.repeat(np.repeat(part, m, 0), m, 1))
            img = big.resize((1920, 1080), Image.BILINEAR if z >= m else Image.BOX, box=((x0-ix)*m, (y0-iy)*m, (x0-ix+w)*m, (y0-iy+hgt)*m)).convert('RGB')
            if cp: draw_caps(img, cp)
        if step > 1: img.resize((640, 360), Image.LANCZOS).save('%s/s%05d.png' % (path, i))
        else: enc.stdin.write(img.tobytes())
    src.kill()
    if enc: enc.stdin.close(); enc.wait()
if 'SHEET' in os.environ: render(0, N, OUT, int(5 * FPS))
elif 'STILL' in os.environ:
    for s in os.environ['STILL'].split(','): i = int(float(s) * FPS); render(i, i + 1, OUT + '_%s.mp4' % s)
elif 'PART' in os.environ:
    p, m = map(int, os.environ['PART'].split('/')); render(N * (p-1) // m, N * p // m, '%s/part%d.mp4' % (OUT, p))
elif 'JOIN' in os.environ:
    m = int(os.environ['JOIN']); B = W + '/edit'; open(B + '/join.txt', 'w').write(''.join("file 'part%d.mp4'\n" % i for i in range(1, m + 1)))
    rate = 48000; mix = np.zeros(int(N / FPS * rate), np.float32)
    for at, w in audio:
        pcm = subprocess.run(['ffmpeg','-v','error','-i',w,'-ar',str(rate),'-ac','1','-f','f32le','-'], capture_output=True, check=True).stdout
        s = np.frombuffer(pcm, np.float32); o = int(at * rate); s = s[:len(mix) - o]; mix[o:o+len(s)] += s
    raw = B + '/mix.f32'; mix.tofile(raw); src = ['-f','f32le','-ar',str(rate),'-ac','1','-i',raw]
    filt = 'pan=stereo|c0=c0|c1=c0,loudnorm=I=-16.5:TP=-2:LRA=7'
    r = subprocess.run(['ffmpeg','-hide_banner','-nostats',*src,'-af',filt+':print_format=json','-f','null','-'], capture_output=True, text=True).stderr
    j = json.loads(r[r.rindex('{'):r.rindex('}')+1])
    filt += ':measured_I=%s:measured_LRA=%s:measured_TP=%s:measured_thresh=%s:offset=%s:linear=true' % tuple(j[k] for k in ('input_i','input_lra','input_tp','input_thresh','target_offset'))
    subprocess.run(['nice','-n','10','ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',B+'/join.txt',*src,'-map','0:v','-map','1:a','-c:v','copy','-af',filt,'-ar','48000','-c:a','aac','-b:a','160k','-t',str(N/FPS),'-map_metadata','-1','-movflags','+faststart',OUT], check=True)
