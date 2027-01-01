"""reopen.py NAME... - open NAME.net (title checked), show the thing the drawing is about, take the picture. Run in the box."""
import sys, os, json, time, subprocess, runpy
from PIL import Image, ImageChops
m = runpy.run_path(os.path.expanduser('~/work/epanet-2/scripts/make.py'))
c, k, xd, grab, W, SH = m['c'], m['k'], m['xd'], m['grab'], m['W'], m['SH']
D = {x['name']: x for x in json.load(open(W + '/list.json'))}
P = W + '/pics'; os.makedirs(P, exist_ok=True)
def dbl(x, y): xd('mousemove', x, y); time.sleep(.3); xd('click', '--repeat', '2', '--delay', '90', '1'); time.sleep(1.2)
def category(n):
    c(1000, 136, 1.0); c(950, 155 + 13 * n, 1.0)
for n in sys.argv[1:]:
    if os.path.exists(P + '/%s.png' % n): continue
    m['open_file']('C:\\d\\out\\%s.net' % n)
    if not m['check_title'](n + '.net'):
        c(511, 424, 2); m['open_file']('C:\\d\\out\\%s.net' % n)
        if not m['check_title'](n + '.net'): grab(SH + '/_fail.png'); sys.exit(1)
    s = D[n]['show']
    time.sleep(.5); grab(SH + '/_before.png')
    def changed(box):
        grab(SH + '/_after.png')
        a = Image.open(SH + '/_before.png').convert('RGB').crop(box); b = Image.open(SH + '/_after.png').convert('RGB').crop(box)
        return ImageChops.difference(a, b).getbbox() is not None
    if s and s[0] == 'node':
        x = int(453.5 + (s[1] - 5000) * .064167); y = int(417 - (s[2] - 5000) * .064167)
        if len(s) > 3: x += 20; y += 7
        dbl(x, y)
    elif s and s[0] == 'cat':
        category(s[1]); c(945, 155 + 13 * (s[2] if len(s) > 2 else 0)); c(994, 316, 1.2)
    elif s and s[0] == 'opt':
        category(10); c(945, 155 + 14 * s[1]); c(994, 316, 1.2)
    elif s and s[0] == 'summary': k('alt+p', 's', w=.8)
    elif s and s[0] == 'dims': k('alt+v', 'd', w=.8)
    time.sleep(.5); grab(P + '/%s.png' % n); print('shot', n, flush=True)
    # close whatever was opened
    if s and s[0] == 'node':
        if changed((800, 76, 850, 130)): c(1006, 86)
        else: print('NO EDITOR', n, flush=True)
    elif s:
        if s[0] == 'opt' or n == 'label-anchored': c(1006, 86)
        elif changed((230, 120, 640, 560)): k('alt+F4', w=.8)
        else: print('NO DIALOG', n, flush=True)
