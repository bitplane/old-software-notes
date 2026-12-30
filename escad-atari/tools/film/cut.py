#!/usr/bin/env python3
"""cut.py OUT.mp4 [--preview] - takes the recordings listed in tools/reel.py, drops the waits, moves the camera over the
640x400 picture (tools/reel.py: CAM), lays the voice under it and writes 1920x1080 at 30 pictures a second.
A recording is Hatari's AVI in emulated time (71.47 pictures a second); perform.py wrote where each line starts."""
import sys, json, subprocess, wave, math, os, re
import numpy as np
from PIL import Image
W = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, W + '/tools'); import reel
RATE, OUTFPS, PAD, UP, DARK = 71.47, 30, 40, 4, 28
OUT = sys.argv[1]
def wav(i):
    with wave.open(f'{W}/voice/{i}.wav') as f: return f.getframerate(), np.frombuffer(f.readframes(f.getnframes()), '<i2').astype(np.float32) / 32768
# ---- the plan: for every output picture its (take, source picture); for every line its place in the film
plan, start, speech = [], {}, []
for part in reel.REEL:
    take, first, last = part['take'], part['from'], part['to']
    d = json.load(open(f'{W}/run/cues{take}.json')); ids = [c['id'] for c in d['cues']]
    a = d['cues'][ids.index(first)]['frame'] + part.get('lead', 0); b = d['cues'][ids.index(last)]['frame'] + part.get('tail', 0)
    src = np.ones(b - a, bool)
    for x, y in d['cuts'] + part.get('cuts', []): src[max(0, x - a):max(0, y - a)] = False
    keep = np.nonzero(src)[0] + a
    at = [c['frame'] for c in d['cues']]; bits = []
    for j in range(ids.index(first), ids.index(last) if last != first else ids.index(last) + 1):
        seg = keep[(keep >= at[j]) & (keep < at[j + 1])]; q = getattr(reel, 'SPEED', {}).get(ids[j], 1)
        bits.append(seg[np.arange(0, len(seg), q).astype(int)])
    keep = np.concatenate(bits)
    if 'hold' in part: keep = np.concatenate([keep, np.full(int(part['hold'] * RATE), keep[-1])])
    n0 = len(plan); n = int(len(keep) / RATE * OUTFPS)
    plan += [(take, int(keep[min(len(keep) - 1, int(k * RATE / OUTFPS))])) for k in range(n)]
    for c in d['cues'][ids.index(first):ids.index(last)]:
        i = part.get('says', {}).get(c['id'], c['id'])
        t = (n0 + np.searchsorted(keep, max(c['frame'], a)) / RATE * OUTFPS) / OUTFPS
        start[i] = t
    for i, t in part.get('extra', {}).items(): start[i] = n0 / OUTFPS + t
total = len(plan) / OUTFPS
for i, t in sorted(start.items(), key=lambda q: q[1]):
    if os.path.exists(f'{W}/voice/{i}.wav'): speech.append((t + reel.DELAY, i))
end = 0
with open(W + '/run/timeline.tsv', 'w') as f:
    for t, i in speech:
        r, s = wav(i); f.write(f'{t:.2f}\t{t + len(s) / r:.2f}\t{i}\n')
        if t < end: print('OVERLAP before', i, round(end - t, 2))
        end = t + len(s) / r
print('length %.1f s, voice ends %.1f' % (total, end))
if '--times' in sys.argv: sys.exit()
# ---- sound
r = wav(speech[0][1])[0]; snd = np.zeros(int(total * r) + 1, np.float32)
for t, i in speech:
    _, s = wav(i); a = int(t * r); s = s[:len(snd) - a]; snd[a:a + len(s)] += s
with wave.open(W + '/run/voice.wav', 'wb') as f:
    f.setnchannels(1); f.setsampwidth(2); f.setframerate(r); f.writeframes((np.clip(snd, -1, 1) * 32767).astype('<i2').tobytes())
p = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', W + '/run/voice.wav', '-af', 'ebur128=framelog=quiet', '-f', 'null', '-'], capture_output=True, text=True).stderr
gain = -16.5 - float(re.findall(r'I:\s+(-?[\d.]+) LUFS', p)[-1])
# ---- camera
keys = []
for i, shots in reel.CAM.items():
    for t, cx, cy, w, *g in shots: keys.append((start[i] + t, cx, cy, w, *g))
keys.sort()
def camera(t):
    cur = keys[0][1:]
    for k in keys:
        if t < k[0]: break
        u = min(1, (t - k[0]) / (k[4] if len(k) > 4 else reel.GLIDE)); u = u * u * (3 - 2 * u)
        w = math.exp(math.log(cur[2]) * (1 - u) + math.log(k[3]) * u)
        cur = (cur[0] + (k[1] - cur[0]) * u, cur[1] + (k[2] - cur[1]) * u, w)
    x, y, w = cur; hh = w * 9 / 16
    x = 320 if w >= 660 else min(640 - w / 2, max(w / 2, x)); y = min(400 - hh / 2, max(hh / 2, y))
    return x - w / 2, y - hh / 2, x + w / 2, y + hh / 2
class Take:
    def __init__(s, name):
        s.p = subprocess.Popen(['ffmpeg', '-v', 'error', '-threads', '1', '-i', f'{W}/takes/{name}.avi', '-fps_mode', 'passthrough', '-f', 'rawvideo', '-pix_fmt', 'gray', '-'], stdout=subprocess.PIPE)
        s.n = -1; s.name = name
    def get(s, n):
        while s.n < n:
            d = s.p.stdout.read(256000)
            if len(d) < 256000: break
            s.d = d; s.n += 1
        return s.d
size = (960, 540) if '--preview' in sys.argv else (1920, 1080)
enc = subprocess.Popen(['nice', '-n', '10', 'ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'gray', '-s', '%dx%d' % size, '-r', '30', '-i', '-', '-i', W + '/run/voice.wav',
    '-af', f'volume={gain}dB,alimiter=limit=0.84:level=false,aresample=48000', '-c:v', 'libx264', '-threads', '4', '-preset', 'medium', '-crf', '18', '-tune', 'animation', '-pix_fmt', 'yuv420p',
    '-color_range', 'tv', '-c:a', 'aac', '-b:a', '160k', '-ac', '2', '-t', '%.3f' % total, '-map_metadata', '-1', '-movflags', '+faststart', OUT], stdin=subprocess.PIPE)
cur, last, out, big, bigof = None, None, None, None, None
for k, (take, n) in enumerate(plan):
    if cur is None or cur.name != take or n < cur.n: cur = Take(take)
    d = cur.get(n); box = camera(k / OUTFPS)
    if big is None or d != bigof:
        a = np.frombuffer(d, np.uint8).reshape(400, 640).copy()
        for x0, y0, x1, y1 in reel.HIDE(take, n): a[y0:y1, x0:x1] = np.asarray(Image.fromarray(a[y0:y1, x0:x1]).resize(((x1 - x0) // 14 + 1, 5), Image.BOX).resize((x1 - x0, y1 - y0), Image.BICUBIC))
        a = np.pad(a, ((0, 0), (PAD, PAD)), constant_values=DARK); a = np.minimum(a, 244)
        big = Image.fromarray(a.repeat(UP, 0).repeat(UP, 1)); bigof = d; last = None
    if box != last:
        b = tuple(v * UP for v in (box[0] + PAD, box[1], box[2] + PAD, box[3])); b = (max(0, b[0]), max(0, b[1]), min(big.width, b[2]), min(big.height, b[3]))
        out = big.resize(size, Image.BILINEAR, box=b).tobytes(); last = box
    enc.stdin.write(out)
enc.stdin.close(); enc.wait(); print('done', OUT, enc.returncode)
