#!/usr/bin/env python3
"""film.py [FROM [TO]] - draws the wheelbarrow while Hatari records takes/$TAKE.avi; every wait is counted in recorded frames.
Writes takes/$TAKE.json: for each cue its first and last frame and the moments (named) inside it."""
from hand import *
import json, wave
TAKE = os.environ['TAKE']; h = Hand(); at = h.at; marks = []; t0 = time.time()
def mark(n): marks[-1]['moments'].append([n, h.frame()])
def park(): h.move(560, 60)
def dialog(): h.wait(.5); h.key('Escape'); h.wait(.4)
def undo(p=.55): h.key('Undo'); h.wait(p); h.key('Return'); h.wait(p)
def c02a(): h.wait(.8); h.key('Escape'); h.wait(.4); h.type('BARROW.000', .2); h.wait(.6); h.key('Return'); h.wait(2.5)
def c02b(): h.menu('Preset', 28); dialog(); h.type('12', .3); h.wait(.4); h.click(345, 184); h.wait(1.0); h.click(72, 361); h.wait(1)
def c02c(): h.move(*at(12, 14), 1.4); h.move(*at(60, 33), 2.2); h.wait(.4); h.move(*at(40, 22), 1.4)
def c03a(): h.click(*at(6, 9)); h.wait(.6); h.move(*at(87, 9), 1.9); h.wait(.3); h.press()
def c03b(): h.wait(.8); h.hold(); h.wait(.3); h.move(*at(70, 40), 1.2); h.move(*at(30, 34), 1.5); h.move(*at(52, 22), 1.1)
def c04a(): h.menu('Options', 252); h.move(*at(60, 38))
def c04b(): h.cmd('CI 21,17,8'); h.wait(.4); park()
def c04c(): h.cmd('CI 21,17,7;CI 21,17,1.5'); park()
def c05a(): h.command('MA 21,17;LT 45;PU;FD 1.5;PD;FD 5.5;PU;BK 7', .11); h.wait(.8); h.key('Return'); h.wait(1.0); park()
def c05b(): h.wait(.5); h.key('Undo'); h.wait(2.0); h.key('Return'); h.wait(1); park()
def c05c():
    for i in range(6): undo(.45)
    park()
def c06a(): h.cmd('PD;MA 20,18;DA 72,30'); park()
def c06b(): h.cmd('DA 72,27.5;DA 20,15.5;DA 20,18'); park()
def c06c(): h.move(*at(29, 13), 1.0); h.move(*at(38, 12), .9); h.move(*at(21, 25), 1.2); h.move(*at(14, 16), 1.0); h.move(*at(24, 12), 1.0)
def c07a(): h.cmd('MA 31,20.5;DA 25,38;DA 61,38;DA 57,26.5'); park()
def c07b(): h.cmd('MA 51,22.6;DA 55,9;DA 57.5,9'); h.cmd('DA 54,23.4;DA 51,22.6'); park()
def c08a(): h.menu('Options', 140); dialog(); h.type('1.0', .2); h.wait(.5); h.key('Return'); h.wait(.8)
def c08b():
    h.click(*at(66, 28.6)); h.wait(.7); h.click(*at(72, 28.8)); h.wait(.9)
    h.click(*at(72, 28.4)); h.wait(.7); h.click(*at(66, 26.2)); h.wait(.9); h.hold(*at(80, 40))
def c09a(): h.menu('Preset', 76); h.wait(1.2); h.click(256, 249); h.wait(1.2); h.click(124, 313); h.wait(.8)
def hatch(x, y):
    h.click(*at(x, y)); h.wait(1.8); mark('box'); h.key('Return'); h.wait(1.0); h.click(*at(x, y)); h.wait(2.0); mark('hatched')
def c09b(): h.menu('Options', 204); h.click(*at(45, 21.2)); h.wait(1.8); mark('box')
def c09c():
    h.wait(1.4); h.move(285, 223); h.wait(.4); h.press(); h.wait(1.0); h.click(*at(45, 21.2)); h.wait(2.0); mark('hatched')
    h.shot('v1'); h.key('Return'); h.wait(.8)
def c09d():
    h.click(*at(56.1, 16)); h.wait(1.8); h.shot('v2'); h.key('Return'); h.wait(1.0); h.click(*at(56.1, 16)); h.wait(2.0); mark('hatched')
    h.shot('v3'); h.key('Return'); h.wait(.8); h.hold(*at(80, 40))
def c10a():
    h.menu('Options', 252); h.move(*at(60, 44)); h.cmd('MA 73,30;DA 83,30;MA 72,26;DA 72,1')
    h.cmd('MA 13,14;DA 13,1;MA 21,11.5;DA 21,3'); h.cmd('MA 55,8.5;DA 55,3'); park()
    h.menu('Preset', 172); h.wait(.7); h.click(279, 129); h.wait(.7); h.click(100, 337); h.wait(.8)
def dim(a, b, c): h.click(*at(*a)); h.wait(.7); h.click(*at(*b)); h.wait(.8); h.click(*at(*c)); h.wait(1.0)
def c10b(): h.menu('Options', 236); dim((80, 9), (80, 30), (81.5, 19))
def c10c(): h.move(*at(83, 30), 1.0); h.move(*at(83, 9), 2.0); h.wait(.3); h.move(*at(83, 30), 1.8); h.move(*at(72, 28), 1.2)
def c10d(): dim((55, 5), (21, 5), (37, 3.8)); h.move(*at(66, 14))
def c10e():
    dim((13, 2), (72, 2), (42, .4)); h.hold(*at(85, 40)); h.move(*at(13, 12), 1.6); h.move(*at(72, 28), 2.0); h.move(*at(85, 40), 1.0)
def c11a(): h.menu('Preset', 172); h.wait(1.0); h.click(408, 129); h.wait(.9); h.click(100, 337); h.wait(.8)
def c11b(): h.move(*at(3, 47)); h.wait(.6); h.type('WHEELBARROW', .16); h.wait(.6)
def c11c():
    h.menu('Preset', 172); h.wait(.5); h.click(279, 129); h.wait(.5); h.click(100, 337); h.wait(.8)
    h.move(*at(3, 42.6)); h.wait(.3); h.type('HATCHED IS NEW', .1); h.wait(.3); h.move(*at(52, 47.5)); h.wait(.3); h.type('1 INCH TO THE FOOT', .1); h.wait(.4); h.move(*at(80, 40))
def c12a(): h.menu('File', 28); h.wait(1.2); h.move(*at(60, 44), 1.2); h.move(*at(30, 42), 1.4)
def c12b():
    h.wait(1.2); h.menu('File', 60); h.wait(.8); h.click(271, 232); h.wait(1.6); h.click(250, 197); h.wait(.6)
def c12c(): h.click(219, 360); h.wait(1.4); h.move(*at(30, 19), 1.1); h.move(*at(66, 27), 1.5)
def c13a():
    h.move(*at(68, 28), .9); h.move(*at(23, 17.5), 2.0); h.wait(.3); h.move(*at(52.5, 21), 1.0); h.move(*at(56, 11), 1.2)
def c13b():
    for q in ((21, 25), (29, 17), (21, 9), (13, 17), (21, 25)): h.move(*at(*q), .55)
    h.wait(.3); h.move(*at(73, 28), 1.8); h.move(*at(82, 40), 1.0)
def c01a():
    h.wait(.4); h.move(*at(21, 17), 1.1); h.wait(.5); h.move(*at(44, 33), 1.3); h.wait(.5); h.move(*at(68, 28), 1.1); h.wait(.4); h.move(*at(56, 12), 1.1)
def c01b():
    h.move(*at(45, 21), 1.1); h.move(*at(22, 17), 1.3); h.move(*at(69, 28.5), 2.0); h.wait(.3); h.move(*at(45, 34), 1.2); h.move(*at(17, 20), 1.3)
def c01c():
    h.menu('Desk', 28); h.wait(.6); h.move(232, 152, 1.0); h.move(410, 152, 1.4); h.move(272, 182, .8); h.move(306, 182, .7)
    h.move(392, 214, .9); h.move(320, 281, .8); h.wait(.3); h.press(); h.wait(.6)
if __name__ == '__main__':
    lines = [l.split(' | ')[0] for l in open(os.path.dirname(os.path.abspath(__file__)) + '/script.txt')]
    a = sys.argv[1] if len(sys.argv) > 1 else '02a'; b = sys.argv[2] if len(sys.argv) > 2 else '99'
    for n in lines:
        if not a <= n <= b or 'c' + n not in globals(): continue
        marks.append({'cue': n, 'start': h.frame(), 'moments': []}); globals()['c' + n]()
        marks[-1]['end'] = h.frame(); h.shot(n)
        with open(W + '/takes/%s-%s.json' % (TAKE, a), 'w') as f: json.dump(marks, f, indent=1)
        print(n, '%.1f s of film' % ((marks[-1]['end'] - marks[-1]['start']) / FPS), 'clock %.0f' % (time.time() - t0), flush=True)
