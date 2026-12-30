#!/usr/bin/env python3
"""perform.py main|output [--from CUE] [--to CUE] - does the drawing (or the preview in Campus Output) on the running
Hatari, each script line's actions within its spoken time, and logs in recorded frames where lines and views begin."""
import math, sys, wave
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from camp import Hand, W, FPS

LEAD = 0.35
h = Hand()
log = []
def view(name):
    log.append(('view', h.frame(), name))
def dur(cue):
    with wave.open('%s/voice/%s.wav' % (W, cue)) as w:
        return w.getnframes() / w.getframerate()

# ---- small moves in Atari pixels
def m(x, y, t=None): h.move(x, y, t)
def c(x, y, rest=.22): h.click(x, y, rest=rest)
def w(s): h.wait(s)
def ty(s, gap=.07): h.type(s, gap)
def enter(wait=.5): h.key('Return'); h.wait(wait)
def point(s, wait=.6): ty(s); w(.2); enter(wait)
def menu(x, ix, iy, look=.7):
    m(x, 9); w(look); c(ix, iy, .35); w(.5)
def mm(x, y): return 312 + 1.2 * x, 218 - 1.2 * y        # drawing millimetres (from the wheel's middle) to the screen
def polar(r, a): return mm(r * math.cos(math.radians(a)), r * math.sin(math.radians(a)))
def ring(r, a0, a1, t):
    n = max(2, int(abs(a1 - a0) / 12))
    for i in range(n + 1): m(*polar(r, a0 + (a1 - a0) * i / n), t / n)

def c02a():
    view('FULL'); w(.8); view('PANEL'); m(48, 36, .9); w(.4); m(72, 95, .8); m(48, 181, .8); w(.3); m(72, 297, .9); w(.4); view('FULL'); m(75, 40, 1.1)
def c02b():
    view('MENU'); menu(75, 77, 43, look=1.2); w(1.0)
def c02c():
    view('NEWDLG'); w(.4); ty('HEADGATE', .12); w(.8); m(415, 205, .7); w(.6); c(387, 232); w(3.0)
def c03a():
    view('TOPLEFT'); w(1.2); c(48, 60, .7); w(.6)
def c03b():
    w(.3); point('x=150,y=148', 2.2); m(*mm(12, -8), .9)
def c04a():
    view('TOPLEFT'); c(24, 119, .5); w(.6); point('x=0,y=0', .8)
def c04b():
    point('x=125,y=0', 1.5); view('WHEEL'); w(1.2); ring(125, 0, 180, 3.2)
def c05a():
    view('WHEEL')
    for a in (126, 54, -18, -90, -162): m(*polar(68, a), .55); w(.15)
    m(*polar(68, 126), .7)
def c05b():
    view('TOPLEFT'); c(24, 95, .6); w(.6); point('x=-11,y=33.23', 1.0); view('WINDOW'); m(*mm(-11, 33.23), .8)
def c05c():
    view('TOPLEFT'); w(.3); point('x=0,y=69.18', 1.2); view('WINDOW'); m(*mm(-11, 68), .7); w(.3); m(*mm(-11, 102), .8)
def c06a():
    view('WINDOW'); m(*mm(-11, 36), 1.0); m(*mm(-11, 100), 1.2); m(*polar(80, 126), .9)
def c06b():
    view('MENU2'); menu(195, 230, 75, look=1.6); view('TOPLEFT')
def c06c():
    point('x=0,y=0', .5); point('x=-82.29,y=113.26', 1.0); view('MENU2'); menu(195, 230, 43)
def c06d():
    view('TOPLEFT'); c(24, 181, .5); w(.5); view('WINDOW2'); c(285, 86, .4); w(.4); c(308, 186, .4); w(1.0)
def c06e():
    c(249, 131, .8); w(2.0); m(*polar(70, 152), 1.0)
def c06f():
    view('LOWLEFT'); c(48, 297, .7); w(.5); view('WINDOW2'); c(249, 131, .8); w(2.0)
def c07a():
    view('TOPLEFT'); w(.8); c(72, 60, .7); w(.8); m(*mm(-11, 102.4), 1.2); w(.6)
def c07b():
    c(48, 119, .5); w(.5); point('x=0,y=0', .8); view('WINDOW2'); c(300, 96, .5); w(.4); c(200, 168, .5); w(1.0)
def c07c():
    point('x=0,y=0', .4); c(300, 177, .4); c(277, 192, .4); w(1.2)
def c08a():
    view('WINDOW2'); m(*polar(100, 126), .8); m(*mm(-11, 70), .7); m(*polar(36, 126), .6); m(*polar(70, 155), .7)
def c08b():
    view('TOPLEFT'); c(48, 181, .5); w(.4); view('DRAW'); c(190, 85, .4); w(.3); c(306, 200, .4); w(.8)
def c08c():
    view('TOPLEFT'); point('x=0,y=0', .5); w(.3); point('4', .7); point('72', .1); view('WHEEL'); m(*mm(150, 40), .8)
def c08d():
    w(3.5)
def c09a():
    view('TOPLEFT'); c(72, 95, .6); w(.4); point('x=-10,y=-10', .6); point('x=20,y=20', 1.0); view('HUB'); w(1.2)
def c09b():
    view('TOPLEFT'); w(.8); c(24, 36, .5); view('WHEEL'); c(262, 170, .4); w(.3); c(364, 268, .4); view('FULL'); w(2.5)
def c09c():
    w(1.6); view('TOPLEFT'); c(48, 36, .8); w(1.5); view('WHEEL'); w(1.5)
def c10a():
    view('WHEEL'); m(*mm(0, 70), 1.0); m(*mm(0, 114), .7); ring(114, 90, 150, 1.0); m(*polar(70, 126), .8)
def c10b():
    view('MENU3'); menu(315, 322, 27, look=1.3); view('STATUS'); w(.4); h.key('Escape'); ty('45', .2); w(.4); enter(.5)
def c10c():
    view('MENU3'); menu(315, 324, 43, look=.7); view('STATUS'); w(.3); h.key('Escape'); ty('6.5', .2); w(.4); enter(.5)
def c10d():
    view('MENU3'); menu(315, 328, 75, look=1.2); view('FULL'); c(145, 50, .4); w(.3); c(480, 385, .4); w(1.0)
def c10e():
    view('MENU3'); w(.3); menu(315, 332, 139, look=1.1)
def c10f():
    view('DRAW'); m(*mm(165, -60), .8); w(16.0); view('WHEEL'); w(1.0)
def c10g():
    view('TOPLEFT'); c(72, 36, .7); w(1.0); view('WHEEL'); m(*mm(160, 20), .8); w(6.0)
def c11a():
    view('MENU2'); menu(247, 272, 27, look=1.0); view('STATUS'); w(.4); h.key('Escape'); ty('8', .2); w(.6); enter(.6)
def c11b():
    view('LOWLEFT'); c(72, 238, .6); w(.5); view('DIMPICK'); c(206, 112, .6); w(.5); c(165, 57, .6); w(1.0)
def c11c():
    view('STATUS'); w(2.6); enter(3.0)
def c11d():
    view('LABEL'); m(178, 66, .9); w(.8); m(150, 68, .7)
def c11e():
    view('TOPLEFT'); c(24, 36, .5); view('LABEL'); c(138, 38, .4); w(.3); c(214, 70, .4); view('FULL'); w(3.5); m(470, 300, .8)
def label(x, y, text, gap):
    c(x, y, .4); w(1.3)                     # the program takes a moment to open its Text field
    ty(text, gap); w(.3); enter(1.2)
def c12a():
    view('TOPLEFT'); c(48, 36, .5); w(2.0); view('MENU2'); menu(247, 252, 75, look=.5); view('TOPLEFT'); c(48, 204, .4)
    view('TEXT'); label(476, 66, 'HEADGATE WHEEL', .1)
def c12b():
    view('MENU2'); menu(247, 315, 75, look=.4); view('TEXT'); label(476, 100, 'PLATE 12 THICK', .1)
def c12c():
    view('TEXT'); label(476, 120, '5 SPOKES 22 WIDE', .09); label(476, 138, 'HOLE 20 SQUARE', .09)
def c12d():
    view('TEXTLOW'); label(455, 345, 'BURN OUT THE WHITE', .09); view('FULL'); c(72, 36, .5); w(6.0)
def c01a():
    view('FULL'); m(*polar(114, 200), .1); ring(114, 200, 60, 3.6); m(*polar(70, 90), .8); m(*polar(70, 54), .6); w(.4); ring(70, 54, -20, 1.0)
def c01b():
    view('FULL'); m(520, 100, 1.4); w(.6); m(560, 140, .8); w(.8); m(*mm(0, 0), 1.4); w(.3); m(*polar(114, -30), 1.0)
def c13a():
    view('MENU'); menu(75, 100, 91, look=1.1); view('SELECT'); w(2.2); m(330, 118, .7); w(.7); c(219, 361, .5); w(3.0)
def c13b():
    view('MENU'); menu(75, 100, 107, look=.8); view('SELECT'); w(2.0); c(219, 361, .5); w(3.5); view('FULL')

# ---- Campus Output, second take
def c14a():
    view('OUTFULL'); w(1.0); m(330, 40, 1.0); w(.8); m(47, 248, 1.2); w(.5); m(200, 63, 1.0)
def c14b():
    view('OUTLIST'); h.double(200, 63); w(2.0); view('OUTSEL'); w(.6); h.double(263, 182); w(2.5)
def c14c():
    view('OUTFULL'); c(47, 248, .9); w(1.5); view('OUTSEL'); w(.8); h.double(263, 182); w(2.5)
def c14d():
    view('OUTFULL'); c(47, 248, .5); view('SHEET'); w(7.0)
def c15a():
    view('SHEET'); w(.5)
def c15b():
    view('PHUB'); w(.5)
def c15c():
    view('SHEET'); w(.5)

MAIN = ['02a', '02b', '02c', '03a', '03b', '04a', '04b', '05a', '05b', '05c', '06a', '06b', '06c', '06d', '06e', '06f',
        '07a', '07b', '07c', '08a', '08b', '08c', '08d', '09a', '09b', '09c', '10a', '10b', '10c', '10d', '10e', '10f', '10g',
        '11a', '11b', '11c', '11d', '11e', '12a', '12b', '12c', '12d', '01a', '01b', '13a', '13b']
OUTPUT = ['14a', '14b', '14c', '14d', '15a', '15b', '15c']

def main():
    part = sys.argv[1]
    cues = MAIN if part == 'main' else OUTPUT
    args = sys.argv[2:]
    opt = dict(zip(args[::2], args[1::2]))
    if '--from' in opt: cues = cues[cues.index(opt['--from']):]
    if '--to' in opt: cues = cues[:cues.index(opt['--to']) + 1]
    if '--from' not in opt:
        h.rec(); h.home(); m(4, 130, .5); m(330, 250, .8); w(.5)
    for cue in cues:
        start = h.frame()
        log.append(('cue', start, cue))
        w(LEAD)
        globals()['c' + cue]()
        done = h.frame()
        end = start + round((LEAD + dur(cue) + .45) * FPS)
        if cue in ('08d', '15c'): end += round(1.5 * FPS)
        h.wait_frame(max(end, done + 10))
        log.append(('end', h.frame(), cue))
        with open('%s/takes/%s.tsv' % (W, part), 'w') as f:
            f.writelines('%s\t%d\t%s\n' % row for row in log)
        h.shot('r_' + cue)
        print(cue, 'act %.1f voice %.1f' % ((done - start) / FPS, dur(cue)), flush=True)

if __name__ == '__main__':
    main()
