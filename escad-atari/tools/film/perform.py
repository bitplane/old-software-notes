#!/usr/bin/env python3
"""perform.py [--fast] [--from ID] [--to ID] - draws the key in ESCAD, one scene per narration line (see script.txt).
The hand starts each line at the frame written to run/cues.json, and never goes on to the next one before the voice
is done. Stretches in run/cuts.json are waits that the edit takes out; they don't count as film time.
Zero of the drawing lies on pixel X0,Y0; one millimetre is 6 pixels."""
import sys, json, wave; sys.path.insert(0, sys.path[0])
from hand import *
X0, Y0 = 89, 170
h = Hand()
FAST = '--fast' in sys.argv
def arg(n, d=None): return sys.argv[sys.argv.index(n) + 1] if n in sys.argv else d
cues, cuts = [], []
GAP = .55
def film(): return h.frame() - sum(b - a for a, b in cuts)
def voice(i):
    try:
        with wave.open('%s/voice/%s.wav' % (W, i)) as f: return f.getnframes() / f.getframerate()
    except OSError: return 0
def cue(i, gap=GAP):
    if cues:
        last = cues[-1]; need = last['film'] + round((voice(last['id']) + last['gap']) * FPS)
        if not FAST:
            while film() < need: h.frames(max(1, min(30, need - film())))
    cues.append({'id': i, 'frame': h.frame(), 'film': film(), 'gap': gap}); print(i, cues[-1]['frame'], flush=True)
    json.dump({'cues': cues, 'cuts': cuts}, open(W + '/run/cues%s.json' % TAG, 'w'))
def at(s):
    """wait until s seconds into the current line"""
    if FAST: h.wait(.2); return
    need = cues[-1]['film'] + round(s * FPS)
    while film() < need: h.frames(max(1, min(30, need - film())))
def nag():
    """is the box 'Nicht registrierte Version' on the screen? (two long lines close together)"""
    import numpy as np
    from PIL import ImageGrab
    a = np.asarray(ImageGrab.grab(bbox=(0, 45, 640, 400), xdisplay=DISP).convert('L')) < 128
    c = np.cumsum(np.pad(a, ((0, 0), (1, 0))), axis=1); full = (c[:, 270:] - c[:, :-270]) == 270
    return any((full[r] & (full[r + 2] | full[r + 3])).any() for r in range(len(a) - 3))
def skip(lead=1.0, cut=True):
    """after a command: lets the program finish; if it makes us wait, the wait stays out of the film"""
    h.wait(lead); a = h.frame()
    while nag(): h.frames(12)
    if h.frame() - a > 20:
        h.frames(30)
        if cut: cuts.append((a, h.frame() - 12))
def P(x, y): return X0 + 6 * x, Y0 - 6 * y
def pt(x, y, w=.35): h.click(*P(x, y)); h.wait(w)
def menu(title, y, dx=0, look=.5):
    x = {'ESCAD': 87, 'ELEMENTE': 175, 'CHANGE': 263, 'SCR': 359}[title]
    h.move(x, 9); h.wait(.45); h.move(x + dx, y); h.wait(look); h.press(); h.wait(.3)
def value(t, look=.5): h.key('Escape'); h.type(t, .12); h.wait(look); h.key('Return')
def cmd(s, look=.5): h.key(';'); h.wait(.9); h.type(s, .1); h.wait(look); h.key('Return')
TAG = arg('--tag', '')
S = {}
def scene(f): S[f.__name__.lstrip('s')] = f; return f
exec(open(W + '/tools/scenes.py').read())
if __name__ == '__main__':
    ids = list(S); a, b = arg('--from', ids[0]), arg('--to', ids[-1])
    h.rec()
    for i in ids[ids.index(a):ids.index(b) + 1]:
        cue(i); S[i]()
        if FAST or '--shots' in sys.argv: h.shot("p" + i)
    cue('end'); h.wait(1.5); h.stoprec()
