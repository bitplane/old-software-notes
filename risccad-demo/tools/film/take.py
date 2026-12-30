#!/usr/bin/env python3
"""take.py - in the box, after boot.sh: draw the nine men's morris board while ffmpeg records the RISC OS screen.
Writes W/raw.mkv, W/take.json, W/shots/. REHEARSE=1: no recording, no waiting, a picture per step."""
import json, os, signal, subprocess, time, wave
from acorn import *
R = os.environ.get('REHEARSE')
def dur(n):
    with wave.open(f'{W}/voice/{n}.wav') as w: return w.getnframes() / w.getframerate()
lines, cams = [], []; free = 0; current = None
def say(n, gap=.4):
    global free, current
    if R:
        if current: shot(current)
        current = n
    else: time.sleep(max(0, free + gap - time.time()))
    t = time.time(); lines.append([t, n]); free = t + dur(n); print(n, round(t - begin, 1), flush=True)
def wait(before_end=0):                                 # until the line is nearly done
    if not R: time.sleep(max(0, free - before_end - time.time()))
def pause(s): time.sleep(.3 if R else s)
def cam(v, d=1.0): cams.append([time.time(), *v, d])
# camera: centre x, centre y, width of the 16:9 window on the 960x540 screen
ALL = (480, 270, 960); BOARD = (355, 252, 780); WORK = (440, 255, 880); DLG = (300, 180, 600); HELP = (340, 420, 700)
RIGHT = (640, 230, 640); CORNER = (230, 160, 460); TOP_ = (315, 135, 480); CENTRE = (315, 238, 460); MENU = (690, 370, 620)
FILL = (550, 200, 820); SIZES = (520, 170, 520); LOW = (340, 370, 540); DSTYLE = (650, 390, 620)
# snaps and tools on the screen
NONE, GRID, END, CENT, MID = (879, 58), (909, 58), (909, 88), (879, 118), (879, 148)
T_LINE, T_CIRCLE, T_TEXT, T_DIM, T_SELECT = (54, 35), (23, 65), (23, 95), (54, 95), (23, 155)
L_LINE, L_RECT = (773, 24), (773, 292)
CX, CY = 315, 238
def ctrl(x, y):
    move(x, y); raw('Control_L', 1); pause(.4); click(x, y, t=.05); pause(.3); raw('Control_L', 0)
def field(x, y, v):
    click(x, y, after=.3); key('Control_L+u'); typed(str(v), .2); pause(.3)
def rect(dx, dy): click(CX, CY, after=.4); click(CX + dx, CY - dy, after=.6)

def story():
    cam(ALL, .1); say('rect'); pause(1.0); menu(*L_RECT, after=1.2); cam(DLG)
    click(188, 56, after=.8)
    say('loose'); pause(.6); click(300, 56, after=1.0); wait(.6); click(303, 205, after=.8)
    cam(BOARD); say('place'); pause(.3); click(CX, CY, after=.8); move(513, 40, 1.6); click(513, 40, after=.8)
    # corners
    say('fil'); click(54, 66, after=.6); menu(835, 264, after=.6); cam(DLG)
    pause(.6); field(208, 94, 15); click(122, 126, after=.8); wait(.3); click(228, 201, after=.6)
    cam(CORNER); say('fil2'); click(165, 40); pause(.5); click(116, 90); pause(.8); click(138, 62, after=1.0)
    cam(BOARD); say('fil3'); wait(.0)
    for i, a in enumerate(((460, 40, 512, 90, 490, 62), (512, 386, 460, 436, 490, 414), (165, 436, 116, 386, 138, 414))):
        if i == 1: say('fil4')
        click(a[0], a[1]); click(a[2], a[3]); click(a[4], a[5], after=.5)
    # three squares
    say('sq'); click(*L_RECT, after=.8); rect(165, 165); rect(115, 115)
    say('sq2'); cam(HELP, 1.2); pause(1.2); cam(BOARD); rect(66, 66)
    # holes
    say('circ'); cam(ALL); click(*T_CIRCLE, b=3, after=1.0); click(84, 7, after=1.0); drag(83, 150, 806, 150)
    say('rad'); menu(835, 114, after=.8); cam((760, 140, 480)); field(771, 140, 6); wait(.6); click(926, 140, after=.6)
    say('ends'); cam(TOP_); pause(1.0); click(*END, after=.6); pause(1.5)
    for x, y in ((155, 73), (204, 121), (253, 172)): click(x, y, after=.7)
    say('mids'); click(*MID, after=.6); pause(.8)
    for x, y in ((362, 73), (352, 121), (345, 172)): click(x, y, after=.8)
    # reference point, selection, polar array
    say('pin'); cam(BOARD); click(*GRID, after=.6); click(*T_SELECT, after=.6); wait(2.8); ctrl(CX, CY); pause(1.2)
    say('pick'); click(*NONE, after=.5); cam(TOP_); click(143, 68)
    for x, y in ((193, 116), (243, 167), (321, 66), (321, 114), (321, 165)): click(x, y, b=3, after=.4)
    wait(0); say('polar'); cam(RIGHT); menu(600, 200, after=.7); move(640, 269); move(676, 269); pause(.7); move(720, 370); move(826, 370); pause(.8)
    cam(MENU); say('polar2'); field(906, 278, 4); field(906, 310, 90); wait(0); click(925, 513, after=.5)
    cam(BOARD, .6); say('boom'); click(*T_SELECT, after=.3); move(640, 440); pause(2.2)
    # joining lines
    say('lines'); click(*GRID, after=.3); click(*T_LINE, after=.4); click(*L_LINE, after=.4); click(*CENT, after=.6)
    cam(BOARD); click(321, 66, after=.6); click(321, 165, after=.6); click(600, 300, b=3, after=.4)
    say('lines2'); click(321, 410); click(321, 297); click(600, 300, b=3); say('lines3'); click(142, 231); click(241, 231); click(600, 300, b=3)
    click(486, 231); click(387, 231); click(600, 300, b=3)
    # the painted square
    say('paint'); menu(*L_RECT, after=.8); cam(DLG); click(300, 56, after=1.0); click(303, 205, after=.5)
    cam(CENTRE); click(*GRID, after=.5); rect(33, 33)
    wait(.5); say('fill'); click(*T_SELECT, after=.4); click(*NONE, after=.4); click(330, 270, after=.8); key('Control_L+f'); pause(1.0)
    cam(FILL); say('fill2'); wait(3.0); drag(700, 11, 700, 160); pause(1.0); click(610, 145, after=.9); click(918, 327, after=1.5); click(850, 327, after=.6)
    # heavy lines, the dimension layer
    cam(ALL); say('thick'); click(*T_SELECT, after=.3); click(*GRID, after=.3); click(199, 509, after=.9); cam(DLG)
    click(383, 137, after=1.0); click(420, 246, after=.8); click(381, 184, after=.8); cam(BOARD); say('thick2'); pause(.8)
    say('layer'); click(642, 509, after=1.2); cam(RIGHT); wait(1.2); click(693, 190, after=.8)
    say('dims'); cam(ALL); click(*T_DIM, b=3, after=.7); click(84, 7, after=.7); drag(83, 200, 755, 200)
    menu(785, 353, after=.6); cam(DSTYLE); wait(2.0); say('dims2'); field(748, 431, 7); field(748, 463, 5); wait(.3); click(759, 511, after=.6)
    say('d240'); cam(WORK); click(815, 114, after=.4); click(512, 40); click(512, 436); click(577, 238, after=.8)
    say('d30'); click(*END, after=.4); click(472, 75); cam(SIZES); click(424, 123); click(*GRID, after=.5); click(540, 97, after=1.2)
    say('text'); click(*GRID, after=.4); cam(WORK); click(*T_TEXT, after=.5); move(600, 200); key('Shift_L+F5'); pause(.8); cam(RIGHT)
    key('Control_L+u'); typed('8', .2); pause(.3); click(791, 226, after=.6)
    cam(TOP_); say('text1b'); move(315, 55); typed("NINE MEN'S MORRIS", .09); pause(.3); click(315, 55, after=1.0)
    say('text2'); cam(LOW); wait(0); say('text3'); move(315, 425); typed('MARBLE HOLES 12 ACROSS', .08); pause(.3); click(315, 425, after=1.2)
    # the demonstration copy
    cam(BOARD); say('save'); move(600, 300); pause(2.0); wait(1.2); click(33, 509, after=1.0); cam((240, 420, 480))
    say('save2'); wait(1.0); click(760, 440, after=1.0); move(800, 440); cam(BOARD); wait(-.5); pause(.5)

begin = time.time(); open(W + '/pos.txt', 'w').write('600 300'); LOG['clicks'].clear()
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
