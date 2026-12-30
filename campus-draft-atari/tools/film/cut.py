#!/usr/bin/env python3
"""cut.py [OUT.mp4] - cuts the two takes to the spoken lines, zooms on what is talked about, mixes the voice.
Reads takes/{main,output}.{avi,tsv} and voice/*.wav. Run outside live time: nice -n 10 python3 -B cut.py"""
import json, math, re, subprocess, sys, wave
from pathlib import Path
import numpy as np
from PIL import Image

W = Path(__file__).resolve().parents[1]
SRC, OUT, LEAD, TAIL = 71.47, 30, 0.35, 0.45
ORDER = ['01a', '01b', '02a', '02b', '02c', '03a', '03b', '04a', '04b', '05a', '05b', '05c', '06a', '06b', '06c', '06d', '06e',
         '06f', '07a', '07b', '07c', '08a', '08b', '08c', '08d', '09a', '09b', '09c', '10a', '10b', '10c', '10d', '10e', '10f',
         '10g', '11a', '11b', '11c', '11d', '11e', '12a', '12b', '12c', '12d', '13a', '13b', '14a', '14b', '14c', '14d',
         '15a', '15b', '15c']
EXTRA = {'08d': 1.5, '10f': 1.0, '11e': .6, '12d': .8, '15c': 2.5}
# a second sentence (voice/CUE+.wav) for lines with a long stretch of typing or drawing; where in the line it starts
SECOND = {'12a': .5, '12c': .5, '12d': .65, '14d': .4}
SPEED = {'12a': 1.4, '12b': 1.35, '12c': 1.3, '12d': 1.35}       # typing and redrawing, a little faster than it was
# views: left, top, width in pixels of the Atari's screen (the height is width * 9/16)
FULL = (-35.6, 0, 711.2)
VIEWS = {'FULL': FULL, 'PANEL': (0, 0, 570), 'MENU': (0, 0, 330), 'MENU2': (0, 0, 426), 'MENU3': (110, 0, 426),
         'NEWDLG': (106, 72, 400), 'TOPLEFT': (0, 0, 426), 'WHEEL': (-8, 0, 676), 'WINDOW': (100, 58, 320),
         'WINDOW2': (60, 14, 410), 'DRAW': (-8, 0, 676), 'HUB': (224, 164, 176), 'STATUS': (40, 0, 384),
         'LOWLEFT': (0, 80, 440), 'DIMPICK': (0, 0, 426), 'LABEL': (96, 0, 272), 'TEXT': (128, 18, 512),
         'TEXTLOW': (0, 0, 640), 'SELECT': FULL, 'OUTFULL': FULL, 'OUTLIST': (0, 0, 426),
         'OUTSEL': FULL, 'NAME': (142, 24, 356), 'SHEET': FULL, 'PHUB': (108, 116, 256), 'SHEET2': (-8, 0, 656), 'OPEN': (-6, 0, 672), 'CLOSE': FULL}
DARK = 29

def load(part):
    """all frames of a take, one bit per pixel, and its log"""
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-threads', '2', '-i', str(W / 'takes' / (part + '.avi')), '-f', 'rawvideo',
                          '-pix_fmt', 'gray', '-'], stdout=subprocess.PIPE)
    frames, last, prev = [], None, None
    while True:
        b = p.stdout.read(640 * 400)
        if len(b) < 640 * 400:
            break
        if b != last:
            last, prev = b, np.packbits(np.frombuffer(b, np.uint8) > 127)
        frames.append(prev)                       # the same object for a picture that did not change
    p.wait()
    cues, views = {}, []
    for line in (W / 'takes' / (part + '.tsv')).read_text().split('\n'):
        if not line:
            continue
        kind, n, name = line.split('\t'); n = int(n)
        if kind == 'cue':
            cues[name] = [n, None]
        elif kind == 'end':
            cues[name][1] = n
        else:
            views.append((n, name))
    print(part, len(frames), 'frames', flush=True)
    return frames, cues, views

def dur(cue):
    with wave.open(str(W / 'voice' / (cue + '.wav'))) as w:
        return w.getnframes() / w.getframerate()

def shorten(frames, a, b, want, squeeze):
    """source frame numbers a..b brought down to about `want` of them: standing pictures are cut short first"""
    keep = list(range(a, min(b, len(frames))))
    excess = len(keep) - want
    if excess <= 0:
        return keep + keep[-1:] * -excess
    runs, i = [], 0
    while i < len(keep):
        j = i
        while j + 1 < len(keep) and frames[keep[j + 1]] is frames[keep[i]]:
            j += 1
        runs.append([i, j - i + 1]); i = j + 1
    # find the longest standing time that may stay, so that the sum fits; never below a third of a second
    lo, hi = int(.33 * SRC), max(n for _, n in runs)
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if sum(max(0, n - mid) for _, n in runs) >= excess:
            lo = mid
        else:
            hi = mid - 1
    out = []
    for i, n in runs:
        out += keep[i:i + min(n, lo)]
    if squeeze and len(out) > want:
        out = [out[int(k * len(out) / want)] for k in range(want)]
    return out

def smooth(u):
    u = min(1, max(0, u))
    return u * u * (3 - 2 * u)

def mix(a, b, u):
    u = smooth(u)
    # widths go geometrically so that a zoom feels even
    wa, wb = a[2], b[2]
    wd = wa * (wb / wa) ** u
    s = u if abs(wa - wb) < 1 else (wd - wa) / (wb - wa)
    return (a[0] + (b[0] - a[0]) * s, a[1] + (b[1] - a[1]) * s, wd)

def render(bits, rect):
    img = np.unpackbits(bits).reshape(400, 640) * 255
    pad = 60
    full = np.full((400 + 2 * pad, 640 + 2 * pad), DARK, np.uint8)
    full[pad:pad + 400, pad:pad + 640] = img
    x, y, wd = rect
    ht = wd * 9 / 16
    x += pad; y += pad
    x0, y0 = math.floor(x), math.floor(y)
    x1, y1 = math.ceil(x + wd), math.ceil(y + ht)
    n = math.ceil(1920 / wd) + 1
    part = Image.fromarray(full[y0:y1, x0:x1])
    part = part.resize((part.width * n, part.height * n), Image.NEAREST)
    box = ((x - x0) * n, (y - y0) * n, (x - x0 + wd) * n, (y - y0 + ht) * n)
    return part.resize((1920, 1080), Image.BOX, box=box).tobytes()

def plan():
    """for every line: which source pictures, how long, and where the view goes"""
    takes = {p: load(p) for p in ('main', 'output')}
    shots, total = [], 0
    for cue in ORDER:
        part = 'output' if cue[:2] in ('14', '15') else 'main'
        frames, cues, views = takes[part]
        a, b = cues[cue]
        want = round((LEAD + dur(cue) + TAIL + EXTRA.get(cue, 0)) * SRC)
        if cue in SECOND:
            want = max(want, round((LEAD + dur(cue) + .35 + dur(cue + '+') + TAIL) * SRC))
        src = shorten(frames, a, b, want, cue in ('10f',))
        if cue in SPEED and len(src) > want:
            m = max(want, int(len(src) / SPEED[cue]))
            src = [src[int(k * len(src) / m)] for k in range(m)]
        n = round(len(src) / SRC * OUT)
        n = max(n, math.ceil((LEAD + dur(cue) + .15) * OUT))
        second = None
        if cue in SECOND:
            second = max(LEAD + dur(cue) + .35, SECOND[cue] * n / OUT)
            n = max(n, math.ceil((second + dur(cue + '+') + .2) * OUT))
        picks = [src[min(len(src) - 1, int(i * SRC / OUT))] for i in range(n)]
        # view changes inside this line, in output frames
        marks = []
        for f, name in views:
            if a <= f < b:
                k = next((i for i, s in enumerate(picks) if s >= f), n - 1)
                marks.append((k, name))
        before = [name for f, name in views if f < a]
        shots.append(dict(second=second, cue=cue, part=part, frames=frames, picks=picks, marks=marks,
                          start=total, n=n, before=before[-1] if before else 'FULL'))
        total += n
    return shots, total

def views_for(shots):
    """a view rectangle for every output frame"""
    rects, cur = [], VIEWS['FULL']
    for s in shots:
        cue, n = s['cue'], s['n']
        keys = [(k, VIEWS[name], .7) for k, name in s['marks']]
        if cue == '01a':
            cur = VIEWS['FULL']; keys = [(0, VIEWS['OPEN'], s['n'] / OUT)]
        elif cue == '01b':
            keys = [(0, VIEWS['FULL'], 2.0)]
        elif cue == '02a':
            cur = VIEWS['FULL']
        elif cue in ('13a', '13b'):     # in on the file name, out again for the OK button
            k = next(k for k, name in s['marks'] if name == 'SELECT')
            keys = [(k_, VIEWS[name], .7) for k_, name in s['marks'] if name != 'SELECT']
            keys += [(k + 20, VIEWS['NAME'], 1.0), (k + int(.55 * (n - k)), FULL, .8)]
        elif cue == '14d':
            keys += [(n // 2, (10, 6, 620), n / 2 / OUT)]
        elif cue == '14a':
            cur = VIEWS['FULL']
        elif cue == '15a':
            keys = [(0, VIEWS['SHEET2'], s['n'] / OUT)]
        elif cue == '15b':
            keys = [(0, VIEWS['PHUB'], 2.2)]
        elif cue == '15c':
            keys = [(0, VIEWS['SHEET'], s['n'] / OUT)]
        src, dst, t0, length = cur, cur, 0, 1
        for i in range(n):
            for k, target, secs in keys:
                if k == i:
                    src, dst, t0, length = cur, target, i, max(1, secs * OUT)
            cur = mix(src, dst, (i - t0 + 1) / length) if dst != src else dst
            rects.append(cur)
    return rects

def narration(shots, total, path):
    with wave.open(str(W / 'voice/01a.wav')) as w:
        rate = w.getframerate()
    pcm = np.zeros(round(total / OUT * rate), np.int16)
    for s in shots:
        with wave.open(str(W / 'voice' / (s['cue'] + '.wav'))) as w:
            d = np.frombuffer(w.readframes(w.getnframes()), np.int16)
        at = round((s['start'] / OUT + LEAD) * rate)
        pcm[at:at + len(d)] = d[:len(pcm) - at]
        if s['second'] is not None:
            with wave.open(str(W / 'voice' / (s['cue'] + '+.wav'))) as w:
                d = np.frombuffer(w.readframes(w.getnframes()), np.int16)
            at = round((s['start'] / OUT + s['second']) * rate)
            pcm[at:at + len(d)] = d[:len(pcm) - at]
    with wave.open(str(path), 'wb') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(rate); w.writeframes(pcm.tobytes())

def normalizer(path):
    filt = 'pan=stereo|c0=c0|c1=c0,loudnorm=I=-16.5:TP=-2.5:LRA=7'
    report = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', str(path), '-af', filt + ':print_format=json',
                             '-f', 'null', '-'], check=True, capture_output=True, text=True).stderr
    m = json.loads(re.findall(r'\{[^{}]+\}', report)[-1])
    return (f"{filt}:measured_I={m['input_i']}:measured_LRA={m['input_lra']}:measured_TP={m['input_tp']}"
            f":measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true")

def main():
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else W / 'cut' / 'film.mp4'
    out.parent.mkdir(exist_ok=True)
    shots, total = plan()
    with open(W / 'cut/timeline.tsv', 'w') as f:
        for s in shots:
            f.write('%s\t%.2f\t%.2f\t%.2f\n' % (s['cue'], s['start'] / OUT, (s['start'] + s['n']) / OUT, dur(s['cue'])))
    for s in shots:
        print(s['cue'], '%.1f/%.1f' % (s['n'] / OUT, dur(s['cue'])), end='; ')
    print('\ntotal %.1f s' % (total / OUT), flush=True)
    rects = views_for(shots)
    wav = W / 'cut/narration.wav'
    narration(shots, total, wav)
    ff = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'gray', '-s', '1920x1080', '-r', str(OUT),
                           '-i', '-', '-i', str(wav), '-vf', 'scale=out_range=tv:out_color_matrix=bt709,format=yuv420p',
                           '-c:v', 'libx264', '-threads', '4', '-preset', 'medium', '-crf', '18', '-tune', 'animation',
                           '-color_range', 'tv', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709',
                           '-af', normalizer(wav), '-c:a', 'aac', '-b:a', '160k', '-ar', '48000', '-map_metadata', '-1',
                           '-movflags', '+faststart', str(out)], stdin=subprocess.PIPE)
    i, key, data = 0, None, None
    for s in shots:
        for p in s['picks']:
            k = (id(s['frames'][p]), tuple(round(v, 2) for v in rects[i]))
            if k != key:
                key, data = k, render(s['frames'][p], rects[i])
            ff.stdin.write(data); i += 1
    ff.stdin.close()
    if ff.wait():
        sys.exit('ffmpeg failed')
    print('written', out, total, 'frames')

if __name__ == '__main__':
    main()
