#!/usr/bin/env python3
"""draw.py - the ball field, step by step, in 960x540 screen pixels. One millimetre on the sheet is one foot.
take.py supplies say() and cam() and runs the steps in STEPS."""
import math, subprocess, time
from acorn import *
def grab(crop):
    return subprocess.run(['import', '-display', DISP, '-window', 'root', '-crop', crop, '-depth', '8', 'rgb:-'], capture_output=True, timeout=30).stdout
def pixel(x, y): return tuple(grab(f'1x1+{x}+{y + TOP}')[:3])
def settle(limit=15.0):
    """wait until the program has finished redrawing: two pictures in a row are the same"""
    end = time.time() + limit; time.sleep(.3); a = grab(f'{SIZE}+0+{TOP}')
    while time.time() < end:
        time.sleep(.35); b = grab(f'{SIZE}+0+{TOP}')
        if a == b: return
        a = b
    print('not settled', flush=True)
def until(x, y, rgb, limit=15.0):
    end = time.time() + limit
    while time.time() < end:
        c = pixel(x, y)
        if len(c) == 3 and sum(abs(p - q) for p, q in zip(c, rgb)) < 40: return True
        time.sleep(.2)
    print('never saw', rgb, 'at', x, y, 'but', pixel(x, y), flush=True); return False
PENS = {1: (0, 0, 0), 8: (150, 80, 0), 16: (205, 255, 105), 18: (213, 160, 0), 23: (255, 255, 255)}
def P(x, y): return (round(47 + 1.766 * x), round(467.3 - 1.766 * y))      # sheet mm -> screen
say = lambda n: None
cam = lambda v, d=1.0: None
LOG['typing'] = []
focus = False
# camera views: centre x, centre y, width
WORK, FIELD, LOW = (416, 236, 832), (316, 272, 640), (310, 370, 380)
TOOLS = {'line': 53, 'rect': 93, 'circle': 133, 'arc': 153, 'text': 233, 'dim': 273, 'fill': 299, 'multi': 319, 'select': 421}
def tool(n): 
    global focus; click(12, TOOLS[n]); 
def opt(n, view):
    global focus; adjust(12, TOOLS[n], after=.4); focus = False; settle(); cam(view, .8); time.sleep(.2)
def field(x, y, s):
    global focus; click(x, y, after=.25); key('Control_L+u'); typed(str(s), .025); time.sleep(.15); focus = False
def pt(*pts):
    global focus
    for s in pts:
        if not focus: click(585, 28, after=.3); focus = True
        t = time.time(); key('Control_L+u'); typed(s, .025); time.sleep(.25); key('Return'); LOG['typing'].append([t, time.time() + .9]); time.sleep(.35)
def at(x, y, b=1, after=.5): click(*P(x, y), b=b, after=after)
def snap_end(): click(147, 28, after=.3)
def snap_off(): click(75, 28, after=.3)
def clear(): key('Control_L+z'); time.sleep(.5)
def pen(n):
    cam((416, 270, 960), .8); settle(); menu(110, 69, after=.3); until(92, 50, (255, 0, 0)); time.sleep(.5); click(125, 28 + 22 * (n - 1), after=.6); settle(); cam(FIELD, .8)
    print('pen', n, pixel(83, 63), flush=True)
H = '148.5,16'
def lines():
    say('l1'); cam(FIELD); move(*P(148.5, 16)); time.sleep(3.5)
    say('l2'); tool('line'); opt('line', (220, 150, 520)); click(41, 198); click(135, 247, after=.6); cam(WORK)
    say('l3'); pt(H, 'P 180,45')
    say('l4'); pt(H, 'P 180,135'); cam(FIELD)
def fence():
    say('f1'); tool('arc'); opt('arc', (230, 297, 620)); click(41, 204); click(134, 447, after=.6); cam(WORK)
    say('f2'); pt(H); snap_end(); cam(FIELD); at(275.2, 142.6, after=1.5); at(21.8, 142.6, after=1.0); snap_off()
def diamond():
    say('d1'); tool('rect'); opt('rect', (240, 235, 600)); click(41, 168, after=.5)
    say('d2'); field(108, 246, 60); field(108, 274, 60); field(95, 320, 45); click(141, 382, after=.6); cam(WORK); pt(H); cam(FIELD)
def dirt():
    say('a1'); tool('arc'); cam(WORK); pt('148.5,62', '207.15,74.65', '89.85,74.65'); cam(FIELD)
    say('a2'); tool('line'); snap_off(); pt(H); snap_end(); at(206.6, 74.2, after=.8); snap_off(); pt(H); snap_end(); at(90.4, 74.2, after=.8); snap_off()
def paint():
    say('c1'); opt('fill', (300, 370, 560)); click(60, 337, after=.4); field(357, 448, 0); click(345, 475, after=.6); pen(18)
    say('c2'); tool('select'); drag(190, 240, 430, 452, t=1.6); time.sleep(.8); key('Control_L+Shift_L+F6'); settle(); time.sleep(1.0)
    say('c3'); clear(); tool('select'); at(148.5, 112); key('Control_L+F9'); time.sleep(1.0); clear()
def grass():
    say('g1'); tool('fill'); pen(16); tool('select'); at(148.5, 196); at(54.5, 110, b=3); at(242.5, 110, b=3, after=1.0)
    say('g2'); key('Control_L+Shift_L+F6'); time.sleep(2.2); clear(); at(148.5, 168); key('Control_L+F9'); time.sleep(1.2); clear()
def mound():
    say('m1'); tool('circle'); opt('circle', (240, 215, 540)); click(41, 208); field(89, 279, 9); click(134, 308, after=.6); pen(18); cam(WORK); pt('148.5,62'); cam(LOW)
    say('m2'); opt('circle', (240, 215, 540)); field(89, 279, 13); click(134, 308, after=.6); cam(WORK); pt(H); cam(LOW)
    say('m3'); tool('fill'); pen(18); cam(LOW); tool('select'); drag(*P(136, 75), *P(161, 50), t=.8); settle(); at(161.5, 16, b=3); key('Control_L+Shift_L+F6'); time.sleep(1.5); clear()
def bases(c=(148.5, 58.43), b=(190.93, 58.43), ink=23, tick=True):
    where = '%g,%g' % b; box = (*P(b[0] - 7, b[1] + 7), *P(b[0] + 7, b[1] - 7))
    say('b1'); opt('rect', (240, 235, 600)); click(41, 144); field(108, 246, 5); field(108, 274, 5); click(141, 382, after=.6); pen(ink); cam(WORK); pt(where); cam((380, 392, 300))
    tool('fill'); pen(ink); tool('select'); drag(*box, t=.8); time.sleep(.6); key('Control_L+Shift_L+F6'); settle(); clear()
    say('b3'); tool('select'); drag(*box, t=.8); time.sleep(.6); key('F4'); time.sleep(1.0); pt(where); settle(); time.sleep(.5)
    say('b2'); opt('multi', (240, 350, 640)); click(39, 216, after=.6); field(138, 312, 4)
    if tick: click(41, 338, after=.4)
    field(105, 357, 90); click(141, 521, after=.8); cam(WORK); pt('%g,%g' % c, where); settle(); cam(FIELD); clear()
def boxes():
    say('x1'); opt('rect', (240, 235, 600)); click(41, 168); field(108, 246, 4); field(108, 274, 8); field(95, 320, 0); click(141, 382, after=.6); pen(23); cam(WORK); pt('141,12'); cam((309, 438, 260))
    say('x2'); tool('select'); drag(*P(138.5, 9), *P(147.5, 23), t=.8); time.sleep(.6); key('Control_L+Shift_L+F9'); time.sleep(1.0); cam(WORK); pt('148.5,5', '148.5,40'); cam((309, 438, 260)); time.sleep(1.0); clear(); say('x3'); cam((309, 438, 260))
def posts():
    say('p1'); opt('circle', (240, 215, 540)); field(89, 279, 2); click(134, 308, after=.6); pen(8); cam(WORK); pt('275.78,143.28'); cam((500, 230, 320))
    tool('multi'); pen(8); tool('select'); settle(); drag(*P(271, 149), *P(280.5, 138), t=.8); time.sleep(.6)
    say('p2'); opt('multi', (240, 350, 640)); field(138, 312, 9); field(105, 357, 11.25); click(141, 521, after=.8); cam(WORK); pt(H, '275.78,143.28'); cam(FIELD); clear(); say('p3')
def dim(a, b, c, view):
    pt(a, b, c); cam(view, .8); time.sleep(.6)
def sizes():
    say('k1'); opt('dim', (250, 350, 680))
    for i in range(4): click(165, 200, after=.45)
    say('k6'); click(174, 520, after=.8); pen(1); cam(WORK)
    say('k2'); dim(H, '190.93,58.43', '186,30', (340, 410, 360)); shot('dimbox'); time.sleep(.8); key('Return'); time.sleep(1.5)
    say('k3'); cam(WORK); dim(H, '148.5,100.85', '132,55', FIELD); key('Return'); time.sleep(1.5)
    say('k4'); cam(WORK); dim(H, '148.5,62', '163,42', FIELD); key('Return'); time.sleep(1.0)
    say('k5'); cam(WORK); dim(H, '21.22,143.28', '74,68', FIELD); key('Return'); time.sleep(1.5)
def title():
    say('t1'); tool('text'); opt('text', (300, 320, 520)); say('t3'); field(216, 240, 'NORTH LOT BALL FIELD'); field(113, 354, 6); field(242, 354, 8); click(389, 443, after=.6); pen(1); cam(WORK); pt('6,24'); cam(LOW)
    say('t2'); opt('text', (300, 320, 520)); field(216, 240, 'SIZES IN FEET'); field(113, 354, 5); field(242, 354, 6); click(389, 443, after=.6); cam(WORK); pt('6,12'); cam(FIELD)
def refuse():
    say('s1'); cam((416, 270, 832)); clear(); move(700, 300); time.sleep(2.0); key('F3'); time.sleep(.3); cam((480, 270, 700)); time.sleep(3.5); shot('refused')
    say('s2'); time.sleep(1.0); click(532, 236, after=1.0); cam(FIELD); move(720, 300)
STEPS = [lines, fence, diamond, dirt, paint, grass, mound, bases, boxes, posts, sizes, title, refuse]
