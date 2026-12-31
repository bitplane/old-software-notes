# prt.py : Outp Pntr of some drawings with MAME's plain printer attached; the bytes go to out/NAME.prn
import sys, os, shutil; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from draw import *
from disk import disk
for i, name in enumerate(['line-base', 'mixed', 'layout-landscape', 'text-simplex-big', 'bar-fill-diagonal-grid']):
    ext = 'pix'; cp = 'p%d' % i
    os.makedirs(W + '/rein/p', exist_ok=True); shutil.copy(W + '/out/%s.pix' % name, W + '/rein/p/P%d.PIX' % i)
    disk('prt.dsk', [W + '/rein/p/P%d.PIX' % i])
    s = S(); s.home(); s.m1(5, 4); s.m2(0, q=5); s.a('T ' + cp, 'W 2', 'K Return', 'W 30', 'Q 30', 'W 60', 'Q 30')
    os.makedirs(W + '/runs/prt', exist_ok=True)
    run('prt', s, dsk='prt.dsk', extra=['-centronics', 'printer', '-prin', W + '/runs/prt/%s.prn' % cp], out=False)
    shutil.copy(W + '/runs/prt/%s.prn' % cp, W + '/out/%s.prn' % name)
