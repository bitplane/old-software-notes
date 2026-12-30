#!/usr/bin/env python3
"""draw.py - the drawing, step by step, in 960x540 screen pixels. A step is a function; take.py runs them against the
narration, and `draw.py NAME...` runs steps alone with a picture after each ($W/shots/NAME.png) for rehearsing."""
import sys, time
from acorn import *
C = (513, 280)                      # middle of the drum, at Full view of an A4 sheet on its side
PARK = (450, 250)                   # dialogues open round the pointer: always call them from here
# toolbox
T_STRAIGHT, T_ARROW, T_TEXT, T_4PT, T_BOX, T_ELLIPSE = (142, 77), (164, 99), (164, 165), (142, 209), (142, 231), (142, 253)
# swatches of the colour box, as it opens from PARK: filled in by rehearsal
SW = {}
def cue(name): pass                 # take.py replaces this: camera moves and part-line waits
def keys(k, after=.6): key(k); time.sleep(after)
def park(): move(*PARK)
def circle(r):
    click(*T_ELLIPSE); click(C[0] - r, C[1] - r); move(C[0] + r, C[1] + r); click(C[0] + r, C[1] + r, after=.5)
def pick(x, y): click(*T_ARROW); click(x, y, after=.5)
def colourbox(k, *do_):
    park(); keys(k, 1.0); cue('box')
    for a in do_: a()
    click(*SW['ok'], after=.8)
def sw(n): return lambda: click(*SW[n], after=.4)
def rgb(r, g, b):
    def f():
        click(SW['field'], SW['rgb'][0], after=.2)
        for v in (r, g, b): key('Control_L+u'); typed(str(v), .08); key('Down'); time.sleep(.25)
    return f
FILL, LINE, WIDTH, TCOL = 'Control_L+Shift_L+f', 'Control_L+Shift_L+l', 'Control_L+Shift_L+w', 'Control_L+Shift_L+c'
def radiate(number):
    park(); keys('Control_L+F8', 1.1); cue('box')
    click(529, 226, after=.6)                                 # centre of turning: bottom middle
    click(423, 142, after=.2); key('Control_L+u'); typed(str(number)); time.sleep(.3)
    click(560, 324, after=.9)                                 # Circle: the angle follows
    cue('ok'); click(560, 367, after=1.5)
def petal(length, wide, k1, k2):
    x, y = C
    click(*T_4PT)
    for px, py in ((x, y), (x - wide, y - k1), (x - wide // 2, y - k2), (x, y - length), (x + wide // 2, y - k2), (x + wide, y - k1)): click(px, py, after=.25)
    cue('close'); adjust(x, y, after=.8)
    keys('F6', .6)
# ---- the steps
def rim():
    circle(214); cue('pick'); pick(C[0] - 214, C[1]); cue('fill'); colourbox(FILL, sw('red'))
    cue('width'); park(); keys(WIDTH, 1.0); click(519, 262, after=.6); click(520, 307, after=.8)
def head():
    circle(192); cue('pick'); pick(C[0] - 192, C[1]); cue('fill'); colourbox(FILL, sw('cream'))
def lug():
    click(*T_BOX); click(506, 56); click(520, 80, after=.6)
    cue('tick'); click(*T_STRAIGHT); click(495, 281); click(533, 281, after=.2); keys('Return')
def merge():
    pick(514, 56); adjust(526, 281, after=.8); cue('menu')
    menu(600, 300, after=.8); move(680, 302); move(680, 524, .5); time.sleep(.6); click(757, 480, after=1.0)
    cue('grey'); pick(514, 56); colourbox(FILL, sw('grey'))
def lugs():
    radiate(8)
def back():
    petal(130, 43, 39, 85); cue('colour'); pick(C[0], C[1] - 130); colourbox(FILL, sw('orange'))
def backr():
    radiate(20)
def front():
    petal(100, 35, 30, 65); cue('colour'); pick(C[0], C[1] - 100); colourbox(FILL, sw('yellow'))
def frontr():
    radiate(14)
def seeds():
    circle(46); cue('pick'); pick(C[0] - 46, C[1]); colourbox(FILL, rgb(36, 18, 4))
    cue('small'); circle(12); pick(C[0], C[1]); colourbox(FILL, sw('orange'))   # (take.py cues 'box' again here: cut.py swaps that line)
def interp():
    pick(C[0], C[1]); adjust(C[0] - 43, C[1], after=.8); cue('f8')
    park(); keys('F8', 1.2); cue('number'); key('Control_L+u'); typed('7'); time.sleep(.5); cue('ok'); keys('Return', 1.5)
def words():
    click(*T_TEXT); click(420, 143); typed('SUNFLOWER'); keys('Return', .8)
    cue('band'); click(472, 451); typed('BAND'); keys('Return', .8)
def font():
    pick(430, 140); adjust(478, 449, after=.8); cue('font')
    park(); keys('Control_L+Shift_L+t', 1.0); click(327, 240, after=.8); click(440, 160, after=.8); click(518, 355, after=1.0)
    cue('size'); park(); keys('Control_L+Shift_L+s', 1.0); click(513, 224, after=.8); click(504, 300, after=1.2)
    cue('tcol'); colourbox(TCOL, sw('red'))
STEPS = ['rim', 'head', 'lug', 'merge', 'lugs', 'back', 'backr', 'front', 'frontr', 'seeds', 'interp', 'words', 'font']
SW.update(dict(ok=(691, 430), red=(634, 382), cream=(651, 382), grey=(617, 365), orange=(685, 382), yellow=(600, 382),
               field=654, rgb=(253, 291, 329)))
if __name__ == '__main__':
    for n in sys.argv[1:]:
        globals()[n](); time.sleep(.8); shot(n)
