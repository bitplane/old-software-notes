# reopen.py LIST : LIST has "name path.PIX" lines. One fresh machine per file, on a disk that holds only that drawing:
# boot, Rec it, picture (runs/re-NAME/snap/NAME.png). Log one line per file.
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dr import *
from disk import disk
for ln in open(sys.argv[1]):
    name, path = ln.split()
    cp = os.path.basename(path)[:-4].lower()
    disk('re.dsk', [path])
    s = S(); s.home(); s.m1(1, 3); s.a('T ' + cp, 'W 4'); s.snap('typed'); s.a('K Return', 'W %d' % (300 if os.path.getsize(path) > 4000 else 30), 'Q 25', 'W 20', 'Q 15'); s.snap(name)
    run('re-' + name, s, dsk='re.dsk', out=False)
    sys.stdout.flush()
