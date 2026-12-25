#!/usr/bin/python3 -I
"""film.py PLAN [STEP...] - do the named steps of a plan (all without names), by mouse and keys at the speed of a hand (FAST=1: quickly). Runs on the emulator machine.
A step starts with "// name". Its lines: "t words" type and Return; "c x,y" click at a place in feet; "e x,y" type EPT, then click there; "p x,y" click on the screen;
"r x,y" right click there; "k key"; "w s"; "in TITLE|x,y" click in a window; "set TITLE|x,y|text" fill in a field; "shot NAME"; "look x,y" move only. A box from the program stops it."""
import os, sys, time, math, re, subprocess as S
os.environ['DISPLAY'] = ':501'; D = os.path.expanduser('~/tmp/fastcad-32-learn'); os.chdir(D); os.environ['PATH'] = D + '/tools:' + os.environ['PATH']; FAST = bool(os.environ.get('FAST'))
X0, Y0, PX = 206.0, 751.3, 7.864
def sh(*a): return S.run(a, stdout=S.PIPE, stderr=S.STDOUT, text=True).stdout
def x(*a): return sh('xdotool', *map(str, a))
def pt(s): a, b = map(float, s.split(',')); return round(X0 + PX*a), round(Y0 - PX*b)
def go(X, Y):
    if FAST: x('mousemove', X-3, Y-2); time.sleep(.05); x('mousemove', X, Y); time.sleep(.12); return
    v = dict(l.split('=') for l in x('getmouselocation', '--shell').split()); a, b = int(v['X']), int(v['Y']); T = .22 + math.hypot(X-a, Y-b)/1200; n = max(2, int(T/.02))
    for i in range(1, n+1): f = i/n; f = f*f*(3-2*f); x('mousemove', round(a+(X-a)*f), round(b+(Y-b)*f)); time.sleep(.016)
    time.sleep(.1)
def wins(): return [l for l in sh('xwininfo', '-root', '-tree').splitlines() if '("fcw32.exe"' in l and 'Default IME' not in l and 'has no name' not in l]
def corner(title):
    for i in range(30):
        for l in wins():
            if f'"{title}' in l and 'IsViewable' in sh('xwininfo', '-id', l.split()[0]): return tuple(map(int, re.search(r'\+(-?\d+)\+(-?\d+)$', l).groups()))
        time.sleep(.1)
    stop('no window ' + title)
def stop(why): sh('import', '-window', 'root', 'PNG8:shots/fstop.png'); print('STOPPED:', why, flush=True); sys.exit(1)
def bad():
    for l in wins():
        if re.search(r'"(Warning|Error|Program Error|Verifying)', l) and 'IsViewable' in sh('xwininfo', '-id', l.split()[0]): stop(l.strip()[:80])
def click(b=1): x('click', b); time.sleep(.18 if FAST else .28)
def ty(s): x('type', '--delay', 14 if FAST else 85, '--', s)
steps = {}; n = None
for l in open(sys.argv[1]):
    l = l.rstrip('\n')
    if l.startswith('// '): n = l[3:]; steps[n] = []
    elif l and n: steps[n].append(l)
t0 = time.time(); marks = open(os.environ.get('MARKS', 'marks.txt'), 'a')
if not sh('mine').strip(): stop('the program is not running')
for n in sys.argv[2:] or steps:
    ts = time.time(); marks.write(f'{ts:.2f} // {n}\n')
    for l in steps[n]:
        c, _, r = l.partition(' '); marks.write(f'{time.time():.2f} {l}\n'); marks.flush()
        if c == 'c': go(*pt(r)); click()
        elif c == 'e': ty('EPT'); x('key', 'Return'); time.sleep(.15); go(*pt(r)); click()
        elif c == 'r': go(*pt(r)); click(3)
        elif c == 'view': X0, Y0, PX = map(float, r.split())
        elif c == 'look': go(*pt(r))
        elif c == 'p': go(*map(int, r.split(','))); click()
        elif c == 't': ty(r); time.sleep(.05 if FAST else .12); x('key', 'Return'); time.sleep(.22 if FAST else .28)
        elif c == 'load':
            for v in ('LOADM', 'C:\\FCWORK\\' + r + '.FCW'):
                ty(v); x('key', 'Return'); time.sleep(.8)
                if any('"FastCAD"' in l for l in wins()): x('key', 'n'); time.sleep(.8)
            if not any(r + '.FCW' in l for l in wins()): stop('not loaded')
        elif c == 'k': x('key', r); time.sleep(.2)
        elif c == 'w': time.sleep(float(r))
        elif c == 'in': T, q = r.split('|'); g = corner(T); q = q.split(','); go(g[0]+int(q[0]), g[1]+int(q[1])); click()
        elif c == 'set': T, q, v = r.split('|'); g = corner(T); q = q.split(','); go(g[0]+int(q[0]), g[1]+int(q[1])); click(); x('key', 'Home', 'shift+End'); time.sleep(.1); ty(v); time.sleep(.15)
        elif c == 'shot': time.sleep(.3); sh('import', '-window', 'root', f'PNG8:shots/{r}.png')
        else: stop('what is ' + l)
        bad()
    print(f'{ts-t0:7.1f} {time.time()-ts:6.1f} s  {n}', flush=True)
print(f'{time.time()-t0:7.1f}  all')
