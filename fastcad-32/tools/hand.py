#!/usr/bin/python3 -I
# hand.py PLAN [PICTURES] - do a plan at the speed of a hand and say how long each step took (runs on the emulator machine)
# lines: "// text" names a step; "c x,y" clicks at a place in the drawing (98.3 dots to a unit, as in the empty base); "e x,y" types EPT (end point of) and clicks there; "p x,y" clicks at a place on the screen; "t words" types and presses Return; "r" right click; "k key"; "w seconds"
import os, sys, time, math, subprocess as S
os.environ['DISPLAY'] = ':501'; D = os.path.expanduser('~/tmp/fastcad-32-learn'); os.chdir(D); os.environ['PATH'] = D + '/tools:' + os.environ['PATH']
def x(*a): return S.run(['xdotool', *map(str, a)], stdout=S.PIPE, text=True).stdout
def go(X, Y):
    v = dict(l.split('=') for l in x('getmouselocation', '--shell').split()); a, b = int(v['X']), int(v['Y']); d = math.hypot(X-a, Y-b); T = .25 + d/1100; n = max(2, int(T/.02)); a0 = []
    for i in range(1, n+1): f = i/n; f = f*f*(3-2*f); x('mousemove', round(a+(X-a)*f), round(b+(Y-b)*f)); time.sleep(.02)
    time.sleep(.12)
def shot(n): S.run(['import', '-window', 'root', '-crop', '1240x862+20+46', '+repage', '+dither', '-colors', '64', f'PNG8:shots/{n}.png'])
t0 = time.time(); step = None; ts = t0; k = 0; out = sys.argv[2] if len(sys.argv) > 2 else ''
def end():
    global k
    if step: print(f'{ts-t0:6.1f}  {time.time()-ts:5.1f} s  {step}', flush=True)
    if step and out: k += 1; shot(f'{out}{k:02d}')
for l in open(sys.argv[1]):
    l = l.rstrip('\n')
    if not l: continue
    if l.startswith('//'): end(); step = l[3:]; ts = time.time(); time.sleep(.5); continue
    c, _, r = l.partition(' ')
    if c == 'c': a, b = map(float, r.split(',')); go(round(191.7+98.3*a), round(858.6-98.3*b)); x('click', 1); time.sleep(.3)
    elif c == 'e': a, b = map(float, r.split(',')); x('type', '--delay', 110, 'EPT'); x('key', 'Return'); time.sleep(.2); go(round(191.7+98.3*a), round(858.6-98.3*b)); x('click', 1); time.sleep(.3)
    elif c == 'p': go(*map(int, r.split(','))); x('click', 1); time.sleep(.35)
    elif c == 't': x('type', '--delay', 110, '--', r); time.sleep(.15); x('key', 'Return'); time.sleep(.3)
    elif c == 'r': x('click', 3); time.sleep(.3)
    elif c == 'k': x('key', r); time.sleep(.25)
    elif c == 'w': time.sleep(float(r))
end(); print(f'{time.time()-t0:6.1f}  in all')
