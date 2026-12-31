#!/usr/bin/env python3
"""take.py - in the box, after boot.sh: draw the coach in RiscCAD while ffmpeg records the RISC OS screen.
Writes W/raw.mkv, W/take.json, W/shots/. REHEARSE=1: no recording, no waiting, pictures of each step."""
import json, os, signal, subprocess, time, wave
os.environ.setdefault('DN', '396'); os.environ['MODE'] = '1280x1024'
from acorn import *
R = os.environ.get('REHEARSE')
def dur(n):
    with wave.open(f'{W}/voice/{n}.wav') as w: return w.getnframes() / w.getframerate()
lines, cams = [], []; free = 0; current = None
def say(n, gap=.35):
    global free, current
    if R:
        if current and os.environ.get('ALLSHOTS'): shot(current)
        current = n
    else: time.sleep(max(0, free + gap - time.time()))
    t = time.time(); lines.append([t, n]); free = t + dur(n); print(n, round(t - begin, 1), flush=True)
def wait(before_end=0):
    if not R: time.sleep(max(0, free - before_end - time.time()))
def pause(s): time.sleep(.6 if R else s)
def snap(n):
    if R: time.sleep(.8); shot(n)
def cam(v, d=1.0): cams.append([time.time(), *v, d])
# camera: centre x, centre y, width of the 16:9 window on the 1280x1024 screen
ALL = (640, 360, 1280); COACH = (643, 390, 940); WIN = (600, 380, 500); ROOF = (643, 280, 900); WHEEL = (430, 500, 520)
TOPBAR = (400, 200, 800); LOW = (640, 660, 1280)
# screen places
def mm(x, y): return (round(49.4 + 3.3 * x), round(1071 - 3.3 * y))
NONE, GRID, END, CENT, MID = [(1240, y) for y in (109, 139, 199, 229, 289)]
T_LINE, T_CIRCLE, T_ARC, T_TEXT, T_DIM, T_SEL = [(23, y) for y in (135, 165, 195, 225, 285, 375)]
L_CUR, L_RECT = (1071, 575), (1159, 603)
HATCH, DIMS, LIGHT, HEAVY, BLACK = 181, 201, 221, 241, 261     # rows of the layer menu
SAVE, LAYERS, LSTYLE, PASTE, LIB, LNAME = [(x, 50) for x in (33, 133, 199, 340, 377, 642)]
def c(p, **k): click(*p, **k)
def at(x, y, **k): click(*mm(x, y), **k)
def rect(x1, y1, x2, y2): at(x1, y1); at(x2, y2, after=.5)
def stop(): click(640, 700, b=3, after=.4)                 # Adjust ends a chain
def keys(k, after=.6): key(k); pause(after)
def ctrlclick(p):
    move(*p); raw('Control_L', 1); pause(.4); click(*p, t=.05); pause(.3); raw('Control_L', 0)
def field(p, v):
    c(p, after=.3); key('Control_L+u'); pause(.3); typed(str(v), .15); pause(.4)
def box(x1, y1, x2, y2):                                    # Select > Window
    move(640, 700); keys('Control_L+w', 1.2); at(x1, y1, after=1.0); at(x2, y2, after=.8)
def layer(y): c(LNAME, after=.9); snap('menu%d' % y); click(690, y, after=.6)

FILL_AT = (850, 256)
DIM_H, DIM_V = (220, 590), (100, 620)
DS_TEXT, DS_ARROW, DS_OK = (760, 692), (760, 724), (772, 772)
QUIT, DIR_D, COACHFILE = (1157, 968), (155, 478), (74, 505)
def story():
    cam(ALL, .1); say('lay'); c(LAYERS, after=1.2); cam((330, 480, 660)); snap('layers0')
    for y, n in ((407, 3), (429, 6), (363, 6)):
        if y == 429: say('lay2')
        if y == 363: say('lay3')
        for i in range(n): click(416, y, after=.35)
    click(363, 451, after=.5); click(389, 451, after=.8); snap('layers1'); c((496, 556), after=1.0); cam(ALL)
    # the window, once
    say('win'); cam(WIN, 1.5); c(T_LINE, b=3, after=.8); drag(150, 105, 1150, 545); c(L_RECT, after=.5)
    rect(150, 196, 178, 232); rect(154, 200, 174, 228); wait(1.0)
    say('mid'); c(L_CUR, after=.4); c(MID, after=.5); at(154, 214); at(174, 214, after=.5); stop(); snap('windraft')
    say('grp'); c(T_SEL, after=.5); move(640, 640); keys('Control_L+a'); keys('Control_L+g', 1.0)
    c(END, after=.6); ctrlclick(mm(150, 196)); pause(1.0); snap('pinned')
    say('sym'); move(600, 420); keys('Control_L+c', .8); keys('Shift_L+F3', 1.2); cam((640, 420, 640)); snap('savesym')
    say('sym2'); field((640, 452), 'CoachWin'); snap('savesym2'); c((804, 452), after=1.2)
    cam(WIN); say('del'); move(640, 420); keys('Control_L+k', 1.0); snap('delbox'); keys('Return', .8); c(GRID, after=.5)
    # roof
    say('roof'); cam(ROOF); layer(HATCH); c(T_LINE, after=.6); say('roof2')
    at(68, 250, after=1.3); at(68, 244, after=.6); at(292, 244, after=.6); at(292, 250, after=.4); stop(); at(82, 264); at(278, 264, after=.4); stop(); snap('roofsides')
    say('arcs'); cam((320, 280, 560)); c(T_ARC, after=.6); at(82, 250); at(82, 264); at(68, 250, after=.8)
    cam((965, 280, 560), 1.2); at(278, 250); at(292, 250); at(278, 264, after=.8); snap('arcs')
    say('fill'); cam(ROOF); c(T_SEL, after=.5); box(60, 236, 300, 272); say('fill1'); snap('roofsel'); keys('Control_L+g', .8)
    keys('Control_L+f', 1.5); cam((840, 500, 900)); snap('fillwin')
    say('fill2'); click(825, 176, after=.1); click(825, 176, t=.05, after=1.2); snap('fill1'); click(*FILL_AT, after=1.2); snap('fill2'); click(1134, 393, after=2.0); say('fill3'); c(T_SEL, after=.4); c(T_SEL, after=.4); snap('filled')
    # body
    say('body'); cam(TOPBAR); layer(HEAVY); c(LSTYLE, after=1.2); cam((400, 400, 900)); snap('lstyle')
    def thick(row, settle=1.2):                            # line style box is open
        c((380, 348), after=1.0); click(424, row, after=1.2); wait(.5); c((378, 394), after=settle)
    say('body0'); thick(458)
    say('body2'); cam(COACH); c(T_LINE, after=.6); c(L_RECT, after=.5); rect(76, 178, 284, 244); snap('body')
    say('ins'); cam(LOW); layer(LIGHT); c(LIB, after=1.5); say('ins1'); drag(600, 60, 600, 700); pause(.5); snap('libmoved'); c((460, 756), after=1.5); wait(1.0); snap('lib'); c((766, 984), after=1.0)
    say('ins2')
    for x in (86, 126, 166, 206, 246): at(x, 196, after=.8)
    stop(); say('ins3'); c((698, 984), after=1.0); snap('windows')
    say('whl'); cam(WHEEL, 1.5); layer(BLACK); c(LSTYLE, after=1.0); thick(438, 1.0)
    say('whl2'); c(T_LINE, after=.5); c(L_CUR, after=.4); at(92, 167, after=1.3); at(92, 176, after=.6); stop(); snap('spoke')
    c(T_SEL, after=.5); at(92, 172, after=.8); say('pin2'); ctrlclick(mm(92, 163)); pause(.8)
    say('pol'); cam((760, 500, 900)); menu(600, 300, after=.8); move(600, 376); move(690, 376); pause(.6); move(720, 376); move(720, 476); move(830, 476); pause(1.2); snap('polar')
    say('pol1'); move(1028, 508); pause(1.0); move(1028, 540); wait(.8); c((1048, 744), after=1.0); cam(WHEEL); snap('spoked'); wait(.3)
    say('pol2'); c(T_CIRCLE, after=.6); at(92, 163, after=1.0); at(105, 163, after=1.0); at(92, 163, after=1.0); at(96, 163, after=1.0); snap('rim')
    say('pol3'); c(T_SEL, after=.5); box(76, 147, 108, 177); keys('Control_L+g', .6); keys('Control_L+c', .5); c(PASTE, after=.5); cam(COACH)
    for x in (124, 236, 268): at(x, 163, after=.7)
    stop(); snap('wheels')
    say('rail'); c(T_LINE, after=.5); at(60, 150); at(300, 150, after=.5); stop(); snap('rail')
    say('txt'); layer(DIMS); c(T_TEXT, after=.5); move(*mm(180, 186)); keys('Shift_L+F5', 1.0); snap('sizebox'); key('Control_L+u'); typed('10', .2); keys('Return', .6)
    say('txt2'); move(*mm(130, 186)); typed('PRAIRIE LINE', .12); pause(.4); at(130, 182, after=1.0); snap('text')
    say('dim'); cam(ALL); c(T_DIM, b=3, after=1.0); say('dim0'); drag(150, 255, 150, 560); pause(.5); snap('dimbox'); click(*DIM_H, after=.6); c(GRID, after=.3); move(640, 600); keys('Control_L+d', 1.2); cam((720, 690, 700)); snap('dimstyle')
    say('dim2'); field(DS_TEXT, 7); field(DS_ARROW, 5); wait(.5); c(DS_OK, after=.6); cam(ALL); c(END, after=.6); snap('dimset')
    say('dim3'); at(76, 178); at(284, 178); c(GRID, after=.4); at(180, 136, after=1.0); snap('dimlong')
    say('dim4'); click(*DIM_V, after=.5); c(END, after=.3); at(60, 150); at(82, 264, after=.8)
    c(GRID, after=.3); at(50, 200, after=1.0); snap('dimhigh')
    say('dim5'); click(*DIM_H, after=.5); c(END, after=.3); at(86, 232); at(126, 232); c(GRID, after=.3); at(106, 278, after=1.0); snap('dimpitch'); c(GRID, after=.3)
    say('save'); cam((320, 200, 640)); c(SAVE, after=1.2); snap('savebox'); say('save2'); key('Control_L+u'); typed('HostFS::HostFS.$.D.coach', .1); pause(.5); keys('Return', 2.0); snap('saved')
    say('quit'); cam((900, 844, 640)); menu(1157, 994, after=1.2); snap('iconmenu'); click(*QUIT, after=2.0); snap('gone')
    say('open'); cam((320, 700, 700)); c((70, 994), after=2.0); snap('root'); click(*DIR_D, after=.08); click(*DIR_D, t=.05, after=2.0); snap('dwin')
    say('open1'); click(*COACHFILE, after=.08); click(*COACHFILE, t=.05, after=5.0); cam(ALL); snap('reopened')
    say('open2'); c((640, 500), after=1.0); keys('F11', 1.5); c((786, 542), after=.8); c((824, 648), after=2.0); snap('back66')
    move(640, 990); wait(0); pause(2.0)
begin = time.time(); open(W + '/pos.txt', 'w').write('640 500'); LOG['clicks'].clear()
if not R:
    rec = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-thread_queue_size', '512', '-f', 'x11grab', '-draw_mouse', '0', '-framerate', '30',
                            '-video_size', SIZE, '-i', f'{DISP}+0,{TOP}', '-c:v', 'libx264', '-preset', 'ultrafast', '-qp', '0', '-threads', '4', '-copyts', W + '/raw.mkv'], stdin=subprocess.PIPE)
    time.sleep(1.5); begin = time.time()
try:
    story()
    finish = time.time(); shot('final')
finally:
    if not R: time.sleep(1); rec.send_signal(signal.SIGINT); rec.wait(timeout=30)
if not R: json.dump(dict(begin=begin, finish=finish, lines=lines, cams=cams, clicks=LOG['clicks']), open(W + '/take.json', 'w'))
print('took', round(finish - begin, 1))
