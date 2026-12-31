"""au.py - AutoSketch 2.0 on the 640x480 screen, on top of acorn.py. Menu entry N (dividing lines count) is at y=11+8N."""
import time
from acorn import *
MENUS = dict(draw=(24, 40), change=(88, 100), view=(152, 165), assist=(215, 230), settings=(296, 300), measure=(380, 385), file=(447, 465))
def m(name, n, after=.7):
    hx, ex = MENUS[name]; click(hx, 3, after=.6); click(ex, 11 + 8 * n, after=after)
def xy(X, Y): return (X * 360 / 7, 471 - Y * 360 / 7)
def pt(X, Y, after=.7): click(*xy(X, Y), after=after)
def enter(t, after=.8, inset=True):
    a = time.time(); typed(t, .09); time.sleep(.5); key('Return')
    if inset: LOG.setdefault('typing', []).append([a, time.time() + .1])
    time.sleep(after)
