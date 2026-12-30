#!/usr/bin/env python3
"""cut.py WORK OUT.mp4 : take.mkv + record.json + voice/*.wav -> 1920x1080, 30 a second, with the camera moves."""
import json, subprocess, sys, wave
import numpy as np
from PIL import Image
W, out = sys.argv[1], sys.argv[2]
FPS, SR = 30, 22050
rec = json.load(open(f'{W}/timed.json'))
events = rec['events']
timeline = rec['timeline']
t_of = lambda kind: [(t, d) for t, k, d in events if k == kind]
cues = {d: t for t, d in t_of('cue')}
end = t_of('end')[0][0]
start = 0.0
cams = t_of('cam')
FULL = (-107.0, 0.0, 853.0)
S, PAD, PADY = 5, 170, 40      # upscale factor and black margins (source pixels)

def camera():
    """yield the rect for every frame time"""
    cur, frm, to, t0, dur, i = FULL, FULL, FULL, 0, 1.0, 0
    n = 0
    while True:
        t = start + n / FPS
        while i < len(cams) and cams[i][0] <= t:
            frm, (to, dur), t0 = cur, cams[i][1], cams[i][0]; i += 1
        u = min(1, max(0, (t - t0) / dur)); u = u * u * (3 - 2 * u)
        cur = tuple(a + (b - a) * u for a, b in zip(frm, to))
        yield t, cur
        n += 1

def clamp(r):
    x, y, w = r
    if w >= 852: return FULL
    h = w / 2.4381
    x = min(max(x, 0), 640 - w) if w <= 640 else (640 - w) / 2
    y = min(max(y, 0), 350 - h)
    return (x, y, w)

enc = subprocess.Popen(['nice', '-n', '10', 'ffmpeg', '-nostdin', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '1920x1080', '-r', str(FPS), '-i', '-',
    '-vf', 'scale=out_color_matrix=bt709,format=yuv420p', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '17', '-threads', '4', '-g', '60',
    '-colorspace', 'bt709', '-color_trc', 'bt709', '-color_primaries', 'bt709', f'{W}/cut-video.mp4'], stdin=subprocess.PIPE)
cam_it = camera()
at, frame, last_key, last_img = -1, None, None, None
total = int((end - start) * FPS)
opening = rec['ends']['30']          # the finished drawing, pointer out of the way, no menu
c2 = cues['02'] - .15
shown, last_rect, idle, phase = None, None, 0.0, 0.0
for n in range(total):
    t, rect = next(cam_it)
    while at + 1 < len(timeline) and (timeline[at + 1][0] <= t + 1e-6 or at < 0):
        at += 1
    sid = opening if t < c2 else timeline[at][1]
    if sid != shown:
        shown = sid
        frame = Image.open(f'{W}/clean/{sid:05d}.png').tobytes()
        a = np.frombuffer(frame, np.uint8).reshape(400, 640, 3)
        # graphics screens have the menu column's right border as a lit vertical line; the DOS menu does not
        gfx = (a[60:330, 62:70].max(axis=2) > 100).any(axis=1).mean() > .95
        idle = 0.0
    r = clamp(rect)
    if t < c2:                       # open a little close on the finished drawing and draw back
        u = min(1, t / c2); w = 750 + (853 - 750) * u
        r = ((640 - w) / 2, max(0, min(20, 350 - w / 2.4381)), w)
    elif last_rect is None or max(abs(i - j) for i, j in zip(r, last_rect)) > .3:
        idle = 0.0
    else:
        idle += 1 / FPS
    last_rect = r
    if t >= c2 and idle > .8:        # nothing happening: draw back very slowly (never crops anything)
        phase += 1 / FPS
    v = (phase * .016) % .18; drift = min(v, .18 - v)
    u = min(1, max(0, (t - c2) / 6)); zoom = 1 if gfx else 1 + .3 * u * u * (3 - 2 * u)
    key = (sid, tuple(round(v, 2) for v in r), round(drift, 4), round(zoom, 4))
    if key != last_key:
        a = np.frombuffer(frame, np.uint8).reshape(400, 640, 3)
        h = 350 if gfx else 400
        canvas = np.zeros((h + 2 * PADY, 640 + 2 * PAD, 3), np.uint8); canvas[PADY:PADY + h, PAD:PAD + 640] = a[:h]
        big = Image.fromarray(canvas.repeat(S, 0).repeat(S, 1))
        if gfx:
            x, y, w = r; hh = w / 2.4381
            x, y, w, hh = x - w * drift / 2, y - hh * drift / 2, w * (1 + drift), hh * (1 + drift)
        else:                        # 640x400 text shown 4:3, closing in on the menu
            w, hh = 640 * 1920 / 1440 / zoom * (1 + drift), 400 / zoom * (1 + drift)
            cx, cy = 320 - 100 * (zoom - 1), 200 - 200 * (zoom - 1)
            x, y = cx - w / 2, cy - hh / 2
        box = ((x + PAD) * S, (y + PADY) * S, (x + PAD + w) * S, (y + PADY + hh) * S)
        last_img = big.resize((1920, 1080), Image.BILINEAR, box=box).tobytes()
        last_key = key
    img = last_img
    left = total - n
    fade = min(1, n / 15, left / 30, max(.0, abs(t - c2) * 3.3))
    if fade < 1: img = (np.frombuffer(img, np.uint8) * fade).astype(np.uint8).tobytes()
    enc.stdin.write(img)
enc.stdin.close(); assert enc.wait() == 0

# voice track
track = bytearray(round(total / FPS * SR) * 2)
prev = 0
for ident, t in cues.items():
    with wave.open(f'{W}/voice/{ident}.wav') as v:
        assert (v.getframerate(), v.getnchannels(), v.getsampwidth()) == (SR, 1, 2)
        s = round((t - start) * SR); e = s + v.getnframes()
        assert s >= prev, ('overlap', ident)
        track[s * 2:e * 2] = v.readframes(v.getnframes()); prev = e
with wave.open(f'{W}/voice/mix.wav', 'wb') as m:
    m.setparams((1, 2, SR, 0, 'NONE', '')); m.writeframes(track[:round(total / FPS * SR) * 2])
base = 'pan=stereo|c0=c0|c1=c0,loudnorm=I=-16.5:TP=-2.8:LRA=7'
r = subprocess.run(['ffmpeg', '-nostdin', '-i', f'{W}/voice/mix.wav', '-af', base + ':print_format=json', '-f', 'null', '-'], capture_output=True, text=True, check=True)
m = json.loads(r.stderr[r.stderr.rindex('{'):r.stderr.rindex('}') + 1])
level = base + ''.join(f':{a}={m[b]}' for a, b in [('measured_I', 'input_i'), ('measured_TP', 'input_tp'), ('measured_LRA', 'input_lra'), ('measured_thresh', 'input_thresh'), ('offset', 'target_offset')]) + ':linear=true'
subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-i', f'{W}/cut-video.mp4', '-i', f'{W}/voice/mix.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'copy',
    '-af', level + ',aresample=48000', '-c:a', 'aac', '-b:a', '160k', '-t', f'{total / FPS:.3f}', '-metadata', 'title=A sled side in TurboDraw (DOS, 1990)',
    '-movflags', '+faststart', out], check=True)
print('frames', total, 'seconds', total / FPS)
