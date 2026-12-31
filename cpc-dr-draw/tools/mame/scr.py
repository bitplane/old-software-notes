# scr.py NAME... : fresh machine, Outp Scr1 of the saved drawing (no menus, no selection mark) -> out/pictures/NAME-output.png
# and reopen of the 96-line file on a disk without the fonts
import sys, os, shutil, glob, subprocess; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from draw import *
from disk import disk
os.makedirs(W + '/rein/s', exist_ok=True)
for i, name in enumerate(sys.argv[1:]):
    cp = 'm%d' % i; shutil.copy(W + '/out/%s.pix' % name, W + '/rein/s/M%d.PIX' % i)
    disk('scr.dsk', [W + '/rein/s/M%d.PIX' % i])
    s = S(); s.home(); s.m1(5, 4); s.m2(2, q=5); s.a('T ' + cp, 'W 2', 'K Return', 'W 30', 'Q 20'); s.snap(name)
    run('scr-' + name, s, dsk='scr.dsk', out=False)
    shutil.copy(W + '/runs/scr-%s/snap/%s.png' % (name, name), W + '/out/pictures/%s-output.png' % name)
keep = [f for f in sorted(glob.glob(W + '/base/*')) if not os.path.basename(f).startswith(('FONT', 'DRMSG80'))]
shutil.copy(W + '/out/many-96-lines.pix', W + '/rein/s/FULL.PIX')
subprocess.run(['python3', '-B', '-I', W + '/tools/put.py', W + '/draw.dsk', W + '/re.dsk'] + keep + [W + '/rein/s/FULL.PIX'], check=True)
s = S(); s.home(); s.m1(1, 3); s.a('T full', 'W 4', 'K Return', 'W 400', 'Q 40', 'W 30', 'Q 20'); s.snap('many-96-lines')
run('re-many-96-lines', s, dsk='re.dsk', out=False, limit=1500)
shutil.copy(W + '/runs/re-many-96-lines/snap/many-96-lines.png', W + '/out/pictures/many-96-lines.png')
