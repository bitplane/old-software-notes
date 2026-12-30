#!/usr/bin/env python3
"""cut.py - the edit. Reads takes/take.avi and takes/timeline.tsv, zooms on what is being talked about, places the
narration and writes out/technobox-drafter-atari.mp4 (1920x1080, 30 a second).   usage: cut.py [--sheet]"""
import math, os, subprocess, sys, wave, array
from PIL import Image

W = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = W + '/out/technobox-drafter-atari.mp4'
FPS = 30
W_PAD = 720                                   # the 640x400 screen sits on a dark board this wide
FULL = (320, 200, 711.2)                      # centre x, centre y, width in Atari pixels (height is 9/16 of it)

probe = subprocess.check_output(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries',
                                 'stream=r_frame_rate', '-of', 'csv=p=0', W + '/takes/take2.avi'], text=True).strip()
num, den = probe.strip(',').split('/')
SRC = float(num) / float(den)

FRONT = (277, 208, 370)
TYPE = (300, 176, 500)                        # status line, tools and the front view
SECT = (430, 178, 480)
# cue: [(where in the cue 0..1, view), ...]
VIEWS = {
    'c00': [(0, (277, 200, 440)), (.25, FRONT), (.62, (455, 205, 330)), (.86, FULL)],
    'c03': [(0, (270, 160, 540))],
    'c16': [(0, SECT)],
    'c17': [(0, (430, 160, 500))],
    'c18': [(0, (430, 160, 500)), (.3, (455, 206, 310))],
    'c19': [(0, SECT), (.75, (455, 206, 330))],
    'c04': [(0, (300, 140, 480))],
    'c05': [(0, TYPE)], 'c06': [(0, TYPE), (.8, FRONT)], 'c07': [(0, TYPE)], 'c08': [(0, TYPE)],
    'c09': [(0, TYPE)], 'c10': [(0, TYPE), (.82, FRONT)], 'c11': [(0, FRONT)], 'c12': [(0, TYPE)],
    'c13': [(0, TYPE), (.75, FRONT)], 'c14': [(0, FRONT)], 'c15': [(0, TYPE), (.62, (340, 208, 250))],
    'c20': [(0, (260, 250, 520)), (.55, (440, 250, 380))],
    'c21': [(0, (440, 190, 440)), (.55, (300, 160, 430))],
    'c22': [(0, (370, 165, 420))], 'c23': [(0, (320, 180, 400))],
    'c24': [(0, (290, 200, 470))], 'c25': [(0, (360, 215, 400))],
    'c26': [(0, FULL), (.3, (300, 270, 450))],
    'c27': [(0, (260, 160, 540))], 'c28': [(0, (300, 180, 620))],
    'c29': [(0, FULL)], 'c30': [(0, FULL)],
}

def length(n):
    with wave.open('%s/voice/%s.wav' % (W, n)) as w:
        return w.getnframes() / w.getframerate()

cues = {}
order = []
for line in open(W + '/takes/timeline2.tsv'):
    c, f0, f1, f2 = line.split()
    cues[c] = (int(f0), int(f1), int(f2))
    order.append(c)
opening = ['c00']
body = [c for c in order if c != 'c00']
parts = opening + body
dur = {c: (cues[c][2] - cues[c][0]) / SRC for c in parts}
start = {}
t = 0.0
for c in parts:
    start[c] = t
    t += dur[c]
END = t
TAIL = 2.0                                    # the last picture is held this long

def voices():
    """(time, line number)"""
    for c in parts:
        if c == 'c00':
            yield start[c] + .5, '01'
            yield start[c] + .5 + length('01') + .5, '02'
        else:
            yield start[c] + .25, c[1:]

keys = []                                     # (time, view)
for c in parts:
    for at, v in VIEWS[c]:
        keys.append((start[c] + at * dur[c], v))
MOVE = .8

def view(t):
    i = 0
    while i + 1 < len(keys) and keys[i + 1][0] <= t:
        i += 1
    now = keys[i][1]
    if i == 0 or t - keys[i][0] >= MOVE:
        return now
    u = (t - keys[i][0]) / MOVE
    u = u * u * (3 - 2 * u)
    was = keys[i - 1][1]
    return tuple(a + (b - a) * u for a, b in zip(was, now))

K = 4
def picture(raw, v):
    cx, cy, w = v
    w = min(w, FULL[2])
    h = w * 9 / 16
    cx = min(max(cx + (W_PAD - 640) / 2, w / 2), W_PAD - w / 2)
    cy = min(max(cy, h / 2), 400 - h / 2) if h <= 400 else 200
    board = Image.new('L', (W_PAD, 400), 40)
    board.paste(Image.frombytes('L', (640, 400), raw), ((W_PAD - 640) // 2, 0))
    box = (max(0, cx - w / 2), max(0, cy - h / 2), min(W_PAD, cx + w / 2), min(400, cy + h / 2))
    # enlarge the part by whole pixels first, then bring it to size: sharp edges that don't crawl in a zoom
    x0, y0 = max(0, int(box[0]) - 2), max(0, int(box[1]) - 2)
    x1, y1 = min(W_PAD, int(box[2]) + 3), min(400, int(box[3]) + 3)
    part = board.crop((x0, y0, x1, y1)).resize(((x1 - x0) * K, (y1 - y0) * K), Image.NEAREST)
    return part.resize((1920, 1080), Image.BILINEAR,
                       box=((box[0] - x0) * K, (box[1] - y0) * K, (box[2] - x0) * K, (box[3] - y0) * K))

def source_frames(first, last):
    p = subprocess.Popen(['nice', 'ffmpeg', '-v', 'error', '-threads', '1', '-i', W + '/takes/take2.avi',
                          '-fps_mode', 'passthrough', '-f', 'rawvideo', '-pix_fmt', 'gray', '-'], stdout=subprocess.PIPE)
    n = 0
    while n <= last:
        raw = p.stdout.read(640 * 400)
        if len(raw) < 640 * 400:
            break
        if n >= first:
            yield n, raw
        n += 1
    p.kill()
    p.wait()

def audio(path):
    rate = 22050
    total = array.array('h', bytes(2 * int((END + TAIL) * rate)))
    for at, n in voices():
        with wave.open('%s/voice/%s.wav' % (W, n)) as w:
            assert w.getframerate() == rate and w.getnchannels() == 1
            a = array.array('h', w.readframes(w.getnframes()))
        i = int(at * rate)
        total[i:i + len(a)] = a
    with wave.open(path, 'wb') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(rate); w.writeframes(total.tobytes())

for c in parts:
    need = length('01') + length('02') + 1.0 if c == 'c00' else length(c[1:]) + .25
    if need > dur[c]:
        sys.exit('line %s is %.1f s longer than its picture' % (c, need - dur[c]))

def main():
    os.makedirs(W + '/out', exist_ok=True)
    wav = W + '/out/voice.wav'
    audio(wav)
    enc = subprocess.Popen(['nice', '-n', '10', 'ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'gray', '-s', '1920x1080',
                            '-r', str(FPS), '-i', '-', '-i', wav, '-c:v', 'libx264', '-preset', 'medium', '-crf', '20',
                            '-threads', '4', '-pix_fmt', 'yuv420p', '-af', 'loudnorm=I=-16:TP=-1.5:LRA=11', '-ar', '48000',
                            '-c:a', 'aac', '-b:a', '160k', '-movflags', '+faststart', '-shortest', OUT], stdin=subprocess.PIPE)
    total = int(round((END + TAIL) * FPS))
    done = 0
    last_key, last_bytes = None, None
    for group in (opening, body):             # each group runs forward through the recording
        t0 = start[group[0]]
        t1 = start[group[-1]] + dur[group[-1]]
        want = []
        while done < total and (done / FPS < t1 or group is body):
            t = done / FPS
            c = next((c for c in reversed(group) if start[c] <= t), group[0])
            src = cues[c][0] + int((t - start[c]) * SRC)
            src = min(src, cues[c][2] - 1)
            want.append((src, t))
            done += 1
        frames = source_frames(want[0][0], want[-1][0])
        n, raw = next(frames)
        for src, t in want:
            while n < src:
                n, raw = next(frames, (src, raw))
            v = view(t)
            key = (raw, v)
            if key != last_key:
                last_key, last_bytes = key, picture(raw, v).tobytes()
            enc.stdin.write(last_bytes)
        frames.close()
    enc.stdin.close()
    enc.wait()
    print('length %.1f s' % (total / FPS), 'exit', enc.returncode)
    for c in parts:
        print(c, '%.1f' % start[c], '%.1f' % dur[c])

main()
