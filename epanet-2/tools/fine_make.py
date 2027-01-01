"""make.py NAME... - in the running program: open NAME.inp, Save As NAME.net, export .inp and .map (+ dxf, emf). Run in the box."""
import os, sys, time, json, subprocess, re
os.environ['DISPLAY'] = ':459'
W = os.path.expanduser('~/work/epanet-2'); OUT = W + '/prefix/drive_c/d/out'; SH = W + '/shots'
def xd(*a): subprocess.run(['timeout', '60', 'xdotool'] + [str(v) for v in a], check=True)
def k(*keys, w=.3):
    for x in keys: xd('key', x); time.sleep(w)
def t(s): xd('type', '--delay', '15', s); time.sleep(.3)
def c(x, y, w=.5): xd('mousemove', x, y); time.sleep(.2); xd('click', 1); time.sleep(w)
def grab(p): subprocess.run(['timeout', '90', 'import', '-window', 'root', '-depth', '8', p], check=True)
def norm(s): return re.sub(r'[^a-z0-9]', '', s.lower()).replace('1', 'l').replace('i', 'l').replace('0', 'o')
def title():
    grab(SH + '/_t.png'); out = []
    for crop, size, ops in [(450, '400%', []), (300, '400%', ['-negate']), (450, '300%', []), (300, '500%', []), (300, '300%', ['-negate'])]:
        subprocess.run(['convert', SH + '/_t.png', '-crop', '%dx16+19+0' % crop, '+repage', '-resize', size, '-colorspace', 'Gray'] + ops + ['-bordercolor', '#3399ff' if not ops else 'white', '-border', '10', SH + '/_tc.png'], check=True)
        out.append(subprocess.run(['tesseract', SH + '/_tc.png', '-', '--psm', '7'], capture_output=True, text=True).stdout.strip())
        yield out[-1]
def open_file(win):
    k('alt+f', 'o'); time.sleep(1.5); t(win); k('Return', w=1.2)
def check_title(fname):
    for i in range(3):
        seen = []
        for got in title():
            seen.append(got)
            if norm(fname)[:28] in norm(got): return True
        time.sleep(1)
    print('TITLE MISMATCH wanted', fname, 'got', repr(seen), flush=True); return False
def wait_file(p):
    for i in range(40):
        if os.path.exists(p) and os.path.getsize(p) > 0: time.sleep(.3); return True
        time.sleep(.2)
    print('NOT WRITTEN', p, flush=True); grab(SH + '/_fail.png'); sys.exit(1)
def export(name, ex):
    k('alt+f', 'e', 'n'); time.sleep(.4); t('C:\\d\\out\\%s.inp' % name); k('Return', w=.8); wait_file(OUT + '/%s.inp' % name)
    for kind in ['map'] + ex:
        k('alt+f', 'e', 'm'); time.sleep(.5)
        c(382, {'map': 308, 'emf': 340, 'dxf': 372}[kind], .4); c(629, 292, .8)
        t('C:\\d\\out\\%s.%s' % (name, kind)); k('Return', w=.8); wait_file(OUT + '/%s.%s' % (name, kind))
def save(name):
    k('alt+f', 'a'); time.sleep(.5); t('C:\\d\\out\\%s.net' % name); k('Return', w=.8); wait_file(OUT + '/%s.net' % name)
if __name__ == '__main__':
    D = {x['name']: x for x in json.load(open(W + '/list.json'))}
    for n in sys.argv[1:]:
        if os.path.exists(OUT + '/%s.net' % n): print('have', n); continue
        open_file('C:\\d\\src\\%s.inp' % n)
        if not check_title(n + '.inp'): grab(SH + '/_fail.png'); sys.exit(1)
        save(n); export(n, D[n]['ex']); print('made', n, flush=True)
