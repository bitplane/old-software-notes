"""cut.py OUT.mp4 : take/film.mkv + film/take.log + voices -> the film (picture details move by the "cam" marks)"""
import sys, os, re, json, wave, subprocess
from multiprocessing import Pool
import numpy as np
from PIL import Image
H = os.path.dirname(os.path.abspath(__file__)); W = os.path.dirname(H); FPS = 30
V = json.load(open(H+'/voice.json')); LEAD = 0.3
CW, CH = 853.3333, 480.0; OX = (CW-640)/2; S = 3
cues, cams = [], []
for l in open(H+'/take.log'):
    m = re.match(r'\d+ ([\d.]+) cue (\S+)', l)
    if m: cues.append((m[2], round(float(m[1])*FPS)))
    m = re.match(r'\d+ ([\d.]+) mark cam (\S+) (\S+) (\S+) (\S+)', l)
    if m: cams.append((round(float(m[1])*FPS), *map(float, m.groups()[1:])))
def rect(x, y, w):
    if w == 0: return (0, 0, CW, CH)
    h = w*9/16; cx = min(max(x, w/2), 640-w/2); cy = min(max(y*1.2, h/2), 480-h/2)
    return (OX+cx-w/2, cy-h/2, OX+cx+w/2, cy+h/2)
def build(n):
    cur = np.array(rect(0, 0, 0)); R = np.zeros((n, 4)); i = 0
    ev = [(f, np.array(rect(x, y, w)), max(1, round(s*FPS))) for f, x, y, w, s in cams]
    a = b = cur; t0, d = 0, 1
    for f in range(n):
        while i < len(ev) and ev[i][0] <= f: a = R[f-1] if f else cur; b, t0, d = ev[i][1], f, ev[i][2]; i += 1
        u = min(1, (f-t0+1)/d); u = u*u*(3-2*u); R[f] = a+(b-a)*u
    return R
def render(job):
    raw, r = job
    im = Image.frombytes('RGB', (704, 231), raw).crop((32, 16, 672, 216)).resize((640*S, 480*S), Image.NEAREST)
    c = Image.new('RGB', (round(CW*S), 480*S), (32, 32, 32)); c.paste(im, (round(OX*S), 0))
    return c.resize((1920, 1080), Image.BILINEAR, box=tuple(min(max(0, v*S), m) for v, m in zip(r, (c.width, c.height)*2))).tobytes()
def frames():
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', W+'/take/film.mkv', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
    last = None
    while True:
        b = p.stdout.read(704*231*3)
        if len(b) < 704*231*3: return
        if b != last: last = b
        yield last                      # the same object for a picture that didn't change
if __name__ == '__main__':
    out = sys.argv[1]; F = list(frames()); n = len(F); c = dict(cues)
    last = min(n, c['end']+round((V['end']['sec']+LEAD+2.2)*FPS)); first = c['program']; R = build(n)
    ni = round((V['intro']['sec']+1.3)*FPS); pic = F[last-1]
    a, b = np.array(rect(0, 0, 0)), np.array(rect(330, 230, 520)); jobs = []
    for i in range(ni): u = i/ni; jobs.append((pic, a+(b-a)*u*u*(3-2*u)))
    jobs += [(F[f], R[f]) for f in range(first, last)]
    total = len(jobs); cue = [('intro', 0)]+[(k, f-first+ni) for k, f in cues]
    rate = 22050; mix = None
    for k, f in cue:
        with wave.open(f'{H}/voice/{k}.wav') as w:
            rate = w.getframerate(); d = np.frombuffer(w.readframes(w.getnframes()), np.int16)
        if mix is None: mix = np.zeros(int(total/FPS*rate)+1, np.int16)
        s = int((f/FPS+LEAD)*rate); d = d[:len(mix)-s]; mix[s:s+len(d)] = d
    with wave.open(H+'/mix.wav', 'wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(rate); w.writeframes(mix.tobytes())
    af = 'pan=stereo|c0=c0|c1=c0,loudnorm=I=-16.5:TP=-3.8:LRA=6'
    m = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', H+'/mix.wav', '-af', af+':print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr
    j = json.loads(re.findall(r'\{[^{}]+\}', m)[-1])
    af += f":measured_I={j['input_i']}:measured_LRA={j['input_lra']}:measured_TP={j['input_tp']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true"
    enc = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '1920x1080', '-r', '30', '-i', '-', '-i', H+'/mix.wav',
        '-map', '0:v', '-map', '1:a', '-vf', 'scale=out_color_matrix=bt709:out_range=tv,format=yuv420p', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '17', '-threads', '4',
        '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-af', af, '-c:a', 'aac', '-b:a', '160k', '-ar', '48000',
        '-t', f'{total/FPS:.4f}', '-map_metadata', '-1', '-movflags', '+faststart', out], stdin=subprocess.PIPE)
    uniq, times = [], []                # repeated pictures are drawn once
    for raw, q in jobs:
        if uniq and uniq[-1][0] is raw and np.array_equal(uniq[-1][1], q): times[-1] += 1
        else: uniq.append((raw, q)); times.append(1)
    print(len(uniq), 'different of', total, flush=True)
    with Pool(4) as P:
        for b, k in zip(P.imap(render, uniq, chunksize=4), times):
            for _ in range(k): enc.stdin.write(b)
    enc.stdin.close(); enc.wait()
    with open(H+'/timeline.tsv', 'w') as t:
        for k, f in cue: t.write(f'{k}\t{f/FPS:.2f}\t{V[k]["text"]}\n')
    print('seconds', total/FPS)
