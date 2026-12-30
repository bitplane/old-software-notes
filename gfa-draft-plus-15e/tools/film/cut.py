#!/usr/bin/env python3
"""cut.py WORK OUT.mp4 [--only CUE ...] - fits each recorded cue to its line, zooms, adds the narration.
WORK/takes/parts.json lists the takes in order of preference: [["r1", "r1-02a.json"], ...]; a later one replaces a cue of an earlier one.
Pointer movement keeps its recorded speed: a cue is stretched or shortened only where nothing moves on the Atari's screen."""
import io, json, os, struct, subprocess, sys, wave
from array import array
from multiprocessing import Pool
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from views import VIEWS, PLAN
W, OUT = sys.argv[1], sys.argv[2]
ONLY = sys.argv[4:] if '--only' in sys.argv else None
HZ, FPS, LEAD, TAIL = 71.47, 30, .15, .30
HERE = os.path.dirname(os.path.abspath(__file__)); E = W + '/edit'; os.makedirs(E, exist_ok=True)
CUES = [l.split(' | ')[0] for l in open(HERE + '/script.txt')]
DARK = (24, 24, 24)

def voice(c):
    with wave.open(f'{W}/voice/{c}.wav') as w: return w.getnframes() / w.getframerate()

def cues():
    d = {}
    for take, j in json.load(open(W + '/takes/parts.json')):
        for m in json.load(open(f'{W}/takes/{j}')): d[m['cue']] = dict(m, take=take)
    return d

INDEX = {}
def index(take):
    """places of the pictures in Hatari's AVI; the file needs no index for this, so it can be read while it grows"""
    if take in INDEX: return INDEX[take]
    path = f'{W}/takes/{take}.avi'; size = os.path.getsize(path); pos, out = 0, []
    with open(path, 'rb') as f:
        while pos + 12 <= size:
            f.seek(pos); cc, n = struct.unpack('<4sI', f.read(8))
            if cc in (b'RIFF', b'LIST') and f.read(4) in (b'AVI ', b'AVIX', b'movi', b'hdrl', b'strl', b'odml'): pos += 12; continue
            if cc[:1] == b'\0':
                if cc[1:].isalnum(): pos += 1; continue
                break
            if n == 0 and cc != b'JUNK' or pos + 8 + n > size: break
            if cc in (b'00db', b'00dc'): out.append((pos + 8, n))
            pos += 8 + n
    INDEX[take] = out; return out

def frames(m):
    """the cue's pictures, one per emulated frame, as 1-bit data"""
    out, seen = [], {}
    with open(f"{W}/takes/{m['take']}.avi", 'rb') as f:
        for pos, n in index(m['take'])[m['start']:m['end']]:
            f.seek(pos); raw = f.read(n)
            if raw not in seen: seen = {raw: Image.open(io.BytesIO(raw)).convert('L').point(lambda v: 255 if v > 127 else 0).convert('1', dither=Image.Dither.NONE).tobytes()}
            out.append(seen[raw])
    return out

def fit(pics, want, top=1.25):
    """list of source indexes at 30 a second, 'want' seconds long; still stretches (>0.1 s) give or take the difference"""
    runs, i = [], 0
    while i < len(pics):
        j = i
        while j + 1 < len(pics) and pics[j + 1] == pics[i]: j += 1
        runs.append([i, j - i + 1]); i = j + 1
    s = [r[1] / HZ for r in runs]; total = sum(s); keep = [min(x, .10) for x in s]; slack = [x - k for x, k in zip(s, keep)]
    free = sum(slack); need = want - sum(keep); speed = 1.0
    if need >= free: # too short: hold the last picture, and longer rests on the way
        big = [x if x > .25 else 0 for x in slack]; b = sum(big); extra = need - free
        big = [x / b * extra if b else 0 for x in big]
        if not b: big[-1] = extra
        s = [a + c for a, c in zip(s, big)]
    else:
        f = max(.22, need / free) if free else 1
        s = [k + x * f for k, x in zip(keep, slack)]
        speed = min(top, max(1.0, sum(s) / want))
    out, t, k, n = [], 0, 0, round(sum(s) / speed * FPS); end = s[0]
    for q in range(n):
        T = q / FPS * speed
        while T >= end and k < len(s) - 1: k += 1; end += s[k]
        out.append(runs[k][0])
    return out, total, speed

def picture(bits, view):
    x, y, w = view; h = w * 9 / 16
    im = Image.frombytes('1', (640, 400), bits).convert('L')
    big = Image.new('L', (720 * 3, 408 * 3), DARK[0]); big.paste(im.resize((1920, 1200), Image.NEAREST), (120, 12))   # 40 and 4 pixels of margin
    X, Y = (x + 40) * 3, (y + 4) * 3; X = max(0, X); Y = max(0, Y)
    return big.resize((1920, 1080), Image.BILINEAR, box=(X, Y, min(2160, X + w * 3), min(1224, Y + h * 3)))

def render(job):
    c, m, before = job
    pics = frames(m); want = voice(c) + LEAD + TAIL
    idx, total, speed = fit(pics, want, {'10a': 1.8, '11c': 1.8}.get(c, 1.25)); n = len(idx)
    plan = PLAN.get(c, [(0, 'full')]); keys = [(round(t * n), VIEWS[v]) for t, v in plan]
    cur, enc = VIEWS[before], subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'gray', '-s', '1920x1080', '-r', '30', '-i', '-',
        '-c:v', 'libx264', '-threads', '2', '-preset', 'veryfast', '-crf', '16', '-pix_fmt', 'yuv420p', '-color_range', 'tv', '-colorspace', 'bt709', '-color_primaries', 'bt709',
        '-color_trc', 'bt709', '-video_track_timescale', '30000', f'{E}/{c}.mp4'], stdin=subprocess.PIPE)
    last = None
    for q in range(n):
        v = cur; start = cur
        for f0, target in keys:
            if q < f0: break
            u = min(1, (q - f0) / 24); u = u * u * (3 - 2 * u)
            v = tuple(a + (b - a) * u for a, b in zip(start, target)); start = v
        k = (idx[q], tuple(round(a, 2) for a in v))
        if k != last: data = picture(pics[idx[q]], v).tobytes(); last = k
        enc.stdin.write(data)
    enc.stdin.close(); enc.wait()
    return c, n, '%s acted %.1f voice %.1f film %.1f speed %.2f frames %d/%d' % (c, total, voice(c), n / FPS, speed, len(pics), m['end'] - m['start'])

if __name__ == '__main__':
    d = cues(); todo, before = [], None
    for c in CUES:
        if c not in d: continue
        views = PLAN.get(c, [(0, 'full')])
        todo.append((c, d[c], before or views[0][1])); before = views[-1][1]
    with Pool(4) as p:
        done = {c: n for c, n, msg in p.imap(render, [j for j in todo if not ONLY or j[0] in ONLY]) if print(msg, flush=True) is None}
    counts = json.load(open(E + '/counts.json')) if ONLY and os.path.exists(E + '/counts.json') else {}
    counts.update(done); json.dump(counts, open(E + '/counts.json', 'w'))
    mix, rate, f, tl = array('h'), None, 0, []
    for c, _, _ in todo:
        with wave.open(f'{W}/voice/{c}.wav') as w: rate = w.getframerate(); a = array('h', w.readframes(w.getnframes()))
        goal = round(f / FPS * rate); mix.extend([0] * (goal + round(LEAD * rate) - len(mix))); mix.extend(a)
        tl.append('%s\t%.2f' % (c, f / FPS)); f += counts[c]
    mix.extend([0] * (round(f / FPS * rate) - len(mix)))
    with wave.open(E + '/mix.wav', 'wb') as w: w.setparams((1, 2, rate, 0, 'NONE', '')); w.writeframes(mix.tobytes())
    open(E + '/timeline.tsv', 'w').write('\n'.join(tl) + '\n')
    open(E + '/join.txt', 'w').write(''.join(f"file '{c}.mp4'\n" for c, _, _ in todo))
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', E + '/join.txt', '-i', E + '/mix.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'copy',
                    '-af', 'pan=stereo|c0=c0|c1=c0,loudnorm=I=-16.5:LRA=7:TP=-2', '-ar', '48000', '-c:a', 'aac', '-b:a', '160k', '-map_metadata', '-1', '-movflags', '+faststart', '-shortest', OUT], check=True)
    print('film %.1f s' % (f / FPS))
