#!/usr/bin/env python3
"""drive.py make NAME... | drive.py open NAME...   (run inside the box)
make: fresh disc without PATTERN, one b-em session per drawing, printouts on, emulator closed normally.
open: fresh b-em per file, Edit Pattern on the saved file under its own name, a picture of each piece."""
import os, sys, subprocess, time, shutil, glob, signal
from PIL import Image, ImageChops
S = os.path.dirname(os.path.abspath(__file__)); W = os.environ['HOME']+'/tmp/oc-data-knitwear-designer-bbc'; sys.path.insert(0, S); S = W+'/scripts'     # helper scripts (start.sh, ssd.py) from ../
from spec import D
os.environ['DISPLAY'] = ':441'
def sh(*a, **k): return subprocess.run(a, check=False, capture_output=True, **k).stdout
def py(*a): return sh('python3', '-B', '-I', *a)
T0 = time.time()
def log(*a):
    with open(W+'/drive.log', 'a') as f: f.write('%6.1f ' % (time.time()-T0) + ' '.join(map(str, a)) + '\n')
def grab():
    b = sh('import', '-window', 'root', '-crop', '700x600+160+82', '-depth', '8', 'rgb:-')
    return Image.frombytes('RGB', (700, 600), b[:700*600*3])
def stable(secs=1.5, limit=240, first=0.6):
    """full speed (PageUp held) while we only wait; returns when the screen has stopped changing"""
    sh('xdotool', 'keydown', 'Prior')
    try:
        time.sleep(first); a = grab(); since = time.time(); start = since
        while time.time() - start < limit:
            time.sleep(0.4); b = grab(); bb = ImageChops.difference(a, b).crop((0, 40, 700, 600)).getbbox()
            if bb and (bb[2]-bb[0])*(bb[3]-bb[1]) > 1500: since = time.time()
            a = b
            if time.time() - since >= secs: break
        else: raise SystemExit('screen never settled')
    finally:
        sh('xdotool', 'keyup', 'Prior'); time.sleep(0.3)
    log('stable after', round(time.time()-start, 1)); grab().save(W+'/shots/_last.png')
    return grab()
def changed(a, b):
    d = ImageChops.difference(a, b).crop((0, 40, 700, 600)).convert('L'); return sum(d.histogram()[1:])
def key(k, after=0.15, hold=0.09):
    sh('xdotool', 'keydown', '--', k); time.sleep(hold); sh('xdotool', 'keyup', '--', k); time.sleep(after)
def typ(t): sh('xdotool', 'type', '--delay', '140', '--', t); time.sleep(0.3)
def line(t): typ(t); key('Return', 0.6)
def start(disc, prn):
    subprocess.run(['bash', S+'/start.sh', 'nova33k', '5', disc, '-printfilebin', prn], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
def alive(pid):
    try: return open('/proc/%d/stat' % pid).read().rsplit(')', 1)[1].split()[0] != 'Z'
    except OSError: return False
def close():
    pid = int(open(W+'/bem.pid').read())
    sh('xdotool', 'key', 'alt+F4')
    for i in range(30):
        time.sleep(0.3)
        if not alive(pid): return
    print('had to kill b-em', pid); os.kill(pid, 15); time.sleep(1)
def boot(style):
    time.sleep(1); line('*EXEC !BOOT'); stable(2)
    typ('y'); stable(1.5); typ('y'); stable(1.5)
    for i in range(style): key('Down', 0.6)
    key('Return', 0.3); stable(1.5)
def printed():
    """at Printout? Y/N : say yes, wait for Press <SPACE>, press it, wait for what follows"""
    typ('y'); a = stable(1.8)
    for i in range(3):
        key('space', 0.3); b = stable(1.5)
        if changed(a, b) > 2000: return b
    raise SystemExit('SPACE did nothing')
def tension(d):
    typ(d['unit']); time.sleep(0.6); line(str(d['sts'])); line(str(d['rows'])); typ('y'); stable(2)
def gen(name, d):
    boot(d['style']); tension(d)
    for f in ('chest', 'rib', 'arm'): line(str(d[f]))
    line(str(d['neck'])); stable(2)
    printed()
    if d.get('abandon'):
        sh('xdotool', 'keydown', 'Control_L'); key('F12', 0.3, 0.3); sh('xdotool', 'keyup', 'Control_L'); stable(2); return
    for c in d['keys']: typ(c); time.sleep(0.25)
    time.sleep(0.5); grab().save(W+'/shots/%s_neck.png' % name); key('Return'); stable(2)
    printed()
    line(str(d['wrist'])); stable(2)
    printed()
ARROW = {'L': 'Left', 'R': 'Right', 'U': 'Up', 'd': 'Down'}
def moves(m):
    for t in m.split():
        for i in range(int(t[1:])): key(ARROW[t[0]], 0.16)
def edit(ops):
    for o in ops:
        if o == 'nx': typ('n'); time.sleep(0.6)
        elif o == 'ins': typ('i'); time.sleep(0.6)
        elif o == 'del': typ('d'); time.sleep(0.6)
        elif o == 'view': typ('@'); time.sleep(1.5)
        elif o == 'shot': grab().save(W+'/shots/view.png')
        else: moves(o)
        time.sleep(0.2)
    if not ops or ops[-1] != 'END': key('Return', 0.8)
def point(m):
    moves(m); time.sleep(0.2); key('Return', 0.9)
def piece(name, p, pc):
    point(p['base']); point(p['rib'])
    for grp in ('side', 'arm', 'top'):
        for i, m in enumerate(p[grp]):
            point(m); typ('n' if i == len(p[grp])-1 else 'y'); time.sleep(0.7)
    for ops in p.get('edit', []):
        typ('y'); stable(1.0); edit(ops); stable(1.0)
    typ('n'); time.sleep(0.8)
    grab().save(W+'/shots/%s_%s_halfdone.png' % (name, pc))
    if p.get('mirror', True): typ('y'); stable(1.5)
    else:
        typ('n'); time.sleep(0.8)
        for i, m in enumerate(p['more']):
            point(m)
            typ('n' if i == len(p['more'])-1 and not p.get('full') else 'y'); time.sleep(0.7)
        stable(1.5)
def free(name, d):
    boot(3); tension(d)
    piece(name, d['back'], 'back'); printed()
    for i, ops in enumerate(d.get('front', [[]])):
        if i: typ('n'); stable(1.0)
        edit(ops); stable(1.0)
    grab().save(W+'/shots/%s_frontedit.png' % name); typ('y'); stable(2)
    printed()
    piece(name, d['sleeve'], 'sleeve'); stable(1.5); printed()
def make(name):
    d = D[name]; disc = 'discs/%s.ssd' % name
    shutil.copy(W+'/unpack/clean.ssd', W+'/'+disc)
    if os.path.exists(W+'/made/%s.prn' % name): os.remove(W+'/made/%s.prn' % name)     # b-em appends
    start(disc, W+'/made/%s.prn' % name)
    try:
        (free if d['style'] == 3 else gen)(name, d); grab().save(W+'/shots/%s_end.png' % name)
    except SystemExit as e:
        grab().save(W+'/shots/%s_fail.png' % name); print(name, 'FAIL', e)
    close()
    out = W+'/made/%s.files' % name; shutil.rmtree(out, ignore_errors=True)
    py(S+'/ssd.py', 'get', W+'/'+disc, out)
    got = [f for f in glob.glob(out+'/*') if f.lower().endswith('/f.pattern')]
    if got:
        data = open(got[0], 'rb').read(); open(W+'/made/%s.pattern' % name, 'wb').write(data)
        print(name, len(data), os.path.getsize(W+'/made/%s.prn' % name))
    else: print(name, 'no PATTERN')
def reopen(name, dfs):
    """the file alone on a disc under its own name: a wrong name stops the program, so the picture is of this file"""
    disc = 'discs/open_%s.ssd' % name
    shutil.copy(W+'/unpack/clean.ssd', W+'/'+disc)
    py(S+'/ssd.py', 'put', W+'/'+disc, 'F.'+dfs, W+'/made/%s.pattern' % name, '0', '0')
    start(disc, W+'/made/open.prn')
    try:
        boot(4); typ(dfs); time.sleep(0.5); grab().save(W+'/shots/%s_name.png' % name); key('Return', 0.3)
        for n, pc in enumerate(('back', 'front', 'sleeve')):
            a = stable(2.0); a.save(W+'/shots/%s_o%d.png' % (name, n))
            if D[name].get('partial') == n+1: break
            typ('n'); stable(1.5); printed()
    except SystemExit as e:
        grab().save(W+'/shots/%s_o%d.png' % (name, n)); print(name, 'OPEN FAIL', e)
    close(); print(name, 'opened', dfs)
def term(*a):
    try: os.kill(int(open(W+'/bem.pid').read()), 15)
    except OSError: pass
    sys.exit(1)
signal.signal(signal.SIGTERM, term)
os.makedirs(W+'/discs', exist_ok=True); os.makedirs(W+'/shots', exist_ok=True); os.makedirs(W+'/made', exist_ok=True)
cmd, names = sys.argv[1], sys.argv[2:]
for n in names:
    t = time.time()
    if cmd == 'make': make(n)
    else: reopen(n, 'K%02d' % list(D).index(n))
    print('  %.0f s' % (time.time()-t), flush=True)
