#!/usr/bin/env python3
"""place.py TAB NAME [ITEM,ITEM...] [new] : place tools of one Spiral Binder tab in a grid of 4 x 3 cells.
TAB 0..9 = Lot House Trees Shrubs Plants Project Struct Utility Other Tools.
ITEM = number of the icon on the page, left to right, top to bottom."""
import os, subprocess, sys, time
G = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'g.py')
def g(*a): subprocess.run([G] + [str(i) for i in a], check=True)
TABS = [(144,201),(151,223),(140,246),(144,269),(144,292),(147,315),(146,338),(146,361),(147,384),(147,407)]
def icon(i): return (50 if i % 2 == 0 else 101, [207,250,293,336,379][i // 2])
def cell(k): return 232 + (k % 4) * 128, 90 + (k // 4) * 140
tab, items = int(sys.argv[1]), [int(v) for v in sys.argv[2].split(',')]
g('click', *TABS[tab], ':', 'sleep', .8)
for k, i in enumerate(items):
    x, y = cell(k)
    g('click', *icon(i), ':', 'sleep', .4, ':', 'drag', x, y, x + 90, y + 80, ':', 'sleep', 1)
if len(sys.argv) > 3: g('shot', sys.argv[3])
