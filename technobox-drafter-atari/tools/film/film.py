#!/usr/bin/env python3
"""film.py - the whole take, cue by cue, timed to the narration in emulated (recorded) frames. Run inside tools/box.
Writes takes/timeline.tsv (cue, first frame, last action frame, end frame) and shots/cNN.png."""
import os, sys, wave, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from draw import *
from hand import FPS, W

def length(c):
    w = wave.open('%s/voice/%s.wav' % (W, c)); return w.getnframes() / w.getframerate()
def mv(x, y, t=None): h.move(*S(x, y), t)
def circle(cx, cy, r, turns=1.0, t=.5):
    for i in range(int(8 * turns) + 1):
        a = math.pi / 2 - i * math.pi / 4
        mv(cx + r * math.cos(a), cy + r * math.sin(a), t)

def c03():
    menu('datei', 0, 75, look=1.6); h.wait(1.2); h.type('SCHEIBE', .2); h.wait(.4)
    h.click(313, 190); h.wait(.8); h.move(452, 228); h.wait(.8); h.move(340, 250); h.wait(.8); h.click(408, 281); h.wait(2)
def c04():
    menu('linie', 3, 310, look=2.0); h.key('Alt_L+1'); h.wait(.5); h.move(36, 97)
def c05():
    tool(2, 1); pt('x=22,y=80'); pt('x=80,y=0', 1); pt('x=62,y=40'); pt('x=0,y=80', .8)
def c06():
    h.key('Alt_L+v'); h.wait(.4); h.key('Alt_L+3'); h.wait(.4); tool(4, 2, 1.0)
    pt('x=62,y=80', 1); pt('x=34.91,y=2.5', 1); pt('x=34.91,y=-2.5', 1)
def c07(): ring(5)
def c08():
    h.key('Alt_L+t'); h.wait(.4); h.key('Alt_L+1'); h.wait(.4); ring(16); ring(27)
def c09():
    h.key('Alt_L+v'); h.wait(.4); h.key('Alt_L+3'); h.wait(.4); tool(4, 1, .8); pt('x=62,y=96', .8); value(4, 1)
def c10():
    tool(8, 2, 1.2); pt('x=57,y=91'); pt('x=10,y=10', .8); pt('x=62,y=80', .8); value(5, 1.0); value(60, 2)
def c11(): circle(62, 80, 16, 1.0, .3)
def c12(): tool(4, 1, .8); pt('x=62,y=107', 1)
def c13():
    tool(8, 2); pt('x=57,y=102'); pt('x=10,y=10', .8); pt('x=62,y=80', .8); value(11, .8); value(30, 2.5)
def c14(): mv(62, 116); circle(62, 80, 38, 1.0, .25)
def c15():
    tool(2, 2, 1.2); pt('x=96.91,y=82.5', .8); pt('x=-3,y=0', .8); pt('x=0,y=-5', .8); pt('x=3,y=0', 1); tool(2, 1); mv(101, 84)
def c16():
    tool(2, 3, 1.5); pt('x=138,y=45'); pt('x=6,y=30', 1); pt('x=138,y=85'); pt('x=6,y=30', 1)
def c17():
    menu('schraff', 7, 530, 1.0); value(2); menu('schraff', 0, 530, 1.0); pt('x=136,y=43', 1); pt('x=12,y=74', 1.5)
def c18():
    menu('schraff', 1, 530, 1.0); h.wait(1.5); mv(150, 100); mv(150, 55, 1.0)
def c19():
    tool(2, 1); pt('x=138,y=45'); pt('x=0,y=70'); pt('x=144,y=45'); pt('x=0,y=70', .8)
    h.key('Alt_L+t'); h.wait(.4); h.key('Alt_L+1'); h.wait(.4); pt('x=132,y=80'); pt('x=18,y=0', .8)
    h.key('Alt_L+v'); h.wait(.4); h.key('Alt_L+3'); h.wait(.4)
def yes():                                   # "the number is too long: dimension anyway?"
    h.click(280, 248); h.wait(1.2)
def leader(at, to, words):
    dim(10, 5, at, to); value(words, 1.2)
def c20():
    h.move(36, 289); h.wait(.4); h.move(132, 289, 1.0); h.move(132, 337, .5); h.move(36, 337, 1.0); h.wait(.5)
    dim(10, 2, (141, 45), (141, 38)); h.wait(.6); yes()
def c21():
    dim(10, 2, (144, 80), (156, 95)); leader((65.5, 83.5), (30, 119), '10.0')
def c22():
    dim(12, 2, (88.2, 96.3), (103, 119)); h.wait(2); edit((105, 120), '18x 8.0')
def c23():
    for p in ((89, 80), (75.5, 103.4), (62, 96), (48.1, 72)): mv(*p, .4); h.wait(.25)
def c24():
    leader((70, 66.1), (101, 42), '32 RING'); leader((42.9, 60.9), (16, 44), '54 RING')
def c25():
    dim(10, 2, (93.91, 82), (108, 80)); h.wait(.4); yes(); h.wait(.6); edit((104.6, 80.3), "5 x 3")
def c26(): title()
def c27():
    menu('datei', 3, 90, look=1.0); h.wait(2.5); h.click(260, 252); h.wait(3)
def c28(): menu('datei', 5, 90, look=1.2); h.wait(2); h.key('Return'); h.wait(3)
def c29():
    tool(1, 1, 1.0); h.click(*S(16, 34)); h.wait(.6); h.click(*S(122, 128)); h.wait(2.5)
def c30():
    h.wait(3.5); tool(1, 3, 1.0); h.wait(1.5); h.move(*S(120, 22), .8)
def c00():
    h.wait(1); mv(62, 115, 1.0); circle(62, 80, 27, 1.0, .9); mv(96, 80, 1.0); h.wait(1); mv(141, 100, 1.5); mv(141, 55, 2.0)
    mv(105, 30, 1.5); h.wait(1)

ORDER = ['c03', 'c16', 'c17', 'c18', 'c19'] + ['c%02d' % i for i in range(4, 16)] + ['c%02d' % i for i in range(20, 31)] + ['c00']
if os.environ.get('CUES'): ORDER = os.environ['CUES'].split(',')
if __name__ == '__main__':
    args = sys.argv[1:]
    h.wait(1); h.rec(); boot()
    with open(W + '/takes/timeline.tsv', 'w') as tl:
        for c in ORDER:
            f0 = h.frame(); n = c[1:]
            globals()[c]()
            f1 = h.frame()
            # c00 is the opening (lines 01 and 02), c14 and c29 carry one line each
            voice = length('01') + length('02') + 1.0 if c == 'c00' else length(n)
            h.wait_frame(f0 + int((voice + .7) * FPS))
            f2 = h.frame()
            h.shot(c)
            print(c, f0, f1, f2, sep='\t', file=tl, flush=True)
    h.stoprec()
