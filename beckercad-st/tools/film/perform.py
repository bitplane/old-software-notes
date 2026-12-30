#!/usr/bin/env python3
"""perform.py [--from ID] [--to ID] : play the script's actions, one AVI per line in avi/ID.avi."""
import sys, os, argparse, time, glob
sys.path.insert(0, os.path.dirname(__file__))
from st import *
import st
from script import LINES

PARAM, LAYERS, MEAS, FILE = 383, 127, 251, 71
def icon(x, y, settle=0.6): click(x, y, settle=settle); stable(0.25, 2)
def bar1(): icon(40, 350)
def bar2(): icon(85, 350)
def rclick(): click(b=3, settle=0.6); stable(0.25, 2)
def ctrl(k): key('Control_L+'+k); stable(0.8)
def rot(a, b, n, ang):
    rng(a, b); ctrl('r'); move(300, 200); tab('62', '72'); stable(); esleep(0.4)
    type_(n); key('Return'); stable(); esleep(0.4); type_(ang); key('Return'); stable(1.5, 5)
    rclick()
def gesture(*pts, hold=0.5):
    for p in pts: move(*p, rate=220); esleep(hold)

def s01(): move(330, 200, 200); gesture((200, 120), (420, 250), (320, 190), hold=1.0)
def s02(): gesture((139, 355), (463, 355), (463, 385), (139, 385), hold=0.35); gesture((513, 355), (585, 385), (320, 200))
def s03():
    menu(PARAM, 392, 27, 220); stable(1.5, 4); gesture((45, 163), hold=0.4); click(154, 163, settle=1.2); click(29, 97, settle=1.0); stable(1, 4)
def s04(): icon(139, 354); move(233, 186); tab('62', '72', 0.2); move(300, 190, 150)
def s05(): move(262, 186, 120); tab('71', '72'); esleep(0.4); rclick()
def s39():
    bar1(); icon(139, 384); move(233, 186); tab('62', '72'); move(318, 186, 120); tab('107', '72'); move(300, 186, 150); tab('102', '72'); esleep(0.6); rclick()
def s06(): bar2(); icon(175, 384); gesture((175, 384), (233, 168))
def s07(): move(233, 169); tab('62', '61'); move(217, 138, 100); tab('54', '48'); move(232, 111, 100); tab('62', '35'); stable(1)
def s08(): rng((205, 106), (258, 166)); ctrl('h'); move(233, 130, 150); tab('62', '50'); stable(1.2)
def s09(): rclick(); gesture((217, 140), (249, 140), (233, 111), hold=0.6)
def s10(): bar1(); icon(427, 354); move(233, 160); tab('62', '57'); move(233, 122, 100); tab('62', '40'); stable(0.6)
def s11(): rng((205, 106), (258, 166)); ctrl('r'); move(233, 187, 120); tab('62', '72'); stable(); esleep(0.4)
def s12(): type_('5', 0.3); esleep(0.5); key('Return'); stable(); esleep(0.5); type_('60', 0.3); esleep(0.5); key('Return'); stable(1.5, 5)
def s13(): rclick(); gesture((233, 130), (282, 158), (282, 215), (233, 245), (184, 215), (184, 158), hold=0.3)
def s14(): icon(139, 354); move(233, 101); tab('62', '29.5'); move(237, 101, 80); tab('64', '29.5')
def s15(): rot((223, 92), (243, 111), '23', '15')
def s16(): gesture((233, 101), (318, 187), (233, 272), (148, 187), (233, 101), hold=0.15); move(330, 230)
def s17():
    icon(139, 354); move(257, 145, 200); tab('74', '51.2'); move(262, 145, 80); tab('76.5', '51.2'); rot((253, 140), (266, 153), '5', '60')
def s18():
    menu(PARAM, 392, 107); stable(1, 4); click(363, 252, settle=0.8); click(325, 289, settle=0.6); key('Escape'); type_('2', 0.3); key('Return'); stable(); click(263, 69, settle=1.0); stable(1, 4)
def s19(): bar2(); rng((213, 166), (253, 206)); icon(463, 384); stable(1.5, 4); rclick()
def s20(): bar1(); icon(283, 354); move(380, 95); tab('135', '27'); move(416, 277, 130); tab('153', '117'); stable(0.8)
def s21(): move(416, 162); tab('153', '60'); move(491, 210, 110); tab('190', '84'); stable(0.8)
def s22():
    bar2(); icon(283, 354); click(462, 162, settle=0.9); click(491, 186, settle=0.9); stable(); click(462, 210, settle=0.9); click(491, 191, settle=0.9); stable(); rclick()
def s23():
    ctrl('l'); click(298, 140, settle=0.8); click(198, 94, settle=1.0); stable(1); bar1(); icon(427, 354); move(386, 96); tab('138', '27'); move(386, 276, 130); tab('138', '117'); stable(0.8)
def s24(): ctrl('l'); click(298, 122, settle=0.8); click(198, 94, settle=1.0); stable(1)
def s25(): menu(LAYERS, 124, 43, 220); stable(1); esleep(1.0); click(320, 239, settle=0.8); stable()
def dim(a, b, pa, pb):
    move(*pa); tab(*a); move(*pb, rate=130); tab(*b); stable(0.6)
def s26(): menu(MEAS, 255, 27); dim(('17', '124'), ('107', '124'), (142, 291), (324, 291))
def s27():
    dim(('128', '27'), ('128', '117'), (366, 95), (366, 277))
    dim(('135', '123'), ('153', '123'), (380, 289), (416, 289))
    dim(('153', '123'), ('190', '123'), (416, 289), (491, 289))
    dim(('196', '60'), ('196', '84'), (504, 162), (504, 210))
def s28():
    bar1(); icon(139, 354); ctrl('t'); click(478, 213, settle=1.0); click(158, 105, settle=1.0); stable(1)
def s29(): icon(513, 355); click(345, 303, settle=0.8); type_('BUTTER PRINT', 0.14); key('Escape'); stable(1)
def s30():
    ctrl('t'); click(478, 193, settle=0.6); click(158, 105, settle=0.8); stable(1); icon(513, 355); click(345, 321, settle=0.6)
    type_('PEAR, CUT 3 DEEP', 0.11); key('Escape'); stable(1)
def s31(): icon(139, 354); icon(585, 385); click(138, 90, settle=0.7); click(328, 284, settle=1.0); stable(1.5, 4)
def s32(): gesture((320, 80), (420, 180), (320, 270), (230, 180), (320, 175), hold=0.8)
def s33():
    click(10, 29, settle=1.0); stable(1.5, 4)
    menu(LAYERS, 124, 75); stable(1); type_('1', 0.3); key('Return'); stable(1); menu(LAYERS, 140, 155); stable(1.5, 4)
def s34(): gesture((390, 250), (250, 140), hold=0.8); menu(LAYERS, 135, 171); stable(1.5, 4)
def s35():
    menu(FILE, 100, 91); esleep(3); click(392, 159, settle=0.6); esleep(3); click(330, 119, settle=0.6); key('Escape')
    type_('BUTTER.CAD', 0.2); esleep(0.8); key('Return'); esleep(3); stable(1, 4)
def s36(): menu(FILE, 100, 27); stable(1); click(271, 240, settle=1.0); stable(1.5, 4)
def s37(): menu(FILE, 100, 59); esleep(3); click(240, 182, settle=1.0); esleep(1); key('Return'); esleep(4); stable(2, 4)
def s38(): gesture((233, 187), (440, 200), (380, 320), hold=1.2); move(560, 250, 200)

ap = argparse.ArgumentParser(); ap.add_argument('--from', dest='a', default='01'); ap.add_argument('--to', dest='b', default='38'); ap.add_argument('--norec', action='store_true')
o = ap.parse_args()
ids = [i for i, _ in LINES]
for i in ids[ids.index(o.a):ids.index(o.b)+1]:
    t = time.monotonic(); print(i, flush=True)
    if not o.norec: rec_start(i); esleep(0.25)
    globals()['s'+i]()
    esleep(0.3)
    if not o.norec: rec_stop()
    shot('seg-'+i); print(f'   {time.monotonic()-t:.1f}s', flush=True)
