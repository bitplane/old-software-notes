#!/usr/bin/env python3
"""draw.py - the chopper-plate drawing in Technobox Drafter, step by step (run inside tools/box).
usage: draw.py STEP...   each STEP is one function below; a picture shots/STEP.png is taken after it."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from hand import Hand
h = Hand()

# ---- positions
def S(x, y):                       # millimetres on the A5 sheet -> Atari screen pixels
    return round(145 + x * 2.133), round(376.5 - y * 2.135)
def tool(row, col, rest=.3):
    h.click(36 + 24 * (col - 1), 73 + 24 * (row - 1)); h.wait(rest)
MENU = {'datei': 70, 'blatt': 135, 'param': 205, 'linie': 275, 'text': 340, 'symbol': 385, 'mass': 435, 'schraff': 500}
def menu(title, line, x=None, look=.5):
    mx = MENU[title]
    h.move(mx, 52); h.move(mx + 5, 8, .25); h.wait(.9 + look)
    h.click(x or mx + 10, 31 + 16 * line)
    h.wait(.6)
def pt(s, after=.5):               # a typed point, e.g. pt('x=20,y=30')
    h.wait(.35); h.type(s[:1]); h.wait(.5); h.type(s[1:], .05); h.wait(.2); h.key('Return'); h.wait(after)
def value(s, after=.6):            # fill a value box
    h.wait(.6); h.key('Escape'); h.wait(.2); h.type(str(s), .08); h.wait(.3); h.key('Return'); h.wait(after)
def park():
    h.move(*S(100, 25))

# ---- the drawing
CX, CY = 62, 80
def centre_lines():
    h.key('Alt_L+t'); h.wait(.4); h.key('Alt_L+1'); h.wait(.4)
    tool(2, 1); pt('x=22,y=80'); pt('x=80,y=0'); pt('x=62,y=40'); pt('x=0,y=80')
def ring(r):                         # the arc tool: start and end at the same spot go all the way round
    pt('x=62,y=80', .3); pt('x=%d,y=0' % r, .3); pt('x=%d,y=0' % r, .5)
def rim():
    h.key('Alt_L+v'); h.wait(.4); h.key('Alt_L+3'); h.wait(.4)
    tool(4, 2); pt('x=62,y=80', .3); pt('x=34.91,y=2.5', .3); pt('x=34.91,y=-2.5', .6); ring(5)
def pitch_circles():
    h.key('Alt_L+t'); h.wait(.4); h.key('Alt_L+1'); h.wait(.4)
    ring(16); ring(27)
def inner_hole():
    h.key('Alt_L+v'); h.wait(.4); h.key('Alt_L+3'); h.wait(.4)
    tool(4, 1); pt('x=62,y=96'); value(4)
def inner_turn():
    tool(8, 2); pt('x=57,y=91'); pt('x=10,y=10'); pt('x=62,y=80'); value(5, .8); value(60, 1.5)
def outer_hole():
    tool(4, 1); pt('x=62,y=107')
def outer_turn():
    tool(8, 2); pt('x=57,y=102'); pt('x=10,y=10'); pt('x=62,y=80'); value(11, .8); value(30, 2)
def notch():
    tool(2, 2); pt('x=96.91,y=82.5'); pt('x=-3,y=0'); pt('x=0,y=-5'); pt('x=3,y=0'); tool(2, 1)
def section():
    tool(2, 3)
    for lo, hi in ((45, 49), (57, 60), (68, 75), (85, 92), (100, 103), (111, 115)):
        pt('x=138,y=%d' % lo, .2); pt('x=6,y=%d' % (hi - lo), .2)
def hatch():
    menu('schraff', 7, 530, 1.0); value(2)
    menu('schraff', 0, 530); pt('x=136,y=43'); pt('x=10,y=74', 1.5)
    menu('schraff', 1, 530, .8); h.wait(1.5)
def faces():
    tool(2, 1); pt('x=138,y=45'); pt('x=0,y=70'); pt('x=144,y=45'); pt('x=0,y=70')
    h.key('Alt_L+t'); h.wait(.4); h.key('Alt_L+1'); h.wait(.4)
    pt('x=132,y=80'); pt('x=18,y=0')
    h.key('Alt_L+v'); h.wait(.4); h.key('Alt_L+3'); h.wait(.4)

def dim(row, col, on, at):          # click the thing, then click where the figure goes
    tool(row, col); h.click(*S(*on)); h.wait(.8); h.click(*S(*at)); h.wait(1.2)
def d_thick(): dim(10, 2, (141, 45), (141, 38))
def d_bore():  dim(12, 2, (65.5, 83.5), (30, 120))
def d_hole():  dim(12, 2, (88.2, 96.3), (105, 119))
def d_p16():   dim(12, 2, (70, 66.1), (103, 45))
def d_p27():   dim(12, 2, (42.9, 60.9), (22, 45))
def d_notch(): dim(10, 2, (93.91, 81.6), (108, 80))
def d_option():
    menu('mass', 4, 480, .8); h.wait(1.5)
def edit(at, text):
    tool(7, 4); h.click(*S(*at)); h.wait(1); value(text, 1.2); h.key('Return'); h.wait(1.2); h.key('Return'); h.wait(1.2)
def title():
    menu('text', 0, 370); value(6)
    tool(2, 5); pt('x=14,y=20', .8); h.type('CHOPPER PLATE - 6 THICK', .12); h.wait(.5); h.key('Return'); h.wait(1)
def save():
    h.key('Control_L+s'); h.wait(2); h.click(260, 252); h.wait(4)
def boot():
    h.home(); h.move(70, 60); h.move(75, 8); h.wait(2); h.click(75, 8); h.wait(1); h.click(300, 300); h.wait(1)
def new():
    menu('datei', 0, 75); h.wait(1.5); h.type('SCHEIBE', .1); h.click(313, 190); h.wait(.6); h.click(408, 281); h.wait(3)

if __name__ == '__main__':
    for a in sys.argv[1:]:
        if a in globals() and callable(globals()[a]):
            globals()[a](); h.wait(1.2); h.shot(a)
        else: h.do(a)
