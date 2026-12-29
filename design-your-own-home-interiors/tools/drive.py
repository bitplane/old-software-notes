#!/usr/bin/env python3
"""Drive the running MAME (run inside the box).  usage: drive.py STEP...
 STEP is one string:  "m X Y" move pointer, "c X Y" click, "dc X Y" double click, "d X1 Y1 X2 Y2" drag,
 "p X Y" press and hold, "r X Y" release at, "s NAME" screenshot, "k KEYSYM" key, "t TEXT" type,
 "w SECONDS" wait, "fast"/"slow" throttle off/on, "cmd ..." a line for ctl.lua.  X Y are pixels of the screenshot."""
import os, sys, time, subprocess
W = os.environ.get('W', os.path.expanduser('~/work/dyoh-int')); os.environ['DISPLAY'] = ':255'
OX, OY, SY = 32, 38, 2.276
def x(*a): subprocess.run(['xdotool', *map(str, a)], check=True)
def cmd(s):
    open(W+'/cfg/cmd.tmp', 'w').write(s+'\n'); os.rename(W+'/cfg/cmd.tmp', W+'/cfg/cmd.txt')
    for _ in range(100):
        if not os.path.exists(W+'/cfg/cmd.txt'): return
        time.sleep(0.02)
def pos():
    for _ in range(50):
        try:
            b = open(W+'/cfg/mouse.txt').read().split()
            if len(b) == 5: return int(b[0]) + 256*int(b[2]), int(b[1]) + 256*int(b[3]), 1 if int(b[4]) & 0x80 else 2
        except (OSError, ValueError): pass
        time.sleep(0.02)
    raise SystemExit('no mouse position: is MAME running?')
def move(px, py):
    for _ in range(80):
        cx, cy, sx = pos()                   # sx: 1 in a 640-wide screen, 2 in a 320-wide one
        tx, ty = max(0, min(640//sx-1, (px-OX)//sx)), max(0, min(199, round((py-OY)/SY)))
        dx, dy = tx-cx, ty-cy
        if abs(dx) <= 1 and abs(dy) <= 1: return
        lim = lambda v: max(-24, min(24, v))
        x('mousemove_relative', '--', lim(dx), lim(dy)); time.sleep(0.09)
    print('pointer stuck at', pos(), 'wanted', (tx, ty))
def down(): x('mousedown', 1); time.sleep(0.25)
def up(): x('mouseup', 1); time.sleep(0.25)
def shot(n):
    time.sleep(0.3)
    subprocess.run(['import', '-window', 'root', '-crop', '704x528+160+120', '+repage', f'{W}/shots/{n}.png'], check=True)
MENUS = {'apple': (55, 90, ['about','started','cache','clock']),
 'file': (120, 150, ['new','open','close','save','saveas','revert','scan','paint','delete','printer','pagesetup','print','quit']),
 'edit': (195, 240, ['undo','cut','copy','paste','clear','all','lock','unlock','group','ungroup','room']),
 'adjust': (287, 320, ['top','bottom','rotl','rotr','fliph','flipv']),
 'text': (382, 400, ['font','arrange']),
 'objects': (485, 470, ['living','dining','bath','kitchen','bedroom','other','custom','saveto','clearsome','clearall','load','savedisk']),
 'options': (609, 420, ['full','finishing','rulers','measure','scale','autoscroll','patterns','defpat','defcol','memory'])}
YS = {'file': [80,107,134,162,189,216,243,270,298,325,352,380,408], 'edit': [80,107,134,162,188,215,242,269,296,323,353],
 'options': [79,106,133,160,188,215,240,268,295,322]}
for step in sys.argv[1:]:
    op, _, rest = step.partition(' '); a = rest.split()
    if op == 'mn':
        tx, ix, items = MENUS[a[0]]; n = items.index(a[1])
        y = YS.get(a[0], [80+27*i for i in range(14)])[n]
        move(tx, 51); down(); move(ix, y); time.sleep(0.5); up(); time.sleep(0.8)
    elif op == 'm': move(int(a[0]), int(a[1]))
    elif op == 'c': move(int(a[0]), int(a[1])); down(); up()
    elif op == 'dc':
        move(int(a[0]), int(a[1]))
        for i in range(2): x('mousedown', 1); time.sleep(0.09); x('mouseup', 1); time.sleep(0.09)
        time.sleep(0.3)
    elif op == 'd': move(int(a[0]), int(a[1])); down(); move(int(a[2]), int(a[3])); time.sleep(0.2); up()
    elif op == 'p': move(int(a[0]), int(a[1])); down()
    elif op == 'r': move(int(a[0]), int(a[1])); up()
    elif op == 's': shot(rest)
    elif op == 'k': 
        parts = rest.split('+')
        for k in parts: x('keydown', k); time.sleep(0.08)
        for k in reversed(parts): x('keyup', k); time.sleep(0.08)
        time.sleep(0.2)
    elif op == 't': x('type', '--delay', 160, rest); time.sleep(0.3)
    elif op == 'w': time.sleep(float(rest))
    elif op == 'fast': cmd('throttle 0')
    elif op == 'slow': cmd('throttle 1')
    elif op == 'cmd': cmd(rest)
    else: raise SystemExit('unknown step '+step)
