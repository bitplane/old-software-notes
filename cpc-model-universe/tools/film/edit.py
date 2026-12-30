#!/usr/bin/env python3
"""edit.py OUT.mp4 [START END]   cut the film: take.mkv (every picture of the emulator that was kept, 50.08 a second), marks.txt, vo/*.wav.
The opening uses the slow turn recorded between the marks intro and introend. Views are CX,CY,HEIGHT in the 768x544 screen."""
import sys, subprocess, wave, json, re
import numpy as np
from PIL import Image
R, F = 50.080128, 30
VO = 'voice' + ''.join(sys.argv[2:3]) + '.wav'; out = sys.argv[1]; part = [float(x) for x in sys.argv[2:4]]
M = {}; keys = []
for l in open('marks.txt'):
    n, t = l.rstrip('\n').split('\t'); w = t.split()
    if w[0] == 'say': M[w[1]] = int(n) / R
    if w[0] == 'mark': M[w[1]] = int(n) / R
    if w[0] == 'speed' or w[0] == 'cut' or w[0] == 'roll': pass
dur = {l.split()[0]: float(l.split()[1]) for l in open('dur.txt')}
INTRO = min(dur['o1'] + dur['o2'] + 1.4, M['introend'] - M['intro'])
END = max(M['d10'] + dur['d10'] + 1.2, max(int(l.split('\t')[0]) for l in open('marks.txt')) / R)
# film time -> take time
def src(t):
    if t < INTRO: return M['intro'] + t
    t -= INTRO
    return t if t < M['intro'] else t + M['introend'] - M['intro']
def film(t): return INTRO + (t if t <= M['intro'] else t - (M['introend'] - M['intro']))
TOTAL = film(END)
say = [('o1', .5), ('o2', dur['o1'] + .9)] + [(k, film(M[k]) + .0) for k in dur if k in M]
exec(open('views.py').read())      # CAM: list of (film time, (cx, cy, h), seconds the move takes)
CAM.sort(key=lambda c: c[0])
def view(t):
    v = np.array(CAM[0][1], float)
    for a, w, d in CAM:
        if t < a: break
        u = min(1, (t - a) / d) if d else 1; u = u * u * (3 - 2 * u); v = v + (np.array(w, float) - v) * u
    return v
if __name__ == '__main__':
    sr = 22050; a = np.zeros(int((TOTAL + .1) * sr), np.float32)
    for k, t in say:
        w = wave.open(f'vo/{k}.wav'); x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32); i = int(t * sr); a[i:i + len(x)] += x[:len(a) - i]
    w = wave.open(VO, 'wb'); w.setparams((1, 2, sr, 0, 'NONE', '')); w.writeframes(a.clip(-32767, 32767).astype(np.int16).tobytes()); w.close()
    t0, t1 = part or (0, TOTAL)
    f = 'loudnorm=I=-16.5:TP=-3:LRA=6'
    r = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', VO, '-af', f + ':print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr
    m = json.loads(re.findall(r'\{[^{}]+\}', r)[-1])
    f += f":measured_I={m['input_i']}:measured_LRA={m['input_lra']}:measured_TP={m['input_tp']}:measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true"
    N = int(round((t1 - t0) * F))
    enc = subprocess.Popen(['nice', '-n', '10', 'ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '1920x1080', '-r', str(F), '-i', '-', '-ss', str(t0), '-i', VO,
        '-af', f, '-c:v', 'libx264', '-threads', '1' if part else '4', '-preset', 'veryfast', '-crf', '16', '-pix_fmt', 'yuv420p', '-vf', 'scale=out_color_matrix=bt709:out_range=tv', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709',
        '-c:a', 'aac', '-b:a', '160k', '-ar', '48000', '-ac', '2', '-t', f'{N / F:.4f}', '-map_metadata', '-1', '-movflags', '+faststart', out], stdin=subprocess.PIPE)
    class Take:
        def __init__(s): s.p = None; s.i = -1
        def get(s, i):
            if s.p is None or i < s.i or i > s.i + 400:
                if s.p: s.p.kill()
                s.p = subprocess.Popen(['ffmpeg', '-v', 'error', '-ss', f'{max(0, i - .5) / R:.5f}', '-threads', '2', '-i', 'take.mkv', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE, bufsize=2 ** 22); s.i = i - 1
            while s.i < i:
                b = s.p.stdout.read(768 * 272 * 3)
                if len(b) < 768 * 272 * 3: return s.im
                s.i += 1
            s.im = Image.frombytes('RGB', (768, 272), b).resize((2304, 1632), Image.NEAREST); return s.im
    take = Take(); last = None
    for n in range(N):
        t = t0 + n / F; i = int(src(t) * R); v = view(t); key = (i, tuple(v.round(4)))
        if last is None or key != last[0]:
            im = take.get(i); cx, cy, h = v * 3; ww = h * 16 / 9
            im = im.resize((1920, 1080), Image.BICUBIC, box=(cx - ww / 2, cy - h / 2, cx + ww / 2, cy + h / 2)); last = (key, im.tobytes())
        enc.stdin.write(last[1])
    enc.stdin.close(); enc.wait()
