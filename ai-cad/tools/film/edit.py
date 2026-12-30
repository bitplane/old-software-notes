#!/usr/bin/env python3
"""Cut the AI-CAD film: edit.py WORKDIR VOICEDIR OUT.mp4 [--speak SPEAK] . Takes are WORKDIR/rec/NAME.npz+.json (rec.py)."""
import json, subprocess, sys, wave, re
from pathlib import Path
import numpy as np
from PIL import Image
W, V, OUT = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3]); FPS = 30
CUR = np.load(W/'scripts/cursor.npy').astype(np.int16)
SHAPE = (CUR.sum(2) == 144) | (CUR.sum(2) == 765)
ch, cw = SHAPE.shape

LINES = [  # id, words
 ('01', "There was a sorghum mill behind this barn. A mule walked round it all day and turned the rollers. We want to set it back up where it stood."),
 ('02', "The mill's gone. All I can find is three stones from the edge of the path. That's enough to find the middle."),
 ('02b', "Nobody drew it out when it was new, and there's nobody left who walked round it. So those stones are all the plan there is."),
 ('03', "This is Ay Eye CAD, one point one three, for the Japanese P C ninety-eight, from nineteen ninety-five. It's for land surveying. It keeps points and works out new ones."),
 ('04', "It's all in Japanese, so here's what I need. The top one registers points. Next is traverse, for angles and distances. Then calculations. And down here are the files."),
 ('04b', "The white one is for laying out roads, and it was never finished. That's all right. I've got no road."),
 ('05', "I start with two corners of the barn, since the barn isn't going anywhere."),
 ('06', "Point one is W, the west corner. I'll call it a hundred north and a hundred east, so nothing comes out negative."),
 ('07', "E is the east corner. The wall's twenty-four meters long. X is north here and Y is east, which is how a surveyor has it."),
 ('07b', "There's the barn wall, both ends of it. The program fits the picture by itself, so I never have to go hunting for my work."),
 ('08', "Back to the menu, and into radial traverse. That's one spot for the instrument, and a shot to everything I can see from it."),
 ('09', "I stood at the east corner and looked back along the wall at the west one. That's zero."),
 ('10', "First stone. Thirty-three degrees, eleven minutes to the right. You type it with a point after the degrees. Seventeen meters and nine centimeters."),
 ('11', "Second stone. Third stone."),
 ('12', "It hasn't kept them yet. This button puts them in the list with the corners."),
 ('12b', "Now it puts them where they belong. North is up, the barn wall runs along the bottom, and the stones make a lopsided little triangle."),
 ('13', "Now the part I came for. Under calculations there's one that takes three points and gives the circle."),
 ('14', "Stone one, two, three. There's the path."),
 ('14b', "Six meters and ten from the middle, so a sweep about twenty feet long."),
 ('14c', "Any three points that aren't in a straight line have just one circle through them. Doing that with stakes and string takes an afternoon, and two people who are still on speaking terms."),
 ('15', "It'll throw the middle away unless I name it. M, I, D."),
 ('16', "A coordinate's no good to a man with a shovel. So I drop a square line from the middle to the barn wall."),
 ('17', "Thirteen meters twenty along the wall from the west corner. Then square off it, fourteen thirty-five. That's where we dig."),
 ('17b', "I can pull those two off with a tape and a carpenter's square, and be within a finger's width by supper."),
 ('18', "While I'm here I'll lay out eight posts for a rope, so folks stay off the path. This time I stand in the middle and start from the first stone."),
 ('19', "Every forty-five degrees, seven meters twenty out. That's a good meter outside the stones."),
 ('19b', "Ninety. A hundred thirty-five. And on around. A name, an angle and a distance for each one. The distance never changes, so all I'm doing is counting by forty-fives. It's going round in a circle, same as the mule did. Only I get to sit down. Then into the list with all eight."),
 ('20', "I don't take its word for it. Any three posts ought to give me the same middle, and the circle ought to run through the other five."),
 ('21', "And it does. Same middle, seven twenty all round."),
 ('21b', "If I'd typed one post wrong, the ring would have come out different, and I'd see it here instead of out in the grass with a post hole digger."),
 ('22', "I'll save it. It's a plain text file, points and nothing else."),
 ('22b', "And there's the list to take outside."),
 ('22c', "Number, name, north, east, and height, which I never bothered with. Fourteen points, out of two corners and three rocks."),
 ('23', "It won't draw you a line you can keep. But it told me where to put the shovel."),
]
if '--speak' in sys.argv:
    V.mkdir(exist_ok=True)
    for i, t in LINES:
        if not (V/(i+'.wav')).exists(): subprocess.run([sys.argv[sys.argv.index('--speak')+1], str(V/(i+'.wav')), t], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=300)
    sys.exit()

takes = {}
for n in 'menu entry tomenu trmenu trpick trav1 reg1 tocalc circ perp trav2 reg2 tocalc2 check save list'.split():
    takes[n] = (np.load(W/f'rec/{n}.npz')['f'].copy(), json.load(open(W/f'rec/{n}.json')))
# tidy: the real-time clock, the DOS prompt that flashes between parts of the program, the name of the helper file
clean = takes['menu'][0][0].copy()
stones = takes['trav2'][0][0][17:33, 473:531].copy()
for f, _ in takes.values():
    for a in f:
        a[17:33, 549:622] = a[25, 545]
        a[31:47, 0:40] = clean[31:47, 0:40]
        if np.abs(a[17:33, 473:531].astype(int) - stones).mean() < 3: a[17:33, 473:531] = a[25, 545]

def find(a):
    a = a.astype(np.int16); pts = np.argwhere(SHAPE)[::3]; h, w = 400-ch, 640-cw
    s = np.zeros((h, w), np.int16)
    for y, x in pts: s += (np.abs(a[y:y+h, x:x+w] - CUR[y, x]).sum(2) < 30)
    y, x = np.unravel_index(s.argmax(), s.shape)
    return (int(x), int(y)) if s[y, x] >= .85*len(pts) else None

def actions(name):
    f, log = takes[name]; out = []; i = 0; prev = log[0]['f']
    while i < len(log):
        e = log[i]
        if e['kind'] == 'move':
            j = i
            while j < len(log) and log[j]['kind'] == 'move': j += 1
            a0 = find(f[prev]); a1 = tuple(log[j-1]['p']); end = f[log[j-1]['f']]
            if a0 and abs(a0[0]-a1[0]) + abs(a0[1]-a1[1]) > 24:
                bg = f[prev].copy(); x, y = a0
                bg[y:y+ch, x:x+cw] = end[y:y+ch, x:x+cw]
                out.append(dict(k='glide', bg=bg, a=a0, b=a1, end=end))
            else: out.append(dict(k='wait', im=end))
            prev = log[j-1]['f']; i = j; continue
        if e['kind'] != 'start':
            out.append(dict(k=e['kind'], im=f[e['f']], key=e.get('key')))
        prev = e['f']; i += 1
    return out
A = {n: actions(n) for n in takes}

def upto(acts, key, nth=1):
    "index of the nth key event equal to key"
    c = 0
    for i, a in enumerate(acts):
        if a['k'] == 'key' and a['key'] == key:
            c += 1
            if c == nth: return i
    raise SystemExit(f'no key {key} {nth}')

def natural(a):
    if a['k'] == 'glide': return .4 + min(.8, ((a['a'][0]-a['b'][0])**2 + (a['a'][1]-a['b'][1])**2)**.5 / 450)
    if a['k'] == 'key': return .4 if a['key'] == 'Return' else .17
    return {'press': .25, 'release': .45, 'wait': .25}[a['k']]

def R(x, y, w): return (x + w/2, y + w*9/32, w)
FULL = R(-36, 0, 712); NEAR = R(-4, 14, 648); MENU = R(160, 42, 490); ENTRY = R(215, 55, 425); PLOT = R(0, 44, 575)
PANEL = R(215, 62, 425); RING = R(55, 46, 370); FIG = R(290, 90, 350); PFIG = R(190, 132, 455); RING8 = R(45, 54, 390)
LIST = R(5, 58, 510); FILE = R(200, 0, 455)

done = A['check']; FINAL = [a for a in done if 'im' in a][-1]['im']
def still(im): return [dict(k='wait', im=im)]
e = A['entry']; cut = upto(e, 'E')
t = A['trav1']; s1 = upto(t, 'S') ; s2 = upto(t, 'S', 2)
c = A['circ']; k1 = upto(c, 'S'); m = upto(c, 'M')
tv = A['trav2']; p1 = upto(tv, 'P'); p3 = upto(tv, 'P', 3)
mn = A['menu']; g = [i for i, a in enumerate(mn) if a['k'] == 'glide']
circ_res = c[m-1]['im']
PLAN = {  # actions, view at the start of the line, view at its end, (view change point)
 '01': (still(FINAL), FULL, RING8), '02': (still(FINAL), RING8, NEAR), '03': (still(A['menu'][0]['im']), FULL, NEAR),
 '04': (mn[:g[-1]], MENU, R(170, 46, 480)), '05': (mn[g[-1]:], MENU, ENTRY),
 '06': (e[:cut], ENTRY, R(230, 62, 400)), '07': (e[cut:], ENTRY, PLOT),
 '08': (A['tomenu']+A['trmenu']+A['trpick'], FULL, NEAR), '09': (t[:s1], NEAR, PANEL),
 '10': (t[s1:s2], PANEL, R(232, 56, 412)), '11': (t[s2:], FULL, NEAR), '12': (A['reg1'], FULL, PLOT),
 '13': (A['tocalc']+c[:k1], FULL, NEAR), '14': (c[k1:m], FULL, R(20, 40, 610)), '14b': (still(circ_res), R(100, 42, 550), R(126, 50, 515)),
 '15': (c[m:], R(126, 50, 515), FULL), '16': (A['perp'], FULL, NEAR), '17': (still(A['perp'][-1]['im']), PFIG, R(205, 140, 436)),
 '18': (tv[:p1], FULL, NEAR), '19': (tv[p1:p3], R(30, 36, 600), NEAR), '19b': (tv[p3:]+A['reg2'], FULL, NEAR),
 '20': (A['tocalc2']+A['check'], FULL, NEAR), '21': (still(FINAL), RING8, R(126, 50, 515)),
 '22': (A['save'], FILE, R(240, 6, 400)), '22b': (A['list'], LIST, R(20, 68, 480)), '23': (still(FINAL), RING8, FULL),
}

PLAN.update({'02b': (still(FINAL), NEAR, RING8), '04b': (still(mn[g[-2]]['end']), R(170, 46, 480), MENU), '07b': (still(e[-1]['im']), PLOT, NEAR),
 '12b': (still(A['reg1'][-1]['im']), PLOT, R(20, 44, 560)), '14c': (still(circ_res), R(20, 40, 610), R(50, 46, 420)),
 '17b': (still(A['perp'][-1]['im']), NEAR, FULL), '21b': (still(FINAL), NEAR, RING8), '22c': (still(A['list'][-1]['im']), R(20, 68, 480), LIST)})

enc = subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1920x1080','-r',str(FPS),'-i','-',
    '-c:v','libx264','-preset','veryfast','-crf','17','-pix_fmt','yuv420p','-threads','4',str(W/'picture.mp4')], stdin=subprocess.PIPE)
big_key, big = None, None
def emit(im, view, pointer=None):
    global big_key, big
    key = (id(im), pointer)
    if key != big_key:
        a = im
        if pointer:
            a = im.copy(); x, y = pointer; h, w = min(ch, 400-y), min(cw, 640-x)
            a[y:y+h, x:x+w][SHAPE[:h, :w]] = CUR[:h, :w][SHAPE[:h, :w]]
        big_key, big = key, Image.fromarray(a).resize((2560, 1600), 0)
    cx, cy, w = view; h = w*9/16
    out = big.transform((1920, 1080), Image.AFFINE, (4*w/1920, 0, 4*(cx-w/2), 0, 4*h/1080, 4*(cy-h/2)), Image.BILINEAR, fillcolor=(11, 18, 22))
    enc.stdin.write(out.tobytes())
smooth = lambda u: u*u*(3-2*u)
prevview = None; audio = []; total = 0; marks = []; last = FINAL
for lid, words in LINES:
    acts, v0, v1 = PLAN[lid]
    with wave.open(str(V/(lid+'.wav'))) as wv:
        rate = wv.getframerate(); pcm = wv.readframes(wv.getnframes()); dur = wv.getnframes()/rate
    nat = sum(map(natural, acts))
    scale = max(1.0, min(2.4, dur*.88/nat)) if len(acts) > 1 else 1.0
    n = round(max(dur + .45, nat*scale + .3)*FPS)
    seq = []                       # one (picture, pointer) for every frame of the line
    for a in acts:
        k = max(2, round(natural(a)*scale*FPS))
        if a['k'] == 'glide':
            g_ = min(k, round(natural(a)*1.25*FPS))
            for i in range(g_):
                u = smooth((i+1)/g_); seq.append((a['bg'], tuple(round(p+(q-p)*u) for p, q in zip(a['a'], a['b']))))
            seq += [(a['end'], None)]*(k-g_)
        else: seq += [(a['im'], None)]*k
    seq += [(seq[-1][0], seq[-1][1])]*max(0, n-len(seq)); n = len(seq)
    marks.append((lid, total/FPS, n/FPS))
    for i, (im, p) in enumerate(seq):
        # glide from the last view into this one in half a second, then drift slowly to the end view
        start = v0; u = smooth(i/max(1, n-1))*.5 + .5*i/max(1, n-1)
        view = tuple(x+(y-x)*u for x, y in zip(v0, v1))
        if prevview and i < 18:
            s = smooth(i/18); view = tuple(x+(y-x)*s for x, y in zip(prevview, view))
        emit(im, view, p)
    prevview = view; total += n
    samples = n*rate//FPS; lead = int(.15*rate)
    body = b'\0\0'*lead + pcm
    audio.append(body[:samples*2] + b'\0\0'*max(0, samples-len(body)//2))
enc.stdin.close(); assert enc.wait() == 0
with wave.open(str(W/'voice.wav'), 'wb') as o:
    o.setnchannels(1); o.setsampwidth(2); o.setframerate(rate); o.writeframes(b''.join(audio))
(W/'timeline.json').write_text(json.dumps(marks))
ln = 'loudnorm=I=-16.5:TP=-2.5:LRA=6'
r = subprocess.run(['ffmpeg','-hide_banner','-i',str(W/'voice.wav'),'-af',ln+':print_format=json','-f','null','-'], capture_output=True, text=True, check=True)
m_ = json.loads(re.search(r'\{[^{}]+\}', r.stderr)[0])
ln += f":measured_I={m_['input_i']}:measured_TP={m_['input_tp']}:measured_LRA={m_['input_lra']}:measured_thresh={m_['input_thresh']}:offset={m_['target_offset']}:linear=true"
subprocess.run(['ffmpeg','-v','error','-y','-i',str(W/'picture.mp4'),'-i',str(W/'voice.wav'),'-map','0:v','-map','1:a','-c:v','copy',
    '-af',ln+',aresample=48000,apad','-shortest','-ac','2','-c:a','aac','-b:a','160k','-movflags','+faststart',str(OUT)], check=True)
print('seconds', total/FPS)
