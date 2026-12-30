#!/usr/bin/env python3
"""The take, as stills: one per screen change and per step of a drag, with the pointer's targets logged.
Run in tools/box: rec.py PART...   (1 bowl, 2 pestle, 3 board and save, 4 restart and reopen, 5 turntable)"""
import json, os, struct, subprocess as sp, sys, time, zlib
W = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.environ['DISPLAY'] = ':384'
LOG = W + '/take/log.json'
S = json.load(open(LOG)) if os.path.exists(LOG) else dict(ev=[], n=0, last=None, mode='four', p=[640, 400], parts={})
SIZE = [1280, 720]; PARK = (1000, 712)
def x(*a): sp.run(['xdotool', *map(str, a)], check=True, timeout=30)
def grab():
    return sp.run(['import', '-window', 'root', '-crop', '%dx%d+0+0' % tuple(SIZE), '+repage', '-depth', '8', 'rgb:-'], stdout=sp.PIPE, check=True, timeout=30).stdout
def png(path, raw):
    w, h = SIZE; row = w * 3
    data = b''.join(b'\0' + raw[y * row:(y + 1) * row] for y in range(h))
    chunk = lambda t, d: struct.pack('>I', len(d)) + t + d + struct.pack('>I', zlib.crc32(t + d))
    open(path, 'wb').write(b'\x89PNG\r\n\x1a\n' + chunk(b'IHDR', struct.pack('>IIBBBBB', w, h, 8, 2, 0, 0, 0)) + chunk(b'IDAT', zlib.compress(data, 1)) + chunk(b'IEND', b''))
def black(raw):                                     # a solid black patch: Wine's repainting fault
    row = SIZE[0] * 3; pat = bytes(72)
    for y in range(24, SIZE[1] - 20, 6):
        i = raw.find(pat, y * row, (y + 1) * row)
        if i >= 0 and all(raw[i + k * row:i + k * row + 72] == pat for k in (4, 8, 12)): return (i % row // 3, y)
    return None
def real(px, py): x('mousemove', px, py)
def tap(px, py):
    real(px, py); time.sleep(.15); x('mousedown', 1); time.sleep(.1); x('mouseup', 1)
def fix():                                          # off camera: fill a view and put it back, which redraws
    for p in {'four': [(531, 397), (1070, 109)], 'C': [(1070, 109), (531, 397)], 'B': [(1070, 109), (1070, 109)]}[S['mode']]:
        tap(*p); time.sleep(1.2)
    real(*PARK); time.sleep(.8)
def ev(*a): S['ev'].append(list(a))
def still(repair=True, kind='frame', at=None):
    raw = grab()
    if repair and S['mode'] != 'none':
        for i in range(2):
            b = black(raw)
            if not b: break
            print('patch at', b, 'in', S['mode']); fix(); raw = grab()
        if black(raw): print('STILL PATCHED', S['n'])
    h = '%08x' % zlib.crc32(raw)
    if h == S.get('h'): f = S['last']
    else:
        S['n'] += 1; f = '%04d.png' % S['n']; png(W + '/take/' + f, raw); S['h'] = h; S['last'] = f
    ev(kind, f, *(at or []))
def line(n): ev('line', n); print('line', n, 'at frame', S['n'], flush=True)
def cam(cx, cy, w, dur=1.0): ev('cam', cx, cy, w, dur)
def move(px, py): ev('move', px, py); S['p'] = [px, py]; real(px, py)
def hover(px, py): move(px, py); time.sleep(1.2); still(False)
def click(px, py, settle=1.0, park=True, repair=True):
    move(px, py); time.sleep(.15); ev('press', px, py); x('mousedown', 1); time.sleep(.1); x('mouseup', 1)
    time.sleep(.15)
    if park: real(*PARK)
    time.sleep(settle); still(repair)
def menu(px, py, settle=.8): click(px, py, settle, park=False, repair=False)
def drag(a, b, c, d, btn=1, n=18, settle=.8):
    move(a, b); time.sleep(.2); ev('press', a, b, btn); x('mousedown', btn); time.sleep(.25)
    for i in range(1, n + 1):
        px, py = round(a + (c - a) * i / n), round(b + (d - b) * i / n); real(px, py); time.sleep(.12); still(False, 'drag', [px, py])
    S['p'] = [c, d]; x('mouseup', btn); time.sleep(.2); real(*PARK); time.sleep(settle); still()
def keys(*k, settle=.6, repair=True): x('key', '--delay', 100, *k); time.sleep(settle); still(repair)
def typed(s):
    x('key', '--delay', 80, 'End', 'shift+Home'); time.sleep(.2); still(False)
    for c in s: x('type', '--', c); time.sleep(.12); still(False, 'type')
def rest(s): ev('wait', s)
ADD, SEL, PEAK, LATHE, EXT, MOVE, SCALE = (184, 85), (109, 85), (460, 85), (311, 85), (334, 85), (17, 85), (40, 85)
FULL = (640, 360, 1280); TOOLS = (320, 180, 640); C = (600, 330, 900); DLG = (640, 370, 660); SIDE = (960, 330, 640)
def colour(r, g, b):
    click(1246, 364, 1.6, park=False, repair=False); cam(640, 362, 760)
    move(845, 435); tap(845, 435); ev('press', 845, 435); time.sleep(.3); typed(str(r))
    x('key', 'Tab'); typed(str(g)); x('key', 'Tab'); typed(str(b)); time.sleep(.3); click(457, 505, 1.6)
def value(px, py, s):
    click(px, py, .4, park=False, repair=False); typed(s)
def dialog(y, vals):                                # Model > Translate / Rotate / Scale
    cam(*TOOLS); menu(127, 37); menu(150, y, 1.4); cam(*DLG)
    for yy, v in zip((309, 351, 393), vals):
        if v is not None: value(640, yy, v)
    click(598, 439, 1.6)
def insert(px, py):
    cam(*TOOLS); menu(127, 37); move(150, 55); time.sleep(.9); still(False); hover(px, py); click(px, py, 2.2)

def part1():
    still(); line('04'); cam(*FULL); rest(.5); move(270, 250); rest(.5); move(270, 560); rest(.4); move(808, 560); rest(.4); move(808, 250); rest(.6)
    S['mode'] = 'four'; click(531, 397, 1.8); S['mode'] = 'C'
    line('05'); cam(*TOOLS); click(159, 58); hover(*ADD); click(*ADD, repair=False); cam(600, 330, 800); drag(540, 397, 632, 397)
    line('06'); cam(640, 300, 760)
    click(*ADD); drag(632, 397, 628, 372, n=8); click(*ADD); drag(628, 372, 598, 353, n=8)
    line('07'); click(*ADD); drag(598, 353, 671, 301, n=12); click(*ADD); drag(671, 301, 696, 197, n=14)
    line('08'); click(*ADD); drag(696, 197, 668, 197, n=6); click(*ADD); drag(668, 197, 644, 281, n=10); click(*ADD); drag(644, 281, 540, 310, n=14); cam(620, 300, 700)
    line('09'); cam(*TOOLS); click(*SEL); cam(670, 215, 480); drag(650, 185, 715, 215, n=12); cam(440, 210, 820); hover(*PEAK); click(*PEAK); cam(670, 250, 520); rest(.6)
    line('10'); cam(*C); click(*SEL); drag(612, 362, 650, 412, n=10); click(*PEAK); cam(640, 350, 520); rest(.4)
    line('11'); cam(*TOOLS); menu(83, 37); click(88, 56, 1.2); hover(*LATHE); click(*LATHE, settle=2.5)
    line('12'); cam(560, 290, 740); move(540, 130); rest(.6); move(350, 200); rest(.4); move(730, 200); rest(.8)
def part2():
    line('13'); cam(*FULL); S['mode'] = 'four'; click(1070, 109, 2.5); menu(727, 109, 1.2); cam(810, 240, 620); click(754, 162, 3)
    line('14'); menu(882, 109, 1.2); click(954, 128, 3); cam(808, 240, 500); rest(.5)
    line('15'); cam(*SIDE); move(1246, 364); rest(.5); colour(224, 170, 45); cam(808, 240, 560); rest(.8)
    line('16'); cam(*SIDE); click(1105, 304, 1.8); insert(334, 125); cam(*FULL); rest(.5)
    line('17'); dialog(220, ['90', None, None]); cam(540, 450, 760); rest(.8)
    line('18'); cam(*FULL); S['mode'] = 'four'; click(531, 397, 1.8); S['mode'] = 'C'; drag(900, 300, 900, 450, btn=2, n=12); cam(560, 380, 800)
    cam(*TOOLS); click(*MOVE); cam(560, 420, 760); drag(540, 547, 540, 431, n=16); rest(.3)
    line('19'); cam(*TOOLS); hover(*EXT); click(*EXT); cam(560, 390, 640); drag(540, 431, 540, 354, n=18); rest(.5)
    line('20'); cam(*TOOLS); click(*SCALE); cam(590, 360, 640); drag(700, 354, 640, 354, n=16); rest(.4)
    line('21'); cam(*TOOLS); click(*MOVE); click(*EXT); cam(580, 270, 860); drag(540, 431, 540, 260, n=26); rest(.6)
    line('22'); insert(330, 57); cam(560, 380, 800); rest(.3); drag(540, 547, 540, 258, n=22); drag(700, 400, 700, 324, n=10); rest(.3)
    line('23'); cam(*TOOLS); menu(88, 37); click(88, 56, 1.2); dialog(220, [None, None, '-35']); cam(580, 290, 800); rest(.3); drag(700, 450, 758, 465, n=14); rest(.5)
    line('24'); cam(*FULL); S['mode'] = 'C'; click(1070, 109, 2.5); S['mode'] = 'four'; cam(*SIDE); colour(172, 40, 34); cam(808, 250, 560); rest(.8)
def part3():
    line('25'); cam(*SIDE); click(1105, 304, 1.8); insert(322, 142); cam(*FULL); rest(.3)
    line('26'); dialog(237, ['5.4', '0.4', '4.4']); cam(640, 360, 1150); rest(.4); dialog(203, [None, '-0.2', None]); cam(540, 500, 760); rest(.5)
    line('27'); cam(*SIDE); colour(36, 96, 64); cam(808, 250, 520); rest(.6)
    line('28'); cam(*FULL); S['mode'] = 'four'; click(1070, 109, 3); S['mode'] = 'B'
    for y in (128, 144, 171):
        cam(420, 190, 720); menu(369, 109, 1.0); click(390, y, 2.0)
    cam(*FULL); click(17, 85, .5); keys('Return', settle=2)
    line('29'); cam(560, 380, 1000); drag(350, 420, 750, 420, btn=3, n=60); cam(540, 380, 900); drag(700, 420, 300, 420, btn=3, n=40)
    line('30'); cam(*TOOLS); menu(14, 37, 1.0); menu(38, 108, 1.8); cam(*FULL); rest(.4); still(False)
    typed('C:\\t\\mortar.hmp'); rest(.6); keys('Return', settle=4)
def part4():
    line('31'); cam(*FULL); S['mode'] = 'none'; move(1269, 12); time.sleep(.2); ev('press', 1269, 12); x('mousedown', 1); time.sleep(.1); x('mouseup', 1); time.sleep(4); still(False); rest(1.0)
    sp.run(['bash', W + '/scripts/stop.sh'], timeout=60); sp.run(['bash', W + '/scripts/start.sh'], timeout=60); time.sleep(14); still(False)
    cam(640, 360, 800); click(640, 388, 9, park=False, repair=False); cam(*FULL); click(926, 16, 3); S['mode'] = 'four'; still()
    line('32'); cam(*TOOLS); menu(14, 37, 1.0); menu(32, 74, 1.8); cam(*FULL); still(False); typed('C:\\t\\mortar.hmp'); keys('Return', settle=6)
    cam(808, 250, 620); rest(1.5)
def part5():                                        # the model reopened on a bigger desktop and turned, for the two ends
    SIZE[:] = [1920, 1080]
    sp.run(['bash', W + '/scripts/stop.sh'], timeout=60); sp.run(['bash', W + '/scripts/start.sh', '1920x1080'], timeout=60); time.sleep(14)
    tap(960, 568); time.sleep(9); still(False, 'probe')

for p in sys.argv[1:]:
    if p in S['parts']: S['ev'] = S['ev'][:S['parts'][p]]
    S['parts'][p] = len(S['ev'])
    try: globals()['part' + p]()
    finally: json.dump(S, open(LOG, 'w'))
    print('part', p, 'done, frames', S['n'])
