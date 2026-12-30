#!/usr/bin/env python3
"""Drive TurboDraw and keep a still of every step, on a film clock that does not depend on how busy the machine is.

Every pointer position, click and key is sent to the program, then we wait until it has stopped painting (measured in
processor time of DOSBox-X itself, so a loaded machine only makes the take slower), and the screen is read from the
Xvfb frame buffer. tools/cut.py plays the stills back at a human pace. Coordinates are the 640x350 EGA pixels."""
import io, json, mmap, os, subprocess, sys, time
import numpy as np
from PIL import Image
N = os.environ.get('N', '297'); os.environ['DISPLAY'] = ':' + N
W = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OX, OY = 192, 184
TEXT = True                    # the DOS menu has a blinking cursor
RATE = 12                      # pointer positions per second of film
pos = [320, 175]
T = 0.0                        # film clock, seconds
TIMELINE, EV = [], []          # (time, still number), (time, kind, data)

_f = open(f'{W}/fb/Xvfb_screen0', 'rb')
_m = mmap.mmap(_f.fileno(), 0, prot=mmap.PROT_READ)
_fb = np.frombuffer(_m, np.uint8, 1024 * 768 * 4, len(_m) - 1024 * 768 * 4).reshape(768, 1024, 4)
def grab():
    return _fb[OY:OY+400, OX:OX+640, 2::-1].tobytes()
_pid = next(p for p in os.listdir('/proc') if p.isdigit() and open(f'/proc/{p}/cmdline', 'rb').read().startswith(b'dosbox-x\0-conf\0' + os.path.realpath(W).encode()))
_tick = os.sysconf('SC_CLK_TCK')
def cpu():
    f = open(f'/proc/{_pid}/stat').read().rsplit(')', 1)[1].split()
    return (int(f[11]) + int(f[12])) / _tick
def settle(budget=.12, limit=90):
    """return once the screen has stood still while DOSBox-X used `budget` processor seconds"""
    c0 = cpu(); t0 = time.time(); last = grab()
    while cpu() - c0 < budget and time.time() - t0 < limit:
        time.sleep(.03); g = grab()
        if g != last and (not TEXT or np.count_nonzero(np.frombuffer(g, np.uint8) != np.frombuffer(last, np.uint8)) > 100):
            last, c0 = g, cpu()
    return last

ids = {}
STILLS = os.environ.get('STILLS', f'{W}/stills')
os.makedirs(STILLS, exist_ok=True)
def still(img=None):
    img = img or grab()
    k = ids.get(img)
    if k is None:
        k = ids[img] = len(ids)
        Image.frombytes('RGB', (640, 400), img).save(f'{STILLS}/{k:05d}.png', compress_level=1)
    if not TIMELINE or TIMELINE[-1][1] != k:
        TIMELINE.append((T, k))
    return k
def hold(t):
    global T
    T += max(0, t)
def ev(kind, data): EV.append((T, kind, data))

def x(*a): subprocess.run(['xdotool', *map(str, a)], check=True)
def move(tx, ty, dur=None):
    sx, sy = pos
    d = ((tx-sx)**2 + (ty-sy)**2) ** .5
    if dur is None: dur = min(1.3, .25 + d/420)
    n = max(1, round(dur * RATE))
    for i in range(1, n+1):
        u = i/n; u = u*u*(3-2*u)
        x('mousemove', OX+round(sx+(tx-sx)*u), OY+round(sy+(ty-sy)*u))
        img = settle(.035)
        hold(dur / n); still(img)
    pos[:] = [tx, ty]
    still(settle(.1))
def click(b=1, after=.35):
    hold(.1)
    ev('click', [b, *pos])
    x('mousedown', b); still(settle(.15)); hold(.12)
    x('mouseup', b); still(settle(.15)); hold(after)
def p(tx, ty, after=.35, dur=None): move(tx, ty, dur); click(1, after)
def r(after=.35): click(3, after)
def key(k, after=.35):
    x('key', k); still(settle(.3 if TEXT else .2)); hold(after)
def typ(s, per=.13):
    for ch in s:
        x('key', 'shift+' + SHIFT[ch] if ch in SHIFT else KEYS.get(ch, ch))
        still(settle(.07)); hold(per)
    hold(.3)
KEYS = {' ': 'space', '.': 'period', '-': 'minus'}
SHIFT = {':': 'semicolon', **{c: c.lower() for c in 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'}}

# menus
MAIN = dict(draw=20, edit=34, config=48, file=62, style=76, help=90, library=104)
def main(name, after=.8): p(24, MAIN[name], after)
def icon(row, col, after=.7): p(112+32*col, 36+24*row, after)
def item(i, after=.8): p(130, 20+14*i, after)
