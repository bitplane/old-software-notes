#!/usr/bin/env python3
"""Send keys and mouse to the DOSBox-X window on a hidden display.
vk.py -d N CMD ARGS ...   several commands may follow one another:
  type TEXT      type text (one key at a time)
  line TEXT      type text and Return
  key NAME...    xdotool key names (Return Escape F1 shift+F1 ctrl+F5 alt+F5 Up KP_Add ...); ends at next command word
  move DX DY     relative mouse move in mickeys (split into small steps; the grab clips big ones)
  goto X Y       put VersaCAD's cursor on screen dot X,Y of the 800x600 screen (2D, homes first;
                 snap must be None [F2 n] to land on the dot)
  click [B]      press and release button B (1 left, 2 middle, 3 right)
  capture        click the middle of the window so DOSBox-X takes the mouse. Needed once, after the
                 graphics screen is up (movement is ignored until then)
  home           push VersaCAD's cursor to its lower left limit
  sleep SECS
"""
import os, subprocess, sys, time
WORDS = {'type', 'line', 'key', 'goto', 'move', 'click', 'home', 'sleep', 'capture'}
args = sys.argv[1:]
disp = None
if args and args[0] == '-d':
    disp = int(args[1]); args = args[2:]
assert disp is not None and disp >= 100, 'say which hidden display: vk.py -d N ...'
env = dict(os.environ, DISPLAY=f':{disp}')
def xdo(*a):
    subprocess.run(['xdotool', *a], env=env, check=True)
win = subprocess.run(['xdotool', 'search', '--onlyvisible', '--class', 'dosbox'], env=env,
                     capture_output=True, text=True).stdout.split()
if win:
    subprocess.run(['xdotool', 'windowfocus', win[-1]], env=env, capture_output=True)
NAMES = {' ': 'space', '.': 'period', ',': 'comma', '-': 'minus', '_': 'shift+minus', '/': 'slash',
         '\\': 'backslash', ':': 'shift+semicolon', ';': 'semicolon', '=': 'equal', '+': 'shift+equal',
         '*': 'shift+8', '(': 'shift+9', ')': 'shift+0', '"': 'shift+apostrophe', "'": 'apostrophe',
         '?': 'shift+slash', '!': 'shift+1', '@': 'shift+2', '#': 'shift+3', '$': 'shift+4',
         '%': 'shift+5', '^': 'shift+6', '&': 'shift+7', '<': 'shift+comma', '>': 'shift+period',
         '[': 'bracketleft', ']': 'bracketright'}
# xdotool sends Alt with a function key given by name, so send its keycode
FKEYS = {f'F{n}': str(66 + n) for n in range(1, 11)}
FKEYS.update({'KP_Add': '86', 'KP_Subtract': '82', 'KP_Multiply': '63', 'KP_Divide': '106', 'KP_Enter': '104',
              'KP_7': '79', 'KP_8': '80', 'KP_9': '81', 'KP_4': '83', 'KP_5': '84', 'KP_6': '85',
              'KP_1': '87', 'KP_2': '88', 'KP_3': '89', 'KP_0': '90', 'KP_Decimal': '91'})
def xout(*a):
    return subprocess.run(['xdotool', *a], env=env, capture_output=True, text=True, check=True).stdout
def press(k):
    if '+' in k and len(k) > 1:
        mod, key = k.split('+', 1)
        key = FKEYS.get(key, key)
        xdo('keydown', mod); time.sleep(.05); xdo('keydown', key); time.sleep(.06)
        xdo('keyup', key); time.sleep(.03); xdo('keyup', mod)
    else:
        k = FKEYS.get(k, k)
        xdo('keydown', k); time.sleep(.06); xdo('keyup', k)
    time.sleep(.08)
def typ(s):
    for ch in s:
        if ch in NAMES: press(NAMES[ch])
        elif ch.isupper(): press('shift+' + ch.lower())
        else: press(ch)
def move(dx, dy):
    while dx or dy:
        sx, sy = max(-150, min(150, dx)), max(-150, min(150, dy))
        xdo('mousemove_relative', '--', str(sx), str(sy)); time.sleep(.08)
        dx -= sx; dy -= sy
    time.sleep(.15)
def home():
    # VersaCAD adds up mickeys and stops at 0, so push down and left until both are 0
    for _ in range(8):
        xdo('mousemove_relative', '--', '-300', '250'); time.sleep(.08)
    time.sleep(.3)
i = 0
while i < len(args):
    c = args[i]; i += 1
    if c == 'type': typ(args[i]); i += 1
    elif c == 'line': typ(args[i]); i += 1; press('Return')
    elif c == 'key':
        while i < len(args) and args[i] not in WORDS:
            press(args[i]); i += 1
    elif c == 'move': move(int(args[i]), int(args[i+1])); i += 2
    elif c == 'goto':
        x, y = int(args[i]), int(args[i+1]); i += 2
        home(); move(round((x + 66) / 1.44), -round((533 - y) / 1.44))
    elif c == 'click':
        b = '1'
        if i < len(args) and args[i] in '123': b = args[i]; i += 1
        xdo('mousedown', b); time.sleep(.1); xdo('mouseup', b); time.sleep(.2)
    elif c == 'home': home()
    elif c == 'capture':
        wid = xout('search', '--onlyvisible', '--class', 'dosbox').split()[-1]
        g = dict(l.split('=') for l in xout('getwindowgeometry', '--shell', wid).split())
        xdo('mousemove', str(int(g['X']) + int(g['WIDTH']) // 2), str(int(g['Y']) + int(g['HEIGHT']) // 2))
        time.sleep(.3); xdo('mousedown', '1'); time.sleep(.1); xdo('mouseup', '1'); time.sleep(.5)
    elif c == 'sleep': time.sleep(float(args[i])); i += 1
    else: sys.exit('unknown command ' + c)
