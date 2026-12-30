#!/usr/bin/env python3
"""Run inside the box: python3 -I hr.py STEPFILE   (one step per line)
 at PX PY  set the paddles so the program's cursor is at screen pixel PX,PY
 t TEXT    type text          k KEYSYM  press a key     w SEC  wait
 s NAME    screenshot         fast/slow warp on/off     cmd ... line for ctl.lua
 disk 1|2 PATH   put a disk image in a drive"""
import sys, os, math, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
args = sys.argv[1:]; sys.argv = sys.argv[:1]
import drive as D
def pad(px, k, top):
    p = min(255, math.ceil(px / k - 1e-9))
    if int(k * p) != px: print('pixel', px, 'not reachable, gives', int(k * p))
    return p
SHIFTED = dict(zip('~!@#$%^&*()_+{}|:"<>?', "`1234567890-=[]\\;',./"))
NAMES = {' ':'space', '`':'grave', '-':'minus', '=':'equal', '[':'bracketleft', ']':'bracketright', '\\':'backslash',
         ';':'semicolon', "'":'apostrophe', ',':'comma', '.':'period', '/':'slash'}
def press(*keys):
    if len(keys) == 1 and len(keys[0]) == 1:
        c = keys[0]
        if c in SHIFTED: keys = ['Shift_L', NAMES.get(SHIFTED[c], SHIFTED[c])]
        elif c.isupper(): keys = ['Shift_L', c.lower()]
        else: keys = [NAMES.get(c, c)]
    for k in keys: D.x('keydown', k); time.sleep(0.07)
    for k in reversed(keys): D.x('keyup', k); time.sleep(0.07)
def step(line):
    op, _, rest = line.partition(' '); a = rest.split()
    if op == 'at':
        D.cmd('paddle %d %d' % (pad(int(a[0]), 1.094, 279), pad(int(a[1]), .749, 191))); time.sleep(0.45)
    elif op == 't':
        for c in rest: press(c); time.sleep(0.12)
        time.sleep(0.35)
    elif op == 'k': press(*rest.split('+')); time.sleep(0.45)
    elif op == 'w': time.sleep(float(rest))
    elif op == 's': D.shot(rest)
    elif op == 'fast': D.cmd('throttle 0')
    elif op == 'slow': D.cmd('throttle 1')
    elif op == 'cmd': D.cmd(rest)
    elif op == 'disk': D.cmd('load :sl6:diskiing:%s:525 %s' % (int(a[0]) - 1, a[1]))
    else: raise SystemExit('unknown step ' + line)
press("Shift_L"); time.sleep(1.0)
for line in open(args[0]):
    line = line.rstrip('\n')
    if line and not line.startswith('#'): step(line)
