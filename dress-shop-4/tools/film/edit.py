#!/usr/bin/env python3
"""edit.py WORK [check] : the film from WORK/log, WORK/stills and WORK/voice into WORK/out/dress-shop-4.mp4.

The guest is filmed as one still for each change of its screen.  The pointer (the Windows arrow) is drawn
here and moved between the logged positions, 30 pictures a second, and the camera follows the narration.
"""
import json, math, os, subprocess, sys, wave
from multiprocessing import Pool
import numpy as np
from PIL import Image, ImageDraw
import pointer

W = os.path.abspath(sys.argv[1])
OUT = W + '/out'
FPS = 30
BG = (24, 24, 28)
PAD = 200                     # source pixels of border beside the 800 x 573 program window
FULL = (400.0, 286.5, 573.0)  # camera: centre x, centre y, height in source pixels
GAP = 0.3


def cam(box):
    if box is None:
        return FULL
    x, y, w = box
    h = w * 9 / 16
    return (x + w / 2, y + h / 2, h)


def log(name):
    with open('%s/log/%s.json' % (W, name)) as f:
        return json.load(f)


def S(n):
    return ['state', n]


def Z(*b):
    return ['zoom', list(b) if b else None]


def M(x, y):
    return ['move', [x, y]]


def P(t):
    return ['pause', t]


def click(x, y, still):
    return [M(x, y), ['press'], S(still)]


def patched(name, old, new):
    return [new if e == old else e for e in log(name)]


def cues():
    """(voice line, events) in film order"""
    c06 = patched('c06', Z(0, 20, 640), Z(0, 40, 790))
    c08 = log('c08')
    at = c08.index(M(586, 121))
    c08 = c08[:at] + [Z()] + c08[at:]           # the whole note has to be in view
    c11 = patched('c11', Z(0, 140, 700), Z(0, 72, 800))
    c29 = patched('c29', Z(0, 80, 640), Z())
    return [
        ('c00', [S('c21b-01.png'), Z(), M(590, 300), P(1.0), M(480, 360), P(.8), M(125, 190), P(.8), M(140, 235)]),
        ('c01', patched('c01', S('c01-01.png'), Z()) + [S('c01-01.png')]),
        ('c02', log('c02') + [M(380, 250), P(.6), M(560, 345), P(.6), M(480, 440)]),
        ('c02b', [M(300, 230), P(.8), M(600, 330), P(.8), M(726, 80), P(1.2), M(700, 130)]),
        ('c03', [S('c27-00.png'), Z(250, 175, 505), P(.3), M(388, 200), P(.5), M(468, 200), P(.6), M(486, 230),
                 P(.3), M(486, 420)]),
        ('c04', [S('c02-00.png'), Z()] + log('c04')),
        ('c05', log('c05') + [M(470, 260), P(.5), M(420, 320)]),
        ('c05b', [Z(0, 40, 790), M(447, 261), M(447, 345), P(.3), M(447, 430), P(.3), M(735, 261), M(735, 345),
                  M(735, 430)]),
        ('c06', c06),
        ('c07', log('c07')),
        ('c08', c08[:at]),
        ('c08s', c08[at:]),
        ('c09', log('c09') + [P(.4), M(520, 97)]),
        ('c10', patched('c10', Z(0, 20, 660), Z(0, 30, 790))),
        ('c10b', [Z(), M(290, 70), P(.5), M(290, 96), P(.5), M(290, 121), P(.5), M(540, 70), P(.5), M(540, 96)]),
        ('c11', c11),
        ('c12', patched('c12', Z(0, 40, 420), Z())),
        ('c13', log('c13') + [M(340, 245), P(.4), M(520, 245), P(.4), M(735, 245)]),
        ('c13b', [Z(176, 175, 624), M(440, 465), P(.7), M(735, 450), P(.7), M(735, 245), P(.7), M(560, 300)]),
        ('c14', patched('c14', Z(176, 190, 624), Z(176, 175, 624))),
        ('c15', [Z(176, 175, 624), M(560, 250), P(.8), M(532, 246)]),
        ('c16', log('c16') + log('c16b')),
        ('c16c', [Z(176, 175, 624), M(300, 305), P(.8), M(215, 376), P(.8), M(230, 424), P(.8), M(240, 495),
                  P(.8), M(560, 330)]),
        ('c17', patched('c17', Z(176, 190, 624), Z(176, 175, 624)) + log('c17b')),
        ('c18', [Z(176, 175, 624), M(520, 257), P(1.2), M(700, 262), P(1.0), M(470, 300), P(.8), M(790, 250)]),
        ('c19', log('c19') + log('c19b')),
        ('c20', [Z()] + click(615, 545, 'c20c-03.png') + [P(.5)] + click(323, 247, 'c20d-01.png')
         + [Z(0, 30, 790), M(140, 230)]),
        ('c20b', [Z(0, 20, 800), M(300, 290), P(.5), M(520, 250), P(.5), M(690, 320), P(.5), M(118, 84)]),
        ('c21', [Z()] + click(615, 545, 'c21b-01.png') + [Z(176, 160, 620), M(470, 300)]),
        ('c21c', [Z(330, 340, 370), M(425, 440), P(1.2), M(540, 455), P(1.0), M(600, 425)]),
        ('c22', log('c22')),
        ('c23', log('c23')),
        ('c24', log('c24') + [M(420, 250), P(.6), M(440, 270), P(.6), M(460, 270), P(.6), M(480, 270)]),
        ('c25', log('c25') + [M(490, 300), P(.5), M(505, 380)]),
        ('c25b', [Z(360, 300, 370), M(440, 432), P(1.0), M(575, 440)]),
        ('c26', log('c26') + [M(280, 320), P(.6), M(440, 300)]),
        ('c27', log('c27') + [M(440, 260), P(.7), M(560, 260), P(.7), M(560, 400), P(.7), M(430, 400)]),
        ('c27b', [Z(250, 175, 505), M(345, 430), P(1.5), M(490, 450), P(1.0), M(540, 420)]),
        ('c28', log('c28') + [M(112, 386), P(.8), M(70, 398)]),
        ('c29', c29),
        ('c30', log('c30') + [M(470, 300), P(.8), M(600, 250), P(.8), M(330, 300), P(1.0), M(420, 440)]),
        ('c30b', [S('r-00.png'), Z(0, 116, 772), M(330, 440)] + [M(258, 477), ['press'], Z(), S('r-01.png'), M(400, 500)]),
        ('c30c', click(607, 538, 'r-04.png') + [Z(176, 30, 624), M(520, 99), P(1.5), Z(0, 40, 790), M(490, 375),
                                              P(1.2), M(640, 420)]),
        ('c31', [S('c21b-01.png'), Z(), P(.4), M(130, 230), P(1.5), M(480, 300), P(1.5),
                 M(560, 330), P(1.5), M(600, 450)]),
    ]


def voice(name):
    with wave.open('%s/voice/%s.wav' % (W, name)) as w:
        assert w.getnchannels() == 1 and w.getsampwidth() == 2
        return w.getframerate(), np.frombuffer(w.readframes(w.getnframes()), np.int16)


def plan():
    """For every cue its pictures: (still, pointer, camera from, camera to, how far, ring age)."""
    still, at, camera = None, (500.0, 400.0), FULL
    glide = [FULL, FULL, 1.0]      # from, to, seconds since start of the glide
    segments, frame_no = [], 0
    for name, ev in cues():
        rate, pcm = voice(name)
        say = len(pcm) / rate
        # time each event needs
        need, pos = [], at
        for e in ev:
            if e[0] == 'move':
                d = math.dist(pos, e[1])
                need.append(.3 + min(d, 700) / 750)
                pos = e[1]
            elif e[0] == 'press':
                need.append(.3)
            elif e[0] == 'state':
                need.append(.22)
            elif e[0] == 'pause':
                need.append(e[1])
            else:
                need.append(0)
        total = sum(need)
        length = max(say + GAP, total + .25)
        presses = [i for i, e in enumerate(ev) if e[0] == 'press']
        extra = [0.0] * len(ev)
        spare = length - total
        if presses:     # spread the clicks over the words: wait before each approach
            for i in presses:
                j = i - 1 if i and ev[i - 1][0] == 'move' else i
                extra[j] += min(spare * .8 / len(presses), 2.5)
        frames, t_end, ring = [], 0.0, None

        def emit(until, mover=None):
            nonlocal ring
            while len(frames) < round(until * FPS):
                t = len(frames) / FPS
                p = mover(t) if mover else at
                glide[2] += 1 / FPS
                k = min(1.0, glide[2] / .8)
                k = k * k * (3 - 2 * k)
                c = tuple(a + (b - a) * k for a, b in zip(glide[0], glide[1]))
                frames.append((still, (p[0], p[1]), c, ring))
                if ring is not None:
                    ring += 1 / FPS
                    if ring > .4:
                        ring = None

        for i, e in enumerate(ev):
            if extra[i]:
                t_end += extra[i]
                emit(t_end)
            start, t_end = t_end, t_end + need[i]
            if e[0] == 'state':
                still = e[1]
                emit(t_end)
            elif e[0] == 'zoom':
                k = min(1.0, glide[2] / .8)
                k = k * k * (3 - 2 * k)
                now = tuple(a + (b - a) * k for a, b in zip(glide[0], glide[1]))
                glide[0], glide[1], glide[2] = now, cam(e[1]), 0.0
                if i < 2 and ev[0][0] == 'state':
                    glide[0], glide[2] = glide[1], 1.0
            elif e[0] == 'move':
                a, b, s, d = at, tuple(e[1]), start, need[i] - .1

                def mover(t, a=a, b=b, s=s, d=d):
                    k = min(1.0, max(0.0, (t - s) / d))
                    k = k * k * (3 - 2 * k)
                    return (a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k)
                emit(t_end, mover)
                at = b
            elif e[0] == 'press':
                ring = 0.0
                emit(t_end)
            else:
                emit(t_end)
        emit(length)
        segments.append((name, frame_no, frames))
        frame_no += len(frames)
    return segments


def arrow():
    im = Image.new('RGBA', (12, 19))
    for y, row in enumerate(pointer.ARROW):
        for x, c in enumerate(row):
            if c != ' ':
                im.putpixel((x, y), (0, 0, 0, 255) if c == 'X' else (255, 255, 255, 255))
    return im.resize((24, 38), Image.NEAREST)


cache = {}


def base(still):
    if still not in cache:
        im = Image.new('RGB', (800 + 2 * PAD, 573), BG)
        im.paste(Image.open('%s/stills/%s' % (W, still)).convert('RGB').crop((0, 0, 800, 573)), (PAD, 0))
        cache[still] = im.resize((im.width * 2, im.height * 2), Image.NEAREST)
    return cache[still]


def picture(f, t, sprite):
    still, (px, py), (cx, cy, h), ring = f
    h *= 1 + .018 * (1 - math.cos(2 * math.pi * t / 11))    # the camera breathes a little
    w = h * 16 / 9
    if w <= 800:
        cx = min(max(cx, w / 2), 800 - w / 2)
    else:
        cx = 400
    if h <= 573:
        cy = min(max(cy, h / 2), 573 - h / 2)
    else:
        cy = 286.5
    big = base(still)
    x0, y0 = (cx - w / 2 + PAD) * 2, (cy - h / 2) * 2
    box = (x0, y0, x0 + w * 2, y0 + h * 2)
    # only the part in view is copied, and the pointer drawn on it
    ox, oy = math.floor(x0) - 2, math.floor(y0) - 2
    part = big.crop((ox, oy, math.ceil(box[2]) + 2, math.ceil(box[3]) + 2))
    if ring is not None:
        layer = Image.new('RGBA', part.size)
        r = 8 + ring * 60
        a = int(230 * (1 - ring / .42))
        X, Y = (px + PAD) * 2 - ox, py * 2 - oy
        ImageDraw.Draw(layer).ellipse((X - r, Y - r, X + r, Y + r), outline=(235, 120, 0, a), width=5)
        part.paste(layer, (0, 0), layer)
    part.paste(sprite, (round((px + PAD) * 2) - ox, round(py * 2) - oy), sprite)
    out = part.resize((1920, 1080), Image.BICUBIC, box=(box[0] - ox, box[1] - oy, box[2] - ox, box[3] - oy))
    if h > 561:     # paint the border past the bottom and top of the window
        d = ImageDraw.Draw(out)
        s = 1080 / h
        top, bottom = (0 - (cy - h / 2)) * s, (573 - (cy - h / 2)) * s
        if top > 0:
            d.rectangle((0, 0, 1920, top), fill=BG)
        if bottom < 1080:
            d.rectangle((0, bottom, 1920, 1080), fill=BG)
    return out


def render(seg):
    name, first, frames = seg
    path = '%s/seg-%s.mp4' % (OUT, name)
    p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '1920x1080',
                          '-r', str(FPS), '-i', 'pipe:0', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '19',
                          '-threads', '1', '-pix_fmt', 'yuv420p', path], stdin=subprocess.PIPE)
    sprite = arrow()
    for i, f in enumerate(frames):
        p.stdin.write(picture(f, (first + i) / FPS, sprite).tobytes())
    p.stdin.close()
    assert p.wait() == 0
    return path


def main():
    os.makedirs(OUT, exist_ok=True)
    segments = plan()
    total = sum(len(s[2]) for s in segments)
    print('length %.1f s' % (total / FPS))
    with open(OUT + '/timeline.tsv', 'w') as f:
        for name, first, frames in segments:
            f.write('%s\t%.2f\t%.2f\n' % (name, first / FPS, len(frames) / FPS))
    if 'check' in sys.argv:
        return
    with Pool(4) as pool:
        paths = pool.map(render, segments, chunksize=1)
    rate = voice('c01')[0]
    track = np.zeros(round(total / FPS * rate), np.int16)
    for name, first, frames in segments:
        r, pcm = voice(name)
        assert r == rate
        a = round((first / FPS + .1) * rate)
        track[a:a + len(pcm)] = pcm[:len(track) - a]
    with wave.open(OUT + '/voice.wav', 'wb') as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(rate)
        w.writeframes(track.tobytes())
    with open(OUT + '/list.txt', 'w') as f:
        f.writelines("file '%s'\n" % os.path.basename(p) for p in paths)
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-i', OUT + '/list.txt', '-i', OUT + '/voice.wav',
                    '-c:v', 'copy', '-af', 'loudnorm=I=-16:TP=-2.5:LRA=11', '-ar', '48000', '-c:a', 'aac', '-b:a', '160k',
                    '-shortest', '-movflags', '+faststart', OUT + '/dress-shop-4.mp4'], check=True)
    print('done')


if __name__ == '__main__':
    main()
