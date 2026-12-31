# mk.py JOBFILE : each line "NAME|g.py args after a new plan". @W base wall, @R room of four walls.
# Saves as NAME.PL1 and stops the batch at the first drawing that does not save.
import shlex, subprocess, os, sys
W = os.environ['OC_WORK']
def g(a): subprocess.run(['timeout', '300', 'python3', '-I', W + '/scripts/g.py'] + shlex.split(a), check=True)
ESC = 'key Escape : key Escape : key Escape : '
NEW = ESC + 'key alt+f : type l : sleep 1.5 : type n : sleep 1 : ' + ESC + 'key alt+f : type n : sleep 2 : '
WALL = 'key alt+b : type ww : sleep .5 : '
ROOM = WALL + 'drag 128 120 656 120 : sleep .7 : drag 656 120 656 384 : sleep .7 : drag 656 384 128 384 : sleep .7 : drag 128 384 128 120 : sleep .7'
for line in open(sys.argv[1]):
    line = line.strip()
    if not line or line.startswith('#'): continue
    name, ops = line.split('|', 1)
    p = W + '/hd/C/3DHOME/' + name + '.PL1'
    if os.path.exists(p): print(name, 'exists, skipped'); continue
    ops = ops.replace('@W', WALL + 'drag 260 252 524 252 : sleep .7').replace('@R', ROOM)
    g(NEW + ops + ' : sleep 1.5 : key alt+f : sleep .7 : type a : sleep 1.2 : type ' + name + ' : key Return : sleep 2 : shot ' + name)
    ok = os.path.exists(p)
    print(name, os.path.getsize(p) if ok else 'MISSING', flush=True)
    if not ok: sys.exit(1)
