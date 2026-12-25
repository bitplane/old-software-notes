#!/usr/bin/python3 -I
"""film.py PLAN [STEP...] - do the named steps of a plan (all without names), by mouse and keys at the speed of a hand (FAST=1: quickly). Runs on the emulator machine.
A step starts with "// name". Lines: "M x,y" click at a place in the drawing, in inches; "R x,y" right click there; "L x,y" only go there; "D x,y x,y" drag; "P x,y" type it into the X and Y fields;
"c x,y" click on the screen; "r x,y" right click; "m x,y" go; "menu A B C" menu at x A, entry at y B, entry of its submenu at height C; "i TITLE|x,y" click in a window; "set TITLE|x,y|text" fill in a field of it;
"e x|text" fill in the tool's field at x in the bottom row; "f text" replace; "t text" type; "k key"; "w s"; "view x0 y0 px" where 0,0 is and dots to an inch; "shot NAME". The program's own box stops it."""
import os, sys, time, math, re, subprocess as S
PLAN = os.path.abspath(sys.argv[1])
os.environ['DISPLAY'] = ':551'; D = os.path.expanduser('~/tmp/turbocad-4-learn'); os.chdir(D); os.environ['PATH'] = D + '/tools:' + os.environ['PATH']; FAST = bool(os.environ.get('FAST'))
X0, Y0, PX = 147.5, 859.4, 89.5/12
def sh(*a): return S.run(a, stdout=S.PIPE, stderr=S.STDOUT, text=True).stdout
def x(*a): return sh('xdotool', *map(str, a))
def pt(s): a, b = map(float, s.split(',')); return round(X0 + PX*a), round(Y0 - PX*b)
def xy(s): return tuple(int(float(v)) for v in s.split(','))
def go(X, Y):
    if FAST: x('mousemove', X-3, Y-2); time.sleep(.05); x('mousemove', X, Y); time.sleep(.12); return
    v = dict(l.split('=') for l in x('getmouselocation', '--shell').split()); a, b = int(v['X']), int(v['Y']); T = .22 + math.hypot(X-a, Y-b)/1200; n = max(2, int(T/.02))
    for i in range(1, n+1): f = i/n; f = f*f*(3-2*f); x('mousemove', round(a+(X-a)*f), round(b+(Y-b)*f)); time.sleep(.016)
    time.sleep(.1)
def wins(): return [l for l in sh('xwininfo', '-root', '-tree').splitlines() if '("tcw40.exe"' in l and 'Default IME' not in l and 'has no name' not in l and ' 8x26' not in l]
def corner(title):
    for i in range(40):
        for l in wins():
            if f'"{title}' in l and 'IsViewable' in sh('xwininfo', '-id', l.split()[0]): return tuple(map(int, re.search(r'\+(-?\d+)\+(-?\d+)$', l).groups()))
        time.sleep(.1)
    stop('no window ' + title)
def stop(why): sh('import', '-window', 'root', 'PNG8:shots/fstop.png'); print('STOPPED:', why, flush=True); sys.exit(1)
def bad():
    for l in wins():
        if '"TurboCAD v4"' in l and '1280x938' not in l and 'IsViewable' in sh('xwininfo', '-id', l.split()[0]): stop('a box: ' + l.strip()[:90])
def click(b=1): x('click', b); time.sleep(.2 if FAST else .32)
def ty(s): x('type', '--delay', 25 if FAST else 95, '--', s)
def fill(s): x('key', 'Home', 'shift+End'); time.sleep(.1); ty(s); time.sleep(.12)
steps = {}; n = None
for l in open(PLAN):
    l = l.rstrip('\n')
    if l.startswith('// '): n = l[3:]; steps[n] = []
    elif l and n and l[0] != '#': steps[n].append(l)
t0 = time.time(); marks = open(os.environ.get('MARKS', 'marks.txt'), 'a')
if not sh('mine').strip(): stop('the program is not running')
for n in sys.argv[2:] or steps:
    ts = time.time(); marks.write(f'{ts:.2f} // {n}\n')
    for l in steps[n]:
        c, _, r = l.partition(' '); marks.write(f'{time.time():.2f} {l}\n'); marks.flush()
        if c == 'M': go(*pt(r)); click()
        elif c == 'S': go(*pt(r)); x('keydown', 'shift'); x('click', 1); x('keyup', 'shift'); time.sleep(.3)
        elif c == 'R': go(*pt(r)); click(3)
        elif c == 'L': go(*pt(r))
        elif c == 'D': a, b = r.split(); go(*pt(a)); x('mousedown', 1); time.sleep(.2); go(*pt(b)); time.sleep(.15); x('mouseup', 1); time.sleep(.35)
        elif c == 'P':
            go(1010, 926); x('click', '--repeat', 2, '--delay', 80, 1); time.sleep(.15); a, b = r.split(','); fill(a); x('key', 'Tab'); time.sleep(.15); fill(b); x('key', 'Return'); time.sleep(.35)
        elif c == 'c': go(*xy(r)); click()
        elif c == 'r': go(*xy(r)); click(3)
        elif c == 'm': go(*xy(r))
        elif c == 'menu':
            v = list(map(int, r.split())); go(v[0], 11); click(); go(v[0], v[1]); click()
            if len(v) > 2: go(v[3] if len(v) > 3 else v[0]+110, v[1]); go(v[3] if len(v) > 3 else v[0]+126, v[2]); click()
            time.sleep(.15)
        elif c == 'e': a, s = r.split('|'); go(int(a), 899); click(); fill(s); x('key', 'Tab'); time.sleep(.2)
        elif c == 'view': X0, Y0, PX = map(float, r.split())
        elif c == 'i': T, q = r.split('|'); g = corner(T); q = xy(q); go(g[0]+q[0], g[1]+q[1]); click()
        elif c == 'set': T, q, v = r.split('|'); g = corner(T); q = xy(q); go(g[0]+q[0], g[1]+q[1]); click(); fill(v)
        elif c == 'f': fill(r)
        elif c == 't': ty(r); time.sleep(.15)
        elif c == 'k': x('key', *r.split()); time.sleep(.25)
        elif c == 'w': time.sleep(float(r))
        elif c == 'shot': time.sleep(.3); sh('import', '-window', 'root', '+dither', '-colors', '200', f'PNG8:shots/{r}.png')
        else: stop('what is ' + l)
        bad()
    print(f'{ts-t0:7.1f} {time.time()-ts:6.1f} s  {n}', flush=True)
print(f'{time.time()-t0:7.1f}  all')
