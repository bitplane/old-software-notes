#!/usr/bin/env python3
"""Play the film: tools/film.py   (inside the box, TurboDraw at its DOS menu on display :297).
One continuous take; each spoken line gets a cue, the camera directions are logged with it."""
import json, os, sys
here = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, here)
import drive
from drive import *
LEN = {a: float(b) for a, b in (l.split('\t') for l in open(f'{W}/voice/len.tsv').read().split('\n') if l)}
cur = None

# camera: (x, y, width) in EGA pixels; height = width / 2.438. FULL is the whole screen.
FULL = (-107, 0, 853)
def cam(x_, y_=None, w=None, dur=1.0):
    ev('cam', [list(FULL) if x_ is None else [x_, y_, w], dur])
def full(dur=1.0): cam(None, dur=dur)

def save():
    json.dump({'timeline': drive.TIMELINE, 'events': drive.EV, 'ends': shot_ids}, open(f'{W}/record.json', 'w'))

def cue(ident):
    """close the previous line (wait for its voice), open the next"""
    global cur
    if cur:
        wait = cur[1] + LEN[cur[0]] + .45 - drive.T
        hold(wait); still()
        shot_ids[cur[0]] = drive.TIMELINE[-1][1]
        print(cur[0], 'action ran over' if wait < 0 else 'spare', round(wait, 1), flush=True)
        save()
    if ident:
        cur = (ident, drive.T); ev('cue', ident)
def beat(t): hold(t)
def into(t):
    """wait until t seconds into the current line"""
    hold(cur[1] + t - drive.T)
shot_ids = {}

def play():
    cue('01'); move(250, 120, 1.2); beat(.5); move(330, 220, 1.5)
    cue('02'); into(3.2); key('1', .2); drive.TEXT = False; still(settle(1.0)); hold(1.4); into(6.0)
    cue('03'); into(1.5); key('Return', 1.2); into(3.6); key('c', .7); key('r', .7); key('y', .8)
    cue('04'); into(.3); main('draw'); move(112, 36, .6); into(2.4); cam(0, 16, 440)
    move(112, 180, 1.2); move(144, 36, .5); move(144, 180, 1.0); move(176, 36, .5); move(176, 180, 1.0); move(240, 36, .7); move(304, 180, 1.2)
    cue('05'); into(.4); full(); move(70, 290, 1.0); into(3.0); move(330, 210, 1.5)
    cue('06'); into(.2); icon(0, 1); into(1.6)
    p(144, 150, .6, 1.2); into(3.2); p(594, 150, .5, 1.8); r(.5); into(6.0); p(144, 178, .5, 1.2); p(594, 178, .5, 1.6); r(.5)
    cue('07'); p(144, 234, .5); p(594, 234, .5, 1.3); r(.4); cam(-10, 250, 250); p(144, 262, .5, 1.3); move(384, 262, 1.0); into(5.2); full(); p(594, 262, .5, .9)
    cue('08'); into(.5); r(.8); into(2.6); r(.8)
    cue('09'); into(.2); main('draw'); icon(1, 2); cam(14, 115, 420); into(3.6); p(144, 262, .6, 1.0); p(144, 150, .8, 1.8)
    cue('10'); into(.6); p(144, 234, .6); p(144, 178, .8, 1.4)
    cue('11'); full(); p(594, 150, .4, 1.2); p(594, 178, .4, .5); cam(424, 130, 280); p(594, 234, .4); p(594, 262, .4, .5); r(.6)
    cue('12'); into(.2); full(); main('draw'); into(2.0); icon(0, 0); cam(84, 140, 340); into(5.6); p(214, 178, .6); p(250, 234, .8, 1.6); r(.5)
    cue('13'); full(); main('edit', .9); item(2, .8); cam(44, 140, 360); p(216, 206, .9); into(4.6); click(1, .8); r(.6)
    cue('14'); full(); main('edit', .9); into(1.2); item(13, 1.0)
    cue('15'); main('edit', .8); item(14, .8); cam(74, 110, 500); move(214, 178, .9); into(3.4); click(1, .6)
    into(4.6); p(358, 178, .5, 1.3); into(6.3); p(502, 178, .5, 1.3); into(8.2); r(.6); full()
    cue('16'); main('draw'); icon(4, 0); cam(4, 140, 300); into(2.6); p(90, 206, .7, 1.0); into(5.0); p(99, 206, .8, 1.0); r(.5)
    cue('17'); full(); main('draw'); icon(0, 0); p(198, 136, .4, .9); p(574, 150, .6, 1.8); r(.5)
    cue('18'); into(4.6); main('file', 1.0); item(4, .8); typ('mech', .2); key('Return', 1.0); main('library', .8)
    cue('19'); cam(60, 8, 330); move(112, 36, .6); move(272, 36, 1.4); into(3.3); p(336, 36, .9, .8); full(); into(4.6); p(300, 80, .7, 1.0); r(.6)
    cue('20'); main('edit', .9); item(2, .7); p(322, 84, .7); click(1, .6); r(.5); into(3.6); main('edit', .7); item(10, 1.0)
    move(480, 180, 1.0); move(430, 280, .9); move(343, 300, .9); into(8.2); click(1, .8)
    cue('21'); main('edit', .8); item(13, .8); main('edit', .8); item(14, .8); cam(90, 80, 520)
    p(SX[0], 136, .4, 1.0); p(SX[1], 136, .4, 1.0); p(SX[2], 136, .4, 1.0); r(.5); full()
    cue('22'); into(.8); main('draw'); into(2.4); icon(3, 3); p(73, 312, .5, 1.0); move(612, 312, 1.8); into(7.3); click(1, .6); into(9.0); cam(212, 250, 260); into(11.5); r(.5); full()
    cue('23'); main('draw'); icon(3, 3); p(314, 150, .5, .9); cam(134, 130, 360); move(314, 262, 1.2); into(3.8); click(1, .6); r(.5)
    cue('24'); full(); main('draw'); icon(3, 3); p(232, 290, .3, .8); cam(104, 190, 400); move(376, 290, 1.0); click(1, .5); r(.5)
    cue('25'); full(); main('style', .9); item(2, .8); main('draw', .8); icon(4, 3); into(5.2); p(134, 36, .5, 1.0); cam(24, 0, 440); typ('HAND SLED - ONE SIDE', .14); key('ctrl+z', .5)
    cue('26'); full(); r(.5); main('style', .7); item(1, .7); main('draw', .8); icon(4, 3); p(134, 68, .4, .8); cam(44, 14, 400); typ('CUT TWO.  SCALE 1:4', .15); key('ctrl+z', .5); r(.5)
    cue('27'); full(); main('draw'); icon(1, 1); p(78, 122, .5, .9); p(88, 196, .5, 1.2); r(.5); r(.5); main('draw', .7); icon(4, 3); p(68, 104, .4, .8); cam(4, 70, 340); typ('ROPE HOLE', .12); key('ctrl+z', .5); r(.5)
    cue('28'); full(); move(330, 215, .8); into(1.2); main('file', .9); item(6, 1.0); cam(60, 0, 440); typ('sled', .25); into(4.2); key('Return', 1.4)
    cue('29'); full(); main('config', 1.0); into(2.2); p(390, 38, .9); into(4.0); key('y', 1.0)
    cue('30'); main('file', .9); item(5, .9); typ('sled', .2); key('Return', 1.5); move(600, 80, 1.0); into(5.0)
    cue('31'); move(330, 215, 1.2); into(3.0); cam(40, 40, 620, 6.0); into(LEN['31'] + .5); full(1.5); beat(3.0)
    cue(None)
    ev('end', None)

SX = (228, 372, 516)
x('mousemove', OX+320, OY+175); still(settle(.4))
play()
save()
print('stills', len(drive.ids), 'film seconds', round(drive.T, 1))
