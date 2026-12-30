#!/usr/bin/env python3
"""cut.py WORK TAKE OUT.mp4 - cuts the recorded take to 1920x1080, 30 a second: zooms on what is talked about,
a title over the opening, the narration lines laid where their cues began, loudness like the other films."""
import json, math, subprocess, sys, wave
from PIL import Image, ImageChops, ImageDraw, ImageFont

W, TAKE, OUT = sys.argv[1:4]
FPS = 30
marks = json.load(open(TAKE + '-marks.json'))
rate = subprocess.check_output(['ffprobe', '-v', 'error', '-select_streams', 'v', '-show_entries', 'stream=avg_frame_rate',
                                '-of', 'csv=p=0', TAKE + '.avi'], text=True).strip().split('/')
HZ = float(rate[0]) / float(rate[1] if len(rate) > 1 else 1)

SRC_W, SRC_H, PAD = 640, 400, 44          # the screen is padded sideways so that the whole of it is a 16:9 view too
BACK = 24
def rect(x, y, w):                        # a 16:9 view, in screen pixels
    return (x + PAD, y, w, w * 9 / 16)
VIEWS = {
    'full': (PAD + 320 - 400 * 8 / 9, 0, 400 * 16 / 9, 400),
    'icons': rect(0, 14, 384), 'iconslow': rect(0, 176, 384),
    'units': rect(160, 118, 320), 'mid': rect(128, 100, 384), 'attr': rect(124, 101, 400), 'library': rect(128, 101, 384),
    'work': rect(70, 46, 540), 'low': rect(100, 196, 360), 'status': None, 'workstatus': None, 'gable': rect(150, 40, 340), 'door': rect(164, 176, 300),
    'hinge': rect(132, 36, 400), 'textbox': rect(33, 62, 576), 'workright': rect(300, 66, 340),
    'print': None, 'drawing': rect(83, 44, 626),
}
PIP = {'status', 'workstatus'}            # these keep the whole screen and show the X, Y readout large
VIEWS['status'] = VIEWS['workstatus'] = VIEWS['full']
VIEWS['print'] = rect(70, 68, 500)
PIP_BOX = (496, 1, 634, 17)               # X: and Y: at the right of the menu bar

# ---- timeline: every output frame's source frame and view
cues, plan, t = [], [], 0
current = 'full'
for m in marks:
    length = (m['end'] - m['start']) / HZ              # seconds recorded for this cue
    voice = m['voice']
    # where the hands work on long after the words have stopped, the tail runs faster (2.5 times at most)
    knee, tail_out = length, 0.0
    if length - voice > 3.0:
        knee = voice + 0.8
        tail_out = max((length - knee) / 2.5, voice + 3.0 - knee)
    out = knee + tail_out
    n = max(1, round(out * FPS))
    cues.append((m['cue'], t, voice, n))
    for k in range(n):
        s = k / FPS
        if s > knee: s = knee + (s - knee) * (length - knee) / tail_out
        src = m['start'] + round(s * HZ)
        for f, v in m['views']:
            if f <= src + 1: current = v
        plan.append((src, current, m['cue']))
    t += n
total = len(plan)
print('frames', total, 'seconds %.1f' % (total / FPS), 'source rate', HZ)

# ---- narration
sr = None
for name, start, length, n in cues:
    with wave.open(f'{W}/voice/{name}.wav') as w:
        if sr is None:
            sr = w.getframerate(); track = bytearray(int(total / FPS * sr) * 2)
        data = w.readframes(w.getnframes())
    at = int((start / FPS + 0.15) * sr) * 2
    data = data[:len(track) - at]
    track[at:at + len(data)] = data
with wave.open(W + '/narration.wav', 'wb') as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes(bytes(track))
spec = 'loudnorm=I=-16.5:TP=-1.5:LRA=8'
r = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', W + '/narration.wav', '-af', spec + ':print_format=json',
                    '-f', 'null', '-'], capture_output=True, text=True, check=True)
j, _ = json.JSONDecoder().raw_decode(r.stderr[r.stderr.rfind('{'):])
loud = (spec + f":measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}"
        f":measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true")

# ---- source frames, read once, in order
dec = subprocess.Popen(['ffmpeg', '-v', 'error', '-threads', '2', '-i', TAKE + '.avi', '-map', '0:v', '-fps_mode', 'passthrough',
                        '-f', 'rawvideo', '-pix_fmt', 'gray', '-'], stdout=subprocess.PIPE)
index, frame = -1, None
def source(n):
    global index, frame
    while index < n:
        d = dec.stdout.read(SRC_W * SRC_H)
        if len(d) < SRC_W * SRC_H: break
        frame, index = d, index + 1
    return frame

def canvas(data):
    c = Image.new('L', (SRC_W + 2 * PAD, SRC_H), BACK)
    c.paste(Image.frombytes('L', (SRC_W, SRC_H), data), (PAD, 0))
    return c

def render(data, r):
    x, y, w, h = r
    c = canvas(data)
    k = max(3, math.ceil(1920 / w - 1e-6))
    x0, y0 = math.floor(x), math.floor(y)
    x1, y1 = math.ceil(x + w), math.ceil(y + h)
    part = Image.new('L', (x1 - x0, y1 - y0), BACK)
    part.paste(c, (-x0, -y0))
    big = part.resize((part.width * k, part.height * k), Image.NEAREST)
    return big.resize((1920, 1080), Image.BOX, box=((x - x0) * k, (y - y0) * k, (x - x0 + w) * k, (y - y0 + h) * k))

font = '/usr/share/fonts/truetype/dejavu/DejaVuSans'
F1 = ImageFont.truetype(font + '-Bold.ttf', 64)
F2 = ImageFont.truetype(font + '.ttf', 38)

# the opening shows the finished drawing, taken from the last cue's last frame
END_SRC = marks[-1]['end'] - 3
def grab(n):
    return subprocess.check_output(['ffmpeg', '-v', 'error', '-i', TAKE + '.avi', '-vf', f'select=eq(n\\,{n})', '-frames:v', '1',
                                    '-f', 'rawvideo', '-pix_fmt', 'gray', '-'])
whole = Image.frombytes('L', (SRC_W, SRC_H), grab(END_SRC))
whole.paste(whole.crop((504, 348, 576, 396)), (576, 348))       # the parked pointer, covered with the same empty grid
end_screen = whole.crop((150, 40, 622, 398))
end_screen = end_screen.resize((end_screen.width * 5, end_screen.height * 5), Image.NEAREST)
end_screen = end_screen.resize((round(end_screen.width * 860 / end_screen.height), 860), Image.BOX)
card = Image.new('L', (1920, 1080), 255)
card.paste(end_screen, ((1920 - end_screen.width) // 2, 20))
def title_card(u):
    """the drawing creeps closer (u from 0 to 1) above a still title bar"""
    w, h = 1920 / (1 + 0.05 * u), 1080 / (1 + 0.05 * u)
    im = card.resize((1920, 1080), Image.BICUBIC, box=((1920 - w) / 2, (900 - h * 900 / 1080) / 2, (1920 + w) / 2, (900 - h * 900 / 1080) / 2 + h))
    d = ImageDraw.Draw(im)
    d.rectangle((0, 900, 1920, 1080), fill=20)
    d.text((960, 955), 'A smokehouse front', font=F1, fill=255, anchor='mm')
    d.text((960, 1028), 'MiniDraft 1.10   ·   Atari ST   ·   1992', font=F2, fill=215, anchor='mm')
    return im
CARD_END = cues[1][1] - 6                 # over the first line
FADE = 15

enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'gray', '-s', '1920x1080', '-r', str(FPS),
                        '-i', '-', '-i', W + '/narration.wav', '-map', '0:v', '-map', '1:a', '-af', loud,
                        '-c:v', 'libx264', '-preset', 'medium', '-crf', '17', '-threads', '4', '-pix_fmt', 'yuv420p',
                        '-c:a', 'aac', '-b:a', '160k', '-ar', '48000', '-movflags', '+faststart',
                        '-metadata', 'title=A smokehouse front in MiniDraft 1.10 (Atari ST, 1992)', OUT], stdin=subprocess.PIPE)
MOVE = 18                                 # frames that a change of view takes
shown = VIEWS['full']; goal = 'full'; from_rect = shown; since = MOVE
last_key, last_img = None, None
for i, (src, name, cue) in enumerate(plan):
    if name != goal:
        from_rect, goal, since = shown, name, 0
    since += 1
    u = min(1, since / MOVE); e = u * u * (3 - 2 * u)
    shown = tuple(a + (b - a) * e for a, b in zip(from_rect, VIEWS[goal]))
    data = source(src)
    key = (data, tuple(round(v, 2) for v in shown), goal in PIP)
    if key != last_key:
        img = render(data, shown)
        if goal in PIP:
            x0, y0, x1, y1 = PIP_BOX
            inset = Image.frombytes('L', (SRC_W, SRC_H), data).crop(PIP_BOX).resize(((x1 - x0) * 6, (y1 - y0) * 6), Image.NEAREST)
            px, py = 1920 - 96 - inset.width - 30, 1080 - inset.height - 40
            ImageDraw.Draw(img).rectangle((px - 6, py - 6, px + inset.width + 5, py + inset.height + 5), fill=0)
            img.paste(inset, (px, py))
        last_key, last_img = key, img
    img = last_img
    if i < CARD_END + FADE:
        a = 1 if i < CARD_END else 1 - (i - CARD_END) / FADE
        img = Image.blend(img, title_card(min(1, i / (CARD_END + FADE))), a)
    if i > total - 30:
        img = Image.blend(img, Image.new('L', img.size, 0), 1 - (total - i) / 30)
    enc.stdin.write(img.tobytes())
enc.stdin.close()
if enc.wait(): sys.exit('encoder failed')
dec.kill()
with open(W + '/timeline.tsv', 'w') as f:
    for name, start, length, n in cues:
        f.write(f'{name}\t{start / FPS:.2f}\t{length:.2f}\t{n / FPS:.2f}\n')
print('done')
