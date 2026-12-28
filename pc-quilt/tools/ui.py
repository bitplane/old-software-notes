#!/usr/bin/env python3
"""Drive the Windows 3.1 guest. Points are guest pixels (800 x 600), as in the screenshots.

    ui.py CMD ARGS [: CMD ARGS ...]
    shot NAME          screenshot to $W/shots/NAME.png
    click X Y          move there and click (also rclick, dclick)
    move X Y
    drag X1 Y1 X2 Y2   press at the first point, release at the second
    to X Y | tc X Y    move (and click) from the last position, without going to the corner first.
                       Needed while the program holds the pointer inside an area
    down | up | here | rhere | dbl    buttons without moving
    key KEY...         xdotool key names (Return, Escape, alt+f). Not alt+F4
    type TEXT
    sleep SECONDS

The pointer is moved by relative steps (MouseSpeed=0 in WIN.INI makes them one for one).
"""
import os, re, subprocess, sys, time

W = os.environ.get('W') or os.path.expanduser('~/work/pc-quilt')
N = os.environ.get('N') or '2520'
if N in ('0', '1'):
    sys.exit('refusing the real desktop')
env = dict(os.environ, DISPLAY=':' + N)


def x(*a):
    subprocess.run(['xdotool'] + [str(i) for i in a], env=env, check=True)


def rel(dx, dy, step=25):
    while dx or dy:
        sx = max(-step, min(step, dx))
        sy = max(-step, min(step, dy))
        x('mousemove_relative', '--', sx, sy)
        time.sleep(.012)
        dx -= sx
        dy -= sy


def pos():
    try:
        return tuple(map(int, open(W + '/mouse.pos').read().split()))
    except (OSError, ValueError):
        return (0, 0)


def setpos(px, py):
    with open(W + '/mouse.pos', 'w') as f:
        f.write('%d %d' % (px, py))


def move(px, py):
    for _ in range(22):               # push into the top left corner
        x('mousemove_relative', '--', -50, -50)
        time.sleep(.012)
    time.sleep(.1)
    rel(px, py)
    setpos(px, py)
    time.sleep(.25)


def press(b):
    x('mousedown', b)
    time.sleep(.08)
    x('mouseup', b)
    time.sleep(.08)


def window():
    """x, y, w, h of the DOSBox-X window on the hidden display"""
    wid = subprocess.run(['xdotool', 'search', '--onlyvisible', '--name', 'DOSBox'], env=env,
                         capture_output=True, text=True).stdout.split()[0]
    out = subprocess.run(['xwininfo', '-id', wid], env=env, capture_output=True, text=True).stdout
    get = lambda k: int(re.search(k + r':\s+(-?\d+)', out).group(1))
    return get('Absolute upper-left X'), get('Absolute upper-left Y'), get('Width'), get('Height')


def shot(name):
    os.makedirs(W + '/shots', exist_ok=True)
    p = W + '/shots/' + name + '.png'
    ox, oy, w, h = window()
    subprocess.run(['import', '-window', 'root', '-crop', '%dx%d+%d+%d' % (w, h, ox, oy),
                    '+repage', p], env=env, check=True)
    print(p)


def run(c):
    op, a = c[0], c[1:]
    if op in ('move', 'click', 'rclick', 'dclick'):
        move(int(a[0]), int(a[1]))
        if op != 'move':
            b = 3 if op == 'rclick' else 1
            press(b)
            if op == 'dclick':
                press(b)
    elif op in ('to', 'tc'):
        px, py = pos()
        rel(int(a[0]) - px, int(a[1]) - py, 12)
        setpos(int(a[0]), int(a[1]))
        time.sleep(.35)
        if op == 'tc':
            press(1)
    elif op == 'dbl':
        press(1)
        press(1)
    elif op == 'here':
        press(1)
    elif op == 'rhere':
        press(3)
    elif op == 'down':
        x('mousedown', 1)
        time.sleep(.15)
    elif op == 'up':
        x('mouseup', 1)
        time.sleep(.15)
    elif op == 'drag':
        x1, y1, x2, y2 = map(int, a[:4])
        move(x1, y1)
        x('mousedown', 1)
        time.sleep(.2)
        rel(x2 - x1, y2 - y1, 10)
        setpos(x2, y2)
        time.sleep(.3)
        x('mouseup', 1)
    elif op == 'key':
        for k in a:
            x('key', '--delay', 60, k)
            time.sleep(.15)
    elif op == 'type':
        x('type', '--delay', 90, a[0])
        time.sleep(.2)
    elif op == 'sleep':
        time.sleep(float(a[0]))
    elif op == 'shot':
        shot(a[0])
    else:
        sys.exit('unknown command ' + op)
    time.sleep(.15)


cmds, cur = [], []
for arg in sys.argv[1:]:
    if arg == ':':
        cmds.append(cur)
        cur = []
    else:
        cur.append(arg)
cmds.append(cur)
for c in cmds:
    if c:
        run(c)
