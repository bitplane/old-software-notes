"""One continuous take of the sundial drawing. take.py [rehearse] - run inside tools/box.
Writes take.log: host time of every line start, camera cue and picture."""
import sys, os, json, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kc import *

REH = 'rehearse' in sys.argv
FAST = 'fast' in sys.argv
dur = json.load(open(W + '/voice/dur.json'))
log = open(W + '/take.log', 'w')
cur = [None, 0.0]

def if_fast_shot(n):
    if FAST or REH: shot('r_' + n)
def note(kind, val): log.write('%.3f\t%s\t%s\n' % (time.time(), kind, val)); log.flush()
def cam(name): note('cam', name)
def done():
    """let the current line finish"""
    if cur[0]:
        left = cur[1] + dur[cur[0]] + .45 - time.time()
        if left > 0 and not FAST: sl(left)
        if REH: shot('r_' + cur[0])
        cur[0] = None
def say(k):
    done(); cur[0] = k; cur[1] = time.time(); note('say', k)

def at(x_, y_): pos[0], pos[1] = x_, y_          # where the program has just put its pointer
def home(px=300, py=250, d=.45): move(px, py, d)
# in point mode KeyCAD's cross-hair sits 8 right and 16 down of the host pointer
def pick(x_, y_, dur=.7): click(x_-8, y_-16, dur=dur)
def hover(X, Y, dur=.7): x_, y_ = P(X, Y); move(x_-8, y_-16, dur)
def bar(name):
    bx = dict(File=31, Draw=79, Complex=139, Edit=191, Modify=249, View=311, Option=369, Library=434, Auto=491, Pen=537)[name]
    click(bx, 6, dur=.7)
    w = dict(File=(96,34), Draw=(150,34), Complex=(191,34), Edit=(258,35), Modify=(314,34), View=(372,34),
             Option=(450,34), Library=(497,34), Auto=(511,35), Pen=(616,34))[name]
    at(*w)
def item(x_, y_, warp=None, d=.6):
    click(x_, y_, dur=d)
    if warp: at(*warp)
def off(n=3): sl(.2); esc(n)
def tp(s):                      # typed point, pointer must be over the drawing
    typ(s, .09); sl(.3); key('Return'); sl(.45)
def layer(n):
    bar('Pen'); item(500, 34, (216,91)); sl(.3); item(372, 90+14*(n-1), d=.7); sl(.4); off(3)
def filebox(name, okx=297, oky=232):
    at(376,76); sl(.6); key('f'); typ(name, .18); sl(.3); key('Return'); sl(.6); click(okx, oky, dur=.6); sl(1.0)

def main():
    typ('cls'); key('Return'); sl(.5); typ('DX-CAPTURE /V keycad', .1); key('Return'); time.sleep(12)
    sl(1.0)
    at(96, 34)
    cam('full'); say('hook'); say('intro')

    # ---- new drawing, inches
    say('new'); note('sync1', ''); item(45, 35, (445,147)); cam('setup'); sl(.8)
    for i in range(6):
        click(388, 76, dur=.9 if i == 0 else .06); sl(.35)
    say('full'); sl(1.2); click(415, 147, dur=.8); sl(1); cam('full'); home()

    # ---- black background
    say('black'); bar('Option'); item(490, 90, (417,34)); item(455, 34, (473,147)); cam('colors'); sl(.8)
    click(299, 147, dur=.8); sl(.5); click(180, 105, dur=.9); sl(.6); click(463, 147, dur=.7); sl(.8); off(3); cam('full')
    bar('View'); sl(.3); key('r'); sl(.8); off(2); home()

    say('layer'); layer(7); home()

    # ---- plate
    say('circle'); bar('Draw'); item(88, 62, (174,34)); item(110, 34); sl(.3); home(120, 200)
    tp('3.75,3.95'); sl(.8); tp('R3.25,0'); sl(.6); off(3)
    say('offset'); bar('Edit'); item(295, 49); sl(1.0); typ('0.55', .2); sl(.5); key('Return'); sl(.8)
    pick(*P(7.0, 3.95), dur=1.1); sl(.8); pick(*P(6.0, 3.95), dur=.8); sl(.8); off(4)

    # ---- latitude and the calculator
    say('theory'); hover(OXs, OYs, 1.5); sl(1.0); hover(3.75, 6.6, 1.5); hover(OXs, OYs, 1.2)
    say('calc'); click(613, 32, dur=1.0); at(373,76); cam('calc'); sl(.6); click(290, 76, dur=.7); sl(.5)
    typ('SIN(40)*TAN(15)', .2); sl(.8); key('Return'); sl(1.5)
    say('calc2'); click(290, 76, dur=.5); sl(.5); typ('ATAN(0.1722)', .22); sl(.6); key('Return'); sl(3.0)
    done(); click(383, 188, dur=.8); sl(.6); cam('full'); home()

    # ---- hour lines, morning
    say('yellow'); layer(6); hover(OXs, OYs, 1.0)
    say('lines'); bar('Draw'); item(88, 34); sl(.3); home(*P(1.9, 5.6), d=.6)
    first = True
    for a in ANG:
        if a == ANG[1]: say('lines2')
        if not first: key('l'); sl(.25)
        first = False
        tp('3.75,3'); tp('B%s,%s' % (LEN[a], a)); key('Escape'); sl(.35)
    off(3)

    # ---- mirror
    say('mirror'); click(554, 128, dur=.9); sl(.5); home(*P(0.6, 2.4), d=.7)
    bar('Edit'); item(212, 133); sl(.4)
    pick(*P(0.3, 2.5), dur=1.0); sl(.4); pick(*P(3.85, 3.5), dur=1.3); sl(1.0)
    say('mirror2'); key('Escape'); sl(.8); tp('3.75,3'); at(349,175); sl(1.6)
    click(1023-640, 133, dur=1.0); sl(1.5); off(3); click(578, 128, dur=.9); home()

    say('noon'); bar('Draw'); item(88, 34); sl(.3); home(*P(4.6, 5.0), d=.6)
    tp('3.75,3'); tp('B%s,90' % LEN[90]); key('Escape'); sl(.3); off(3)

    # ---- roman font
    say('font'); bar('File'); item(45, 91, (95,34)); sl(.3); item(45, 34, (216,91)); cam('list'); sl(.4)
    for i in range(6): click(214, 180, dur=.6 if i == 0 else .05); sl(.12)
    click(285, 174, dur=.8); sl(.5); filebox('ROMAN'); off(3); cam('full'); home()
    say('setup'); layer(3); bar('Draw'); item(88, 76, (144,34)); item(93, 48, (360,157)); cam('textset'); sl(.6)
    click(516, 121, dur=.9); sl(.5); click(355, 121, dur=.9); sl(.8); click(419, 160, dur=.8); sl(.6); off(3); cam('full')

    # ---- numerals
    say('nums'); bar('Draw'); item(88, 76, (144,34)); item(95, 34); sl(.3)
    def num(s, a):
        X, Y = ray(a, inner(a, 2.975))
        pick(*P(X, Y-.125), dur=.65); sl(.2); typ(s, .09); sl(.15); key('Return'); sl(.3); key('Escape'); sl(.25); key('p'); sl(.2)
    nm = NUMS
    for s, a in nm[0:3]: num(s, a)
    say('nums2')
    for s, a in nm[3:7]: num(s, a)
    say('nums3')
    for s, a in nm[7:13]: num(s, a)
    say('motto'); pick(*P(3.75, 2.35), dur=.9); sl(.4); typ('I COUNT ONLY', .2); sl(.3); key('Return'); sl(.6)
    typ('SUNNY HOURS', .2); sl(.3); key('Return'); sl(.4); key('Escape'); sl(.3); off(3); home(560, 440); cam('motto'); done(); cam('full'); home()

    # ---- symbol library
    say('lib'); bar('File'); item(45, 91, (95,34)); sl(.3); item(45, 34, (216,91)); cam('list'); sl(.4)
    click(285, 106, dur=.9); sl(.6); filebox('MISC'); off(3); cam('full'); home()
    say('star'); bar('Library'); item(427, 34, (316,230)); cam('symbols'); sl(.9)
    click(340, 230, dur=.8); sl(.8); click(340, 230, dur=.2); sl(1.0); click(367, 90, dur=.9); at(433,203); sl(.8)
    say('scale'); click(297, 118, dur=.9); sl(.5); typ('0.05', .25); sl(.5); key('Return'); sl(.6)
    click(408, 175, dur=.8); sl(.6); cam('full'); pick(*P(3.75, 1.55), dur=1.3); sl(1.0); off(3); home()

    # ---- gnomon
    say('gnomon'); layer(4); bar('Complex'); item(155, 34); sl(.3); home(*P(8.6, 5.6), d=.8)
    say('gnomon2'); tp('7.4,3'); tp('R2.4,0'); tp('R0,2.014'); tp('7.4,3'); key('Escape'); sl(.8); off(3)
    say('hatch'); bar('Modify'); item(262, 62, (216,91)); cam('list'); sl(.5); click(214, 180, dur=.6); sl(.5)
    click(285, 174, dur=.7); sl(.8); cam('full'); tp('8.5,3'); sl(.8); key('Escape'); sl(1.2); off(3)
    say('angle'); layer(1); home(); click(613, 278, dur=1.2); sl(.8); home(*P(6.8, 4.6), d=.8)
    say('angle2'); bar('Auto'); item(575, 35); sl(.3); home(*P(8.0, 4.6), d=.7)
    tp('7.4,3'); tp('8.9,3'); tp('8.549,3.964'); sl(.5); off(3); home(600, 440, .6); cam('gnomon'); sl(2.4)
    say('dims'); cam('full'); bar('Auto'); item(470, 35, (559,34)); item(504, 34); sl(.3); home(*P(8.0, 2.0), d=.7)
    tp('7.4,2.6'); tp('9.8,2.6'); sl(.6); off(2)
    bar('Auto'); item(470, 35, (559,34)); item(504, 34); sl(.3); home(*P(5.5, 1.0), d=.7)
    tp('0.5,0.35'); tp('7,0.35'); sl(.8); off(4)
    cam('platedim'); home(120, 260, .9); sl(2.2); done()

    # ---- labels
    say('label'); cam('full'); layer(3); bar('Draw'); item(88, 76, (144,34)); item(95, 34); sl(.3)
    for s, X, Y in (('SUNDIAL PLATE', 8.6, 6.55), ('LATITUDE 40', 8.6, 6.1), ('GNOMON', 8.6, 2.0), ('CUT ONE OF EACH', 8.6, 1.3)):
        pick(*P(X, Y), dur=.7); sl(.2); typ(s, .09); sl(.2); key('Return'); sl(.35); key('Escape'); sl(.3); key('p'); sl(.2)
    off(3)

    # ---- tidy up
    say('marks'); home(*P(3.75, 3.0), d=1.5); sl(.8); move(*P(9.8, 3.0), dur=1.3); sl(.5)
    bar('View'); item(345, 34); sl(1.2); off(2); home(610, 440, .8)

    # ---- save, clear, load
    say('save'); bar('File'); item(45, 63, (376,76)); cam('filebox'); filebox('DIAL'); off(3); cam('full'); home()
    say('reload'); bar('File'); item(45, 35, (445,147)); sl(1.2); click(415, 147, dur=.8); sl(2.0); off(2)
    bar('File'); item(45, 49, (376,76)); cam('filebox'); filebox('DIAL'); off(3); cam('full'); home(610, 440, .8)

    # ---- zoom in the program
    say('zoom'); click(590, 101, dur=1.0); sl(.4); home(); pick(*P(6.9, 2.3), dur=.9); sl(.4); pick(*P(10.0, 5.6), dur=1.2)
    sl(1.5); if_fast_shot('zoomed'); sl(2.0); move(590, 70, 1.0); note('sync2', ''); click(590, 70, dur=.1); sl(1.0); home(610, 440, .6)
    say('outro'); done(); sl(5.0); note('end', '')

if __name__ == '__main__':
    main()
