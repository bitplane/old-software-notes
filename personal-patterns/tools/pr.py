#!/usr/bin/env python3
"""pr.py NAME [X Y]   press Print at X Y (if given), answer the Print to File box with C:\\PS\\NAME.ps,
render the pages to e2/r/NAME-*.png and a contact sheet e2/NAME.png."""
import os, sys, time, subprocess, glob
W = os.path.expanduser('~/work/personal-patterns')
sys.path.insert(0, W + '/scripts')
import pp

def win(title):
    return pp.xdo('search', '--onlyvisible', '--name', title).split()

name = sys.argv[1]
if len(sys.argv) > 3:
    pp.click(int(sys.argv[2]), int(sys.argv[3]))
for _ in range(40):
    w = win('^Print to File$')
    if w:
        break
    time.sleep(0.5)
else:
    pp.shot('e2-pr-fail'); sys.exit('no Print to File box')
time.sleep(0.5)
pp.xdo('windowactivate', '--sync', w[0]); time.sleep(0.5)
pp.xdo('key', 'ctrl+a'); pp.xdo('type', '--delay', 40, 'C:\\PS\\%s.ps' % name); time.sleep(0.3)
pp.xdo('key', 'Return')
ps = f'{W}/wine/drive_c/PS/{name}.ps'
for _ in range(60):
    time.sleep(1)
    if os.path.exists(ps) and open(ps, 'rb').read().rstrip().endswith(b'%%EOF'):
        break
else:
    pp.shot('e2-pr-fail'); sys.exit('no complete file')
for f in glob.glob(f'{W}/e2/r/{name}-*.png'):
    os.remove(f)
subprocess.run(['gs', '-q', '-dSAFER', '-dBATCH', '-dNOPAUSE', '-sDEVICE=png16m', '-r30',
                '-o', f'{W}/e2/r/{name}-%02d.png', ps], check=True)
pages = sorted(glob.glob(f'{W}/e2/r/{name}-*.png'))
subprocess.run(['montage', '-label', '', *pages, '-tile', '4x', '-geometry', '+4+4', '-background', '#404040', f'{W}/e2/{name}.png'], check=True)
print(name, len(pages), 'pages', os.path.getsize(ps), 'bytes')
