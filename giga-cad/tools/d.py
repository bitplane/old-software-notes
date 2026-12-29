#!/usr/bin/env python3
"""d.py CMD... - g.py plus: restore[:DISK] (VICE snapshot of the empty main menu), kb:TEXT (VICE keyboard buffer;
\\x0d = Return, \\x5f = C64 left arrow), key:K (editor command: empty the key buffer, hold the real key), go:X (main-menu / editor bar word at sprite x), wp:SEC (warp SEC), all
other commands as in g.py. g:, kb:, f in order. Run inside tools/box from the work folder."""
import os, sys, time
here = os.path.dirname(os.path.abspath(__file__))
src = open(here + '/g.py').read().split('for a in sys.argv[1:]:')
exec(src[0]); loop = 'for a in ARGS:' + src[1]
def restore(arg=''):
    snap, _, disk = arg.partition(',')
    d = disk or W + '/disks/work.d64'
    if not d.startswith('/'): d = W + '/' + d
    mon('detach 8'); mon('undump "%s/snap/%s.vsf"' % (W, snap or 'main')); mon('attach "%s" 8' % d); warp(False); time.sleep(1)
def one(a):
    c, _, v = a.partition(':')
    if c == 'restore': restore(v)
    elif c == 'kb': print(mon('keybuf ' + v).strip()[:60]); time.sleep(0.6)
    elif c == 'dump': mon('dump "%s/snap/%s.vsf"' % (W, v))
    elif c == 'key': mon('bank ram;> 00c6 00;bank cpu'); tap(v, 0.5); time.sleep(0.4)
    elif c == 'ky': mon('bank ram;> 00c6 00;bank cpu'); mon('keybuf ' + v); time.sleep(0.6)
    elif c == 'go': goto(int(v), 51); joy('fire', 0.3); time.sleep(0.5)
    elif c == 'wp': warp(True); time.sleep(float(v)); warp(False); time.sleep(0.7)
    else:
        exec(loop, dict(globals(), ARGS=[a]))
for a in sys.argv[1:]: one(a)
