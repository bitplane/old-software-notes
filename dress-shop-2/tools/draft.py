"""draft.py JOBS.json NAME... : draft garments by recipe; pieces and screens go to out/NAME/. Run in the box.
recipe: {"g":"a","s":"a","o":"11331","ans":[[regex,value]..],"ease":{"0":"3"},"set":{FIELD:value}}"""
import sys, os, re, json, time, glob, shutil
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from drv import *
from PIL import ImageChops
D = W + '/C/DRESS2'
def differs(a, b): return a.size != b.size or sum(ImageChops.difference(a, b).convert('L').histogram()[1:]) > 300
def press(k, change=6.0, quiet=0.5, t=None):
    """send a key (or text), wait for the screen to change and come to rest"""
    before = grab()
    if t is not None: typ(t)
    if k: key(k, 0.1)
    t0 = time.time()
    while time.time() - t0 < change and not differs(before, grab()): time.sleep(0.15)
    settle(quiet=quiet)
def scr():
    k, t, im = screen(); return k, t, im
def tidy(t): return '\n'.join(l.rstrip() for l in t.split('\n') if l.strip() and 'DRESS SHOP(R)' not in l and not l.startswith('F1:'))
def to_garment_menu(g, s, log):
    for i in range(30):
        k, t, im = scr()
        if k == 'gfx': press('Escape'); continue
        if "Person's name" in t and 'TEST' not in t.split("Person's name")[1].split('\n')[0]:
            for _ in range(14): key('BackSpace', 0.05)
            press('Return', t='TEST'); continue
        if "Person's name" in t: press('Return'); continue
        if 'GARMENT MENU' in t: break
        if 'Are you sure' in t: press('y'); continue
        if 'Garment Complete' in t: press('space'); continue
        if 'Welcome to the Dress' in t or 'DESIGNER MENUS' in t: press('Escape'); continue
        if 'SELECT GARMENT' in t: press('b'); continue
        if 'SYSTEM MENU' in t and 'A. MAIN MENU' in t: press('a'); continue
        if 'Dress Shop Two' in t: press('m'); continue
        press('Escape')
    else: raise SystemExit('cannot reach garment menu:\n' + t)
    press(g)
    press(s, quiet=1.0)
    for i in range(8):
        k, t, im = scr()
        if k == 'text' and 'Welcome to the Dress' in t: return t
        if k == 'text' and "Person's name" in t:
            press('Return', t='TEST' if 'TEST' not in t else None); continue
        time.sleep(1)
    raise SystemExit('no welcome box:\n' + t)
def draft(name, r):
    out = W + '/' + os.environ.get('OUT', 'out') + '/' + name; os.makedirs(out, exist_ok=True)
    log = open(out + '/screens.txt', 'w')
    def note(x): log.write(x + '\n'); log.flush()
    stamp = lambda: {f: os.stat(f).st_mtime_ns for f in glob.glob(D + '/*.PLT')}
    before = stamp()
    note('== welcome\n' + tidy(to_garment_menu(r['g'], r['s'], log)))
    press('Return')
    for d in r.get('o', ''):
        k, t, im = scr(); prev = grab()
        if d == '.': press('Return')
        else:
            press(None, t=d)
            if not differs(prev, grab()): note('?? choice %s not taken (greyed)' % d); print(name, 'choice', d, 'greyed', flush=True)
    menus = ''; wrote = False
    ans = list(r.get('ans', [])); used = set(); last = None; same = 0; npiece = 0; t0 = time.time()
    while time.time() - t0 < 200:
        k, t, im = scr()
        if k == 'gfx':
            settle(quiet=2.0); k, t, im = scr()
            if k != 'gfx': continue
            npiece += 1; im.save(out + '/screen-%d.png' % npiece)
            press('y', change=15); last = None; continue
        tt = tidy(t)
        if 'F8:View options' in t:
            menus = tt; press('Return'); continue
        if menus and not wrote: note('== menus\n' + menus); wrote = True
        if tt != last: note('== screen\n' + tt); same = 0
        else: same += 1
        last = tt
        if 'Garment Complete' in t: press('space'); break
        if npiece and ('SYSTEM MENU' in t or 'Dress Shop Two' in t): break
        hit = None
        for i, (rx, val) in enumerate(ans):
            if i not in used and re.search(rx, t, re.S): hit = i; break
        if hit is not None:
            used.add(hit); v = ans[hit][1]; note('>> answer %r %r' % (ans[hit][0], v))
            if v.startswith('keys:'):
                for x in v[5:].split():
                    if x.startswith('t='): typ(x[2:])
                    else: key(x, 0.3)
                settle()
            else: press('Return', t=v)
            last = None; continue
        if 'wear ease' in t and 'Bust (Total)' in t:
            e = r.get('ease', {})
            if e:
                for i in range(8):
                    if str(i) in e: typ(e[str(i)])
                    key('Return', 0.25)
                    if i >= max(int(x) for x in e): break
                settle(); note('== ease typed\n' + tidy(scr()[1]))
                k2, t2, _ = scr()
                if 'Bust (Total)' in t2: press('Next')
            else: press('Next')
            last = None; continue
        if 'graphic printing mode' in t or 'Okay?' in t: press('Next', change=20); last = None; continue
        if 'Enter your selection' in t: press('Return', change=12); continue
        if 'Press spacebar' in t or 'Press space' in t: press('space', change=20); continue
        if re.search(r'<Enter>|<PgDn>|press <?Enter|Press Enter|Okay', t, re.I):
            if same > 12: press('Next')
            else: press('Return', change=4 if same else 12)
            continue
        if same > 4: note('?? pressing Return on unknown screen'); press('Return'); same = 0; continue
        time.sleep(1.5)
    else:
        note('TIMEOUT')
    new = sorted(f for f, m in stamp().items() if before.get(f) != m)
    for i, f in enumerate(new): shutil.copy(f, out + '/' + os.path.basename(f))
    labs = []
    for f in new:
        s = open(f, 'rb').read().decode('cp437')
        labs.append([os.path.basename(f), [x for x in re.findall('LB([^\x03]*)\x03', s)]])
    json.dump(labs, open(out + '/labels.json', 'w'))
    unused = [ans[i][0] for i in range(len(ans)) if i not in used]
    print(name, 'pieces', len(new), 'screens', npiece, 'unused=%s' % unused if unused else '', '%.0fs' % (time.time() - t0), flush=True)
    return len(new)
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
def setfields(path, changes):
    import struct
    b = bytearray(open(path, 'rb').read())
    n, h, r = struct.unpack('<IHH', bytes(b[4:12]))
    o, off, fl = 32, 1, {}
    while b[o] != 13:
        nm = bytes(b[o:o+11]).split(b'\0')[0].decode(); ln, dc = b[o+16], b[o+17]
        fl[nm] = (off, ln, dc, chr(b[o+11])); off += ln; o += 32
    for i in range(n):
        p = h + i * r
        if b[p+fl['PERSON11'][0]:p+fl['PERSON11'][0]+15].strip() != b'TEST': continue
        for f, d in changes.items():
            off, ln, dc, ty = fl[f]
            if ty == 'C': v = str(d).ljust(ln)
            else:
                old = float(bytes(b[p+off:p+off+ln]).strip() or 0)
                v = ('%.*f' % (dc, old + d)).rjust(ln)
            b[p+off:p+off+ln] = v.encode()
    open(path, 'wb').write(bytes(b))
def boot(changes):
    """restart DOSBox-X with the base USER.DBF (plus the changes, added to the numbers), rebuild the index"""
    sh('bash', '-c', 'cd %s; kill -CONT $(cat dosbox.pid) 2>/dev/null; kill $(cat dosbox.pid) 2>/dev/null; sleep 2' % W)
    shutil.copy(W + '/bak/USER-TEST.DBF', D + '/USER.DBF')
    if changes: setfields(D + '/USER.DBF', changes)
    sh('bash', W + '/scripts/start.sh')
    import drv; drv._win = None
    resume()
    time.sleep(2)
    for k in ('Return', 'Return'): press(k); time.sleep(1.5)
    press(None, t='c'); time.sleep(4)
if __name__ == '__main__':
    J_ = json.load(open(sys.argv[1])); outdir = os.environ.get('OUT', 'out')
    cur = None
    try:
        for n in sys.argv[2:]:
            want = json.dumps(J_[n].get('set', {}), sort_keys=True)
            if want != cur: boot(J_[n].get('set', {})); cur = want
            try: draft(n, J_[n])
            except SystemExit as e: print(n, 'FAILED', str(e)[-600:], flush=True); cur = None
    finally: pause()
