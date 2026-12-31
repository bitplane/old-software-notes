# step builder for DR Draw in MAME. Screen pixels are those of the 768x272 snapshot.
# run(name, steps, dsk) : boot, run the steps, extract the data disk to runs/NAME/files
import os, subprocess, sys
W = os.path.expanduser('~/work/cpc-dr-draw')
SHOP = os.environ.get('SHOP', os.path.expanduser('~/oldcad-data'))
class S:
    def __init__(s): s.o = []; s.x, s.y = None, None; s.boot()
    def a(s, *l): s.o.extend(l)
    def boot(s):
        s.a('W 4','T |cpm','W 1','K Return','W 14','T b:','W 1','K Return','W 4','T a:draw','W 1','K Return','W 40','Q 8')
        s.x, s.y = 387, 132
    def go(s, x, y):
        for d, step, fine, neg, pos in ((x - s.x, 20, 2, '←', '→'), (y - s.y, 10, 1, '↑', '↓')):
            n = abs(d); k = pos if d > 0 else neg
            c, r = divmod(n, step)
            s.a(*['K ' + k] * c); s.a(*['K Shift+' + k] * (r // fine))
        s.x, s.y = x, y
    def pick(s, x=None, y=None, q=4):
        if x is not None: s.go(x, y)
        s.a('W 0.3', 'K Space', 'Q %s' % q)
    def done(s, q=4): s.a('K Return', 'Q %s' % q)
    def text(s, t, q=4): s.a('T ' + t, 'W 1', 'K Return', 'Q %s' % q)
    def snap(s, n): s.a('W 0.5', 'S ' + n)
    def w(s, t): s.a('W %s' % t)
def run(name, s, dsk='draw.dsk', extra=(), limit=900, out=True):
    T = W + '/runs/' + name; os.makedirs(T + '/snap', exist_ok=True)
    open(T + '/steps.txt', 'w').write('\n'.join(s.o) + '\n')
    subprocess.run(['cp', W + '/boot.dsk', T + '/a.dsk'], check=True)
    subprocess.run(['floptool', 'flopconvert', 'dsk', 'mfi', W + '/' + dsk, T + '/b.mfi'], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    env = ['env', 'W=' + T, 'SDL_VIDEODRIVER=dummy', 'SDL_AUDIODRIVER=dummy']
    cmd = [SHOP + '/tools/sandbox', W, '--'] + env + ['timeout', str(limit), '/usr/games/mame', 'cpc6128', '-rompath', W + '/roms',
        '-flop1', T + '/a.dsk', '-flop2', T + '/b.mfi', '-video', 'none', '-sound', 'none', '-nothrottle', '-skip_gameinfo',
        '-snapshot_directory', T + '/snap', '-cfg_directory', T + '/cfg', '-nvram_directory', T + '/nv',
        '-autoboot_script', W + '/tools/drive.lua', '-autoboot_delay', '0'] + list(extra)
    with open(T + '/mame.log', 'w') as f: rc = subprocess.run(cmd, stdout=f, stderr=subprocess.STDOUT).returncode
    tail = open(T + '/mame.log').read().strip().splitlines()[-1:]
    print(name, 'rc', rc, tail)
    if out:
        subprocess.run(['floptool', 'flopconvert', 'mfi', 'hfe', T + '/b.mfi', T + '/b.hfe'], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        subprocess.run(['python3', '-B', '-I', W + '/tools/unhfe.py', T + '/b.hfe', W + '/' + dsk, T + '/saved.dsk'], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        os.makedirs(T + '/files', exist_ok=True)
        subprocess.run(['python3', '-B', '-I', W + '/tools/cpcdsk.py', T + '/saved.dsk', 'get', T + '/files'], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        print(' '.join(sorted(f for f in os.listdir(T + '/files') if f.endswith(('.PIX', '.BAK')))))

XS = [104, 194, 292, 384, 466, 566, 658]
def m1(s, i, q=4): s.pick(XS[i], 41, q)
def m2(s, i, q=4): s.pick(XS[i], 53, q)
S.m1, S.m2 = m1, m2
def home(s):
    s.a(*['K ←']*36, *['K ↑']*25); s.a(*['K Shift+←']*3, *['K Shift+↑']*3, 'W 0.3'); s.x, s.y = 64, 37
S.home = home
def cre(s, name):
    s.home(); s.m1(0, 3); s.text(name, q=15); s.w(2); s.home()
def rec(s, name):
    s.home(); s.m1(1, 3); s.text(name, q=20); s.w(3); s.home()
S.cre, S.rec = cre, rec
def P(X, Y):
    return 74 + 2 * round((72.8 * X) / 2), round(100 + (9.25 - Y) * 34.2)
def at(s, X, Y, q=4): s.pick(*P(X, Y), q=q)
S.at = at
