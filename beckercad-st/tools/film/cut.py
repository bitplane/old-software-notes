#!/usr/bin/env python3
"""cut.py OUT.mp4 : fit each line's AVI to its narration, zoom, join, add the voice."""
import os, sys, subprocess, wave, array, json
from PIL import Image, ImageChops
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from script import LINES
W = os.environ['FILM_WORK']; FPS = 30
# views: crop x, y, width in ST pixels (height is width*9/16). None = whole screen.
FULL = None
TOP, BOT = (0, 0, 640), (0, 40, 640)
FACE, PETAL, SIDE = (49, 72, 408), (138, 84, 300), (110, 62, 480)
DLG, MID, ZOOMED = (107, 62, 427), (64, 36, 512), (0, 42, 496)
SIDE2 = (110, 86, 480)
LEFT, TXT = (0, 70, 512), (192, 176, 320)
# id: [(fraction of the shot, view), ...]
VIEWS = {
 '02': [(0, FULL), (.3, BOT)], '03': [(0, TOP), (.3, FULL)], '04': [(0, BOT), (.25, FACE)], '05': [(0, FACE)],
 '18': [(0, TOP), (.2, (107, 52, 448))], '19': [(0, FULL), (.5, FACE)], '39': [(0, BOT), (.2, FACE)],
 '06': [(0, BOT), (.5, FULL), (.7, FACE)], '07': [(0, FACE)], '08': [(0, FACE)], '09': [(0, PETAL)], '10': [(0, BOT), (.2, PETAL)],
 '11': [(0, FACE)], '12': [(0, FACE)], '13': [(0, FACE)], '14': [(0, BOT), (.2, PETAL)], '15': [(0, FACE)], '16': [(0, FACE)],
 '17': [(0, BOT), (.1, FACE)], '20': [(0, BOT), (.15, SIDE)], '21': [(0, SIDE)], '22': [(0, BOT), (.15, SIDE)],
 '23': [(0, MID), (.45, SIDE)], '24': [(0, MID)], '25': [(0, TOP), (.5, MID)], '26': [(0, TOP), (.2, LEFT)], '27': [(0, SIDE2)],
 '28': [(0, MID)], '29': [(0, TXT)], '30': [(0, MID), (.55, TXT)], '31': [(0, BOT), (.35, ZOOMED)], '32': [(0, ZOOMED)],
 '33': [(0, FULL), (.3, TOP), (.8, FULL)], '34': [(0, FULL)], '35': [(0, TOP), (.2, FULL)], '36': [(0, TOP), (.3, DLG), (.75, FULL)],
 '37': [(0, TOP), (.15, FULL)], '38': [(0, FULL), (.3, FACE), (.7, FULL)],
}
def rect(v):
    if v is None: return (-35.55, 0.0, 711.1, 400.0)
    x, y, w = v; return (float(x), float(y), float(w), w*9/16)
def frames(i):
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', f'{W}/avi/{i}.avi', '-map', '0:v', '-vf', 'fps=30', '-f', 'rawvideo', '-pix_fmt', 'gray', '-'], stdout=subprocess.PIPE)
    out = []
    while True:
        b = p.stdout.read(640*400)
        if len(b) < 640*400: break
        out.append(b)
    p.wait(); return out
def squeeze(fr, hold):
    """Cut every standstill down to `hold` frames."""
    out, run = [], 0
    for f in fr:
        run = run+1 if out and f == out[-1] else 0
        if run < hold: out.append(f)
    return out
def fit(fr, want):
    for hold in (14, 9, 6):
        s = squeeze(fr, hold)
        if len(s) <= want*1.15: break
    if len(s) > want:
        sp = min(len(s)/want, 2.2); s = [s[min(len(s)-1, int(k*sp))] for k in range(int(len(s)/sp))]
    if len(s) < want:                   # a short shot runs slower instead of standing still at its end
        n = min(want, int(len(s)*1.8)); s = [s[int(k*len(s)/n)] for k in range(n)]
    s += [s[-1]]*max(0, want-len(s))
    return s
def dur(i):
    w = wave.open(f'{W}/voice/{i}.wav'); return w.getnframes()/w.getframerate()

out = sys.argv[1]
enc = subprocess.Popen(['nice', '-n', '10', 'ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'gray', '-s', '1920x1080', '-r', '30', '-i', '-',
    '-c:v', 'libx264', '-threads', '4', '-preset', 'medium', '-crf', '18', '-pix_fmt', 'yuv420p', f'{W}/takes/silent.mp4'], stdin=subprocess.PIPE)
cur = list(rect(FULL)); total = 0; marks = []; final = None
def emit(buf, target, snap=False):
    global cur, total
    t = rect(target)
    if snap: cur = list(t)
    else:
        cur = [c+(n-c)*0.16 for c, n in zip(cur, t)]
        if max(abs(c-n) for c, n in zip(cur, t)) < 0.6: cur = list(t)
    x, y, w, h = cur
    key = (buf, x, y, w)
    if key != last[0]:
        if buf != last[2]:
            pad = Image.new('L', (800, 400), 0); pad.paste(Image.frombytes('L', (640, 400), buf), (80, 0))
            last[2], last[3] = buf, pad.resize((3200, 1600), Image.NEAREST)
        last[0], last[1] = key, last[3].resize((1920, 1080), Image.BILINEAR, box=((x+80)*4, y*4, (x+80+w)*4, (y+h)*4)).tobytes()
    enc.stdin.write(last[1]); total += 1
last = [None, None, None, None]
ids = [i for i, _ in LINES]
for n, i in enumerate(ids):
    d = dur(i); want = int((d + (1.2 if i in ('02', '13', '16', '32') else 0.75))*FPS)
    marks.append((i, total, d))
    if i == '01':                       # what he is after: the finished face, from the zoomed shot
        still = frames('32')[-1]
        for k in range(want+6): emit(still, (k*0.04, 42+k*0.02, 496-k*0.1), snap=True)
        cur = list(rect(FULL)); continue
    s = fit(frames(i), want)
    if i == '38': s += [s[-1]]*75
    v = VIEWS.get(i, [(0, FULL)])
    for k, f in enumerate(s):
        u = k/len(s); view = [vw for at, vw in v if at <= u][-1]
        emit(f, view)
    print(i, len(s)/FPS, round(d, 2), flush=True)
enc.stdin.close(); enc.wait()
# voice track
rate = wave.open(f'{W}/voice/01.wav').getframerate()
track = array.array('h', bytes(2*int(total/FPS*rate)))
for i, start, d in marks:
    w = wave.open(f'{W}/voice/{i}.wav'); a = array.array('h', w.readframes(w.getnframes()))
    o = int((start/FPS + 0.2)*rate); a = a[:max(0, len(track)-o)]; track[o:o+len(a)] = a
with wave.open(f'{W}/takes/voice.wav', 'wb') as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(rate); w.writeframes(track.tobytes())
subprocess.run(['nice', 'ffmpeg', '-v', 'error', '-y', '-i', f'{W}/takes/silent.mp4', '-i', f'{W}/takes/voice.wav', '-c:v', 'copy',
    '-af', 'loudnorm=I=-16:TP=-2.5:LRA=11', '-ar', '48000', '-c:a', 'aac', '-b:a', '160k', '-shortest', '-movflags', '+faststart', out], check=True)
json.dump([(i, s/FPS) for i, s, d in marks], open(f'{W}/takes/marks.json', 'w'))
print('seconds', total/FPS)
