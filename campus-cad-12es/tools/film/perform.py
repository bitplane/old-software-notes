#!/usr/bin/env python3
"""perform.py [LAST_CUE] - draws the guitar top in Campus CAD, each step under its spoken line, while Hatari records.
Writes takes/take.json: the frame where each line starts, and the stretches (program busy) that the cut leaves out."""
from ex import *
import json, wave, contextlib
last = sys.argv[1] if len(sys.argv) > 1 else '99'
GAP = .45
def asked():
    return sum(grab((340, 29, 230, 5)).histogram()[:128]) > 60
h = R(); marks = []; skips = []; cur = [None, 0, 0]
def length(i):
    try: w = wave.open('%s/wav/%s.wav' % (W, i)); return w.getnframes() / w.getframerate()
    except Exception: return 4.0
def dump(): json.dump(dict(marks=marks, skips=skips), open(W + '/takes/take.json', 'w'))
def shown(): return sum(b - a for a, b in skips if a >= cur[1])
def upto(sec):
    """wait until SEC seconds of the present line have been shown"""
    h.wait_frame(int(cur[1] + shown() + sec * FPS))
def say(i, gap=GAP):
    if cur[0]: upto(length(cur[0]) + cur[2])
    if cur[0] and cur[0] >= last: finish()
    cur[:] = [i, h.frame(), gap]; marks.append([i, cur[1]]); dump(); print(i, cur[1], flush=True)
def finish():
    marks.append(['end', h.frame()]); dump(); h.stoprec(); sys.exit()
@contextlib.contextmanager
def skip():
    a = h.frame(); yield; skips.append([a, h.frame()]); dump()
def rest(first=.5):
    """let the program work; what is longer than FIRST seconds is left out of the film"""
    h.wait(first)
    if busy():
        with skip(): h.idle(quiet=3)
    h.wait(.3)

h.ready(); h.home(); h.move(560, 330); h.rec(); h.wait(.5)
say('03'); upto(1.0); h.move(480, 300, 1.2)
say('04'); upto(3.6); h.click(319, 240, t=1.0); h.wait(.8)
say('05'); upto(.9); h.type('GUITARRA', .1)
say('06'); upto(.9); h.click(410, 197); upto(2.6); h.move(245, 262); upto(4.4); h.move(330, 216); upto(6.5); h.click(435, 270); rest(1.0)
say('07'); upto(.7); h.click(16, 126); upto(length('07') - .2)
say('08'); h.key('Escape'); h.type('10', .2); h.key('Return'); rest(1.2); h.move(*h.px(150, 60)); h.move(*h.px(250, 100), 1.6); h.move(*h.px(120, -40), 1.4)
say('09'); upto(.5); h.click(41, 151); upto(2.0); h.snap(0, 0, t=1.0); rest(1.0); upto(4.4); h.move(*h.px(203, 103), 1.0)
say('10'); upto(.2); h.move(199, 9); upto(1.6); h.move(220, 75); upto(3.0); h.press(); h.wait(.4)
say('11'); h.click(16, 207); upto(3.0); h.snap(-30, 0); upto(5.0); h.snap(510, 0, t=1.2); h.wait(.3); h.right()
say('12'); h.menu(199, 220, 43); upto(2.0); h.menu(199, 220, 187); h.wait(.3)
say('13'); upto(.4); h.click(115, 257)
P = [(x, y) for x, y in ARC]
say('14'); upto(3.6); h.snap(*P[0]); upto(length('14') - .4); h.snap(*P[1])
say('15'); h.snap(*P[2], t=.4); 
for p in P[3:5]: h.snap(*p, t=.55)
upto(1.5)
for p in P[5:8]: h.snap(*p, t=.55)
say('16')
for p in P[8:10]: h.snap(*p, t=.6)
upto(1.9); h.snap(*P[10], t=.7); h.wait(.4)
say('17'); h.right(); rest(.4); h.move(*h.px(220, -90), 1.0)
say('18'); upto(1.0); h.click(66, 41); upto(4.2); h.click(404, 243); rest(.6)
say('19'); upto(.4); h.click(16, 311); upto(2.2); h.at(-14, 176); h.at(456, -8, t=1.1); rest(.5)
say('20'); upto(1.0); h.at(-22, 0, t=1.0); rest(1.0)
say('21'); h.right(); rest(.4); h.move(*h.px(480, -120), .9)
say('22'); h.menu(199, 220, 107); upto(2.4); h.click(66, 207); h.wait(.5); h.snap(440, -30); h.wait(.3); h.snap(500, 30); h.wait(.4); h.right(); 
upto(length('22')); h.menu(199, 220, 43); h.wait(.3)
say('23'); h.click(16, 257); upto(2.6); h.snap(300, 0); upto(length('23') - .9); h.key('Escape'); h.type('45', .15); h.key('Return'); h.wait(.4); h.right(); rest(.2)
say('24'); h.click(90, 282); upto(1.6); h.at(300 - 31.8, 31.8); h.wait(1.0); h.key('Escape'); h.type('5'); h.key('Return'); h.wait(1.0); h.at(300 - 50, 50); h.wait(.8); h.right(); rest(.4)
say('24b'); h.click(41, 257); upto(2.6); h.snap(300, 0); h.wait(1.0); upto(4.0); h.type('x=62,y=0', .08); h.key('Return'); h.wait(1.0); h.type('x=62,y=0', .08); h.key('Return'); rest(1.0); h.right(); rest(.3)
say('25'); upto(1.2); h.click(16, 97); upto(3.0); h.snap(200, -70); h.snap(400, 70, t=1.0); rest(.5)
h.zoom = (200, -70, 2.56)
say('26'); h.click(41, 257); upto(4.4); h.type('x=356,y=0', .08); h.key('Return'); h.wait(1.0); upto(length('26') - 1.6); h.type('x=4,y=0', .08); h.key('Return'); h.wait(1.0); h.type('x=4,y=0', .08); h.key('Return'); rest(1.0); h.right(); rest(.3)
say('27'); h.click(41, 311); upto(1.8); h.at(345, 15); h.wait(.6); h.at(375, -5); h.wait(1.0); upto(4.0); h.type('x=300,y=0', .06); h.key('Return'); h.wait(1.5)
say('28'); h.key('Escape'); h.type('35', .15); h.key('Return'); h.wait(2.5); h.key('Escape'); h.type('10', .15); h.key('Return'); rest(3.0)
say('29'); h.right(); rest(.3); h.move(*h.px(390, 60), 1.0)
say('30'); h.click(90, 97); h.zoom = None; rest(.5)
say('31'); upto(.6); h.move(*h.px(440, 34), 1.0); upto(3.0); h.move(*h.px(515, 34), 1.2); upto(6); h.move(*h.px(440, 34), 1.2)
say('32'); upto(.6); h.move(*h.px(134, 4), 2.6)
say('33'); h.click(66, 207); upto(1.4); h.snap(110, -80); h.snap(140, 80, t=1.0); h.wait(.4); h.right()
say('34'); h.move(306, 9); upto(4.6); h.move(320, 155); h.press(); h.wait(.5); upto(length('34') - .5); h.key('Escape'); h.type('5'); h.key('Return'); h.wait(.3)
say('35'); h.menu(306, 320, 187); h.wait(.4); h.at(103, -88); h.at(147, 88, t=.9); h.wait(.4); h.right(); upto(4.4); h.menu(306, 320, 251); rest(.8)
say('36'); upto(.6); h.menu(199, 220, 235); h.click(16, 207); h.snap(130, -40); h.snap(130, 40); h.wait(.3); h.right(); rest(.2)
say('37'); upto(1.4); h.click(115, 41); upto(3.4); h.click(404, 243); rest(.5); h.wait(1.0); h.click(16, 336); h.wait(1.5); h.menu(395, 415, 43); h.wait(2.0)
for i in range(3):
    h.click(16, 336); h.wait(2.5)
    if asked(): break
    h.move(320, 200); h.menu(395, 415, 43); h.wait(2.0)
if not asked(): finish()
upto(length('37') - .8); h.key('Return'); h.wait(2.0); rest(.5)
say('38'); upto(.2); h.snap(130, -30); h.wait(.8); upto(1.6); h.snap(440, -30); h.wait(.8); upto(3.8); h.snap(290, -180); h.wait(1.5); rest(.5); h.right(); h.wait(.5)
say('39'); upto(.8); h.click(16, 97); h.wait(.8); h.snap(260, -200, t=.8); h.wait(.4); h.snap(320, -170, t=.7); rest(.5); upto(length('39')); h.wait(.6)
say('40'); h.click(90, 97); rest(.5); h.click(16, 336); h.wait(2.0)
if asked(): h.key('Return'); h.wait(2.0)
h.snap(0, 0); h.wait(.8); h.snap(440, 30); h.wait(.8); h.snap(200, 180); h.wait(1.5); rest(.5); h.right(); h.wait(.4); h.click(16, 97); h.wait(.8); h.snap(170, 160, t=.7); h.wait(.4); h.snap(230, 190, t=.6); rest(.5); h.wait(1.6); h.click(90, 97); rest(.5)
say('41'); h.menu(254, 323, 75); h.wait(.5); h.key('Escape'); h.type('14'); h.key('Return'); h.wait(.3); h.click(115, 207); h.wait(.2); h.at(-55, 195); h.wait(.4); h.type('GUITARRA'); h.key('Return'); h.wait(.4); h.right(); rest(.2)
say('42'); h.move(79, 9); upto(1.5); h.move(110, 111); upto(2.9); h.press(); h.wait(1.2); h.key('Escape'); h.wait(.6); h.type('GUITARRA.CAD', .1); h.wait(.4); h.key('Return'); rest(1.5)
say('43'); h.click(16, 126); rest(.6); h.move(*h.px(500, -190), 1.0)
say('44'); upto(length('44') + 1.5)
finish()
