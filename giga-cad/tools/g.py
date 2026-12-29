#!/usr/bin/env python3
"""g.py CMD... - drive Giga-CAD in VICE (run inside tools/box, after start.sh). Commands, in order:
 k:KEY     tap a host key (xdotool name: a, Return, space, End = C64 left arrow, F1, Home; shift+x)
 t:TEXT    type text        j:DIR:SEC  hold joystick (up down left right fire, up+left)
 f         fire             f:SEC      fire held SEC
 g:X,Y     move the cursor sprite to sprite position X,Y (reads VIC registers, corrects until there)
 p:X,Y     in surface/rotation input, after the first corner: set the rubber band end to screen point X,Y
           (by writing the program's variables) and fire; exact corners without steering
 enter     Return, repeated until the screen changes
 still     warp until the picture stops changing (menus, prompts)
 ready     editor: warp until it takes input again      flush[:DISK]  make VICE write the disk image
 pos       print the cursor sprite position        m:ADDR-ADDR  print memory (hex)
 mon:CMD   send a monitor command (';' separates)  warp:on / warp:off
 w:SEC     wait             s:NAME     screenshot of the C64 screen to shots/NAME.png
 sheet:OUT:N1,N2,..  put screenshots side by side, half size, into shots/OUT.png
 quit      Alt+Q (closes files on the disk)
"""
import os, sys, time, re, subprocess
W = os.environ.get('W', os.path.expanduser('~/work/giga-cad'))
os.environ['DISPLAY'] = ':' + os.environ.get('D', '158')
def x(*a): return subprocess.run(['xdotool'] + list(a), capture_output=True, text=True).stdout.strip()
def win():
    for _ in range(40):
        w = x('search', '--name', r'VICE \(C64SC\)').split()
        if w: return w[-1]
        time.sleep(0.5)
    sys.exit('no VICE window')
WIN = None
def focus():
    global WIN
    if WIN is None:
        WIN = win(); x('windowactivate', '--sync', WIN); x('windowfocus', WIN)
def tap(k, hold=0.12):
    focus(); x('keydown', k); time.sleep(hold); x('keyup', k); time.sleep(0.2)
KEYS = dict(up='KP_Divide', down='KP_Multiply', left='KP_Subtract', right='KP_Add', fire='KP_Enter')
def joy(d, sec):
    focus(); ks = [KEYS[p] for p in d.split('+')]
    for k in ks: x('keydown', k)
    time.sleep(sec)
    for k in ks: x('keyup', k)
    time.sleep(0.15)
def mon(cmd):
    seq = str(time.time())
    fd = os.open(W + '/mon.in', os.O_WRONLY | os.O_NONBLOCK)
    os.write(fd, (seq + ' ' + cmd + '\n').encode()); os.close(fd)
    for _ in range(6000):
        try:
            s = open(W + '/mon.out').read()
            if s.startswith(seq + '\n'): return s[len(seq) + 1:]
        except OSError: pass
        time.sleep(0.02)
    sys.exit('monitor timeout')
def mem(a, b):
    out = []
    for line in mon('bank cpu;m %04x %04x' % (a, b)).splitlines():
        m = re.search(r'>C:[0-9a-f]{4}  (.*)', line)
        if m:
            for tok in m.group(1).split('  '):
                if not re.fullmatch(r'\s*([0-9a-f]{2} ?){1,4}\s*', tok): break
                out += [int(t, 16) for t in tok.split()]
    return bytes(out[:b - a + 1])
def pos():
    v = mon('bank io;m d000 d015')
    b = []
    for line in v.splitlines():
        m = re.search(r'>C:[0-9a-f]{4}  (.*)', line)
        if m:
            for tok in m.group(1).split('  '):
                if not re.fullmatch(r'\s*([0-9a-f]{2} ?){1,4}\s*', tok): break
                b += [int(t, 16) for t in tok.split()]
    if len(b) < 17: time.sleep(0.3); return pos()
    return (b[0] + 256 * (b[16] & 1), b[1])
def goto(tx, ty):
    focus()
    for i in range(80):
        px, py = pos(); dx, dy = tx - px, ty - py
        if not dx and not dy: return (px, py)
        # one axis at a time; long holds accelerate, so approach in shrinking steps
        d, n = ('right' if dx > 0 else 'left', abs(dx)) if abs(dx) >= abs(dy) else ('down' if dy > 0 else 'up', abs(dy))
        sec = 1.2 if n > 120 else 0.6 if n > 50 else 0.25 if n > 16 else 0.08 if n > 5 else 0.025
        joy(d, sec)
    return pos()
# Rubber-band cursor of the compiled BASIC editor (cad.create, this release): its variables, found by search.
ZVAR, OVAR = 0x4654, 0x461c          # screen x and y (0..319, 0..199), 5-byte CBM floats
def cbm(v):
    if v == 0: return bytes(5)
    n = v.bit_length(); m = v << (32 - n)
    return bytes([128 + n]) + bytes([(m >> 24) & 0x7f, (m >> 16) & 255, (m >> 8) & 255, m & 255])
def point(sx, sy, fire=True):
    for a, v in ((ZVAR, sx), (OVAR, sy)):
        mon('bank ram;> %04x %s' % (a, cbm(v).hex(' ')))
    if fire: joy('fire', 0.3); time.sleep(0.8)
def ready(tries=12):
    """Editor only: warp in bursts until the icon box has its double frame (= the program takes input again)."""
    from PIL import Image
    focus()
    for i in range(tries):
        warp(True); time.sleep(2); warp(False); time.sleep(0.8); shot('_r')
        v = min(Image.open(W + '/shots/_r.png').convert('L').getpixel((x, 390)) for x in (63, 64))
        if v < 135: return
    print('not ready', v)
def warp(on):                        # through the monitor: a lost Alt+W would leave warp inverted
    mon('warp ' + ('on' if on else 'off')); time.sleep(0.2)
def still(limit=45):
    """Warp until the picture stops changing (menus and prompts; a blinking text cursor is tolerated)."""
    from PIL import Image, ImageChops
    focus(); warp(True); ok = 0; last = None; t = time.time()
    while ok < 3 and time.time() - t < limit:
        time.sleep(0.8); shot('_r'); im = Image.open(W + '/shots/_r.png').convert('L').crop((0, 24, 720, 544))
        n = 0 if last is None else sum(ImageChops.difference(im, last).histogram()[40:])
        ok = ok + 1 if last is not None and n < 700 else 0; last = im
    warp(False); time.sleep(0.6)
def enter():
    """Return, again if the prompt is still there (a Return is sometimes lost)."""
    from PIL import Image, ImageChops
    def grab(): shot('_e'); return Image.open(W + '/shots/_e.png').convert('L').crop((0, 24, 720, 544))
    for i in range(4):
        a = grab(); tap('Return', 0.25); time.sleep(2.5)
        if sum(ImageChops.difference(a, grab()).histogram()[40:]) > 1500: return
        print('Return lost, again')
def flush(disk=None):
    """Detach and attach drive 8 so that VICE writes the image file."""
    d = disk or W + '/disks/work.d64'
    mon('detach 8'); time.sleep(1); mon('attach "%s" 8' % d); time.sleep(1)
def shot(name):
    focus(); os.makedirs(W + '/shots', exist_ok=True)
    subprocess.run(['import', '-window', WIN, '-crop', '720x544+0+0', '+repage', '%s/shots/%s.png' % (W, name)])
for a in sys.argv[1:]:
    c, _, v = a.partition(':')
    if c == 'k': tap(v)
    elif c == 't':
        for ch in v:
            tap({' ': 'space', '.': 'period', '-': 'minus', '+': 'plus', ':': 'colon', ',': 'comma', '*': 'asterisk', '$': 'dollar', '=': 'equal'}.get(ch, ch), 0.09)
    elif c == 'j': d, s = v.split(':'); joy(d, float(s))
    elif c == 'f': joy('fire', float(v or 0.3))
    elif c == 'g': print('at', goto(*map(int, v.split(','))))
    elif c == 'p': point(*map(int, v.split(',')))
    elif c == 'pos': print('pos', pos())
    elif c == 'm': lo, hi = [int(t, 16) for t in v.split('-')]; print(mem(lo, hi).hex(' '))
    elif c == 'mon': print(mon(v))
    elif c == 'warp': warp(v != 'off')
    elif c == 'ready': ready()
    elif c == 'still': still()
    elif c == 'enter': enter()
    elif c == 'flush': flush(v or None)
    elif c == 'w': time.sleep(float(v))
    elif c == 's': shot(v)
    elif c == 'sheet':
        o, _, names = v.partition(':'); files = ['%s/shots/%s.png' % (W, n) for n in names.split(',')]
        subprocess.run(['montage'] + files + ['-tile', '%dx' % min(3, len(files)), '-geometry', '420x317+4+4', W + '/shots/%s.png' % o])
    elif c == 'quit': focus(); x('keydown', 'Alt_L', 'key', 'q', 'keyup', 'Alt_L'); time.sleep(4)
    else: sys.exit('unknown ' + a)
