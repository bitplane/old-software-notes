#!/usr/bin/python3 -I
# hand.py PLAN [PICTURES] - do a plan at the speed of a hand and say how long each step took (runs on the emulator machine)
# "// text" names a step; "c x,y" clicks at a place on the screen, "r x,y" with the right button; "m x,y" only moves there; "i TITLE:x,y" clicks inside a window; "g x,y" drags from the last place to x,y;
# "M x,y" clicks at a place in the drawing, in mm at 1 to SCALE (first line "scale N"); "P x,y" types it into the coordinate fields; "t text" types; "f text" replaces what a field holds; "k key"; "w seconds"
import os, sys, re, time, math, subprocess as S
os.environ['DISPLAY'] = ':551'; D = os.path.expanduser('~/tmp/turbocad-4-learn'); os.chdir(D)
def x(*a): return S.run(['xdotool', *map(str, a)], stdout=S.PIPE, text=True).stdout
def go(X, Y):
    v = dict(l.split('=') for l in x('getmouselocation', '--shell').split()); a, b = int(v['X']), int(v['Y']); d = math.hypot(X-a, Y-b); T = .25 + d/1100; n = max(2, int(T/.02))
    for i in range(1, n+1): f = i/n; f = f*f*(3-2*f); x('mousemove', round(a+(X-a)*f), round(b+(Y-b)*f)); time.sleep(.02)
    time.sleep(.12)
def win(t):
    for _ in range(60):
        for l in S.run(['xwininfo', '-root', '-tree'], stdout=S.PIPE, text=True).stdout.splitlines():
            if f'"{t}' in l and 'Default IME' not in l:
                m = re.search(r'([+]-?\d+)([+]-?\d+)$', l); return int(m[1]), int(m[2])
        time.sleep(.25)
    sys.exit('no window '+t)
def shot(n): S.run(['import', '-window', 'root', '+dither', '-colors', '64', f'PNG8:shots/{n}.png'])
def pair(r): return tuple(float(v) for v in r.split(','))
t0 = time.time(); step = None; ts = t0; k = 0; scale = 1; out = sys.argv[2] if len(sys.argv) > 2 else ''
def end():
    global k
    if step: print(f'{ts-t0:6.1f}  {time.time()-ts:5.1f} s  {step}', flush=True)
    if step and out: k += 1; shot(f'{out}{k:02d}')
for l in open(sys.argv[1]):
    l = l.rstrip('\n')
    if not l: continue
    if l.startswith('//'): end(); step = l[3:]; ts = time.time(); time.sleep(.5); continue
    c, _, r = l.partition(' ')
    if c == 'scale': scale = float(r)
    elif c in 'crM':
        a, b = pair(r)
        if c == 'M': a, b = 233.6+89.5*a/25.4/scale, 859.4-89.5*b/25.4/scale
        go(round(a), round(b)); x('click', 3 if c == 'r' else 1); time.sleep(.35)
    elif c == 'm': go(*map(int, pair(r)))
    elif c == 'i': t, _, p = r.rpartition(':'); w = win(t); a, b = pair(p); go(round(w[0]+a), round(w[1]+b)); x('click', 1); time.sleep(.35)
    elif c == 'g': x('mousedown', 1); time.sleep(.15); go(*map(int, pair(r))); x('mouseup', 1); time.sleep(.35)
    elif c == 'P':
        go(1010, 926); x('click', '--repeat', 2, '--delay', 80, 1); time.sleep(.2)
        for i, v in enumerate(r.split(',')): x('key', 'Home', 'shift+End'); x('type', '--delay', 110, '--', v); time.sleep(.15); x('key', 'Return' if i else 'Tab'); time.sleep(.25)
    elif c == 't': x('type', '--delay', 110, '--', r); time.sleep(.2)
    elif c == 'f': x('key', 'Home', 'shift+End'); time.sleep(.2); x('type', '--delay', 110, '--', r); time.sleep(.2)
    elif c == 'k': x('key', r); time.sleep(.3)
    elif c == 'w': time.sleep(float(r))
    else: sys.exit('what is '+l)
end(); print(f'{time.time()-t0:6.1f}  in all')
