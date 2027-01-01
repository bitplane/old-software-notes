import os, sys, time, subprocess
here = os.path.dirname(os.path.abspath(__file__))
__file__ = here + '/f.py'
exec(open(here + '/f.py').read().rsplit('for a in sys.argv[1:]: one(a)', 1)[0])
DATA = W + '/disks/data.d64'
def esc(s): return ''.join(c if c.isalnum() else '\\x%02x' % ord(c) for c in s)
def K(k):                     # editor command: empty the C64 key buffer, hold the real key
    mon('bank ram;> 00c6 00;bank cpu'); tap(k, 0.5); time.sleep(0.5)
def typ(s): mon('keybuf ' + esc(s)); time.sleep(1.2)
def fire(t=0.35): joy('fire', t); time.sleep(0.6)
def bar(x_): goto(x_, 51); fire()
def cur(p): goto(p[0] + 21, p[1] + 47)
def shape(pts, close=True, first=True):     # in Flaeche/Rotation input: corners at screen pixels
    cur(pts[0]); fire()
    time.sleep(0.8)
    for p in pts[1:]: point(*p); time.sleep(0.7)
    if close: K('End'); ready()
def surf(pts): bar(42); wp_(1.5); shape(pts)
def wp_(s): warp(True); time.sleep(s); warp(False); time.sleep(0.7)
def tr(k, v):                  # transformation key with typed value (padded to cover the default)
    K(str(k)); wp_(1); typ(str(v).ljust(6) + '\r'); wp_(1.5); ready()
def dup(): K('plus'); ready()
def join(): K('asterisk'); ready()
def fix(): K('End'); wp_(2)
def ex():                      # editor -> main menu
    bar(329); wp_(3); tap('space'); wp_(6); still()
def attach(d):
    mon('detach 8'); time.sleep(0.5); mon('attach "%s" 8' % d); time.sleep(0.5)
def disk_menu():
    bar(133); wp_(4); still()
def save(name):                # from the main menu; writes ob.NAME to the data disk
    disk_menu(); attach(DATA); typ('b'); wp_(4); still(); typ(name + '\r'); wp_(8); still(); attach(DATA); time.sleep(0.5)
def extract(cbm, dst):
    r = subprocess.run(['c1541', DATA, '-read', cbm, dst], capture_output=True, text=True)
    ok = os.path.exists(dst) and os.path.getsize(dst) > 0
    if not ok: print('EXTRACT FAIL', cbm, r.stdout[-200:], r.stderr[-200:])
    return ok
def views(name):               # picture of what is on screen now
    shot(name)
def start(snap):
    restore(snap); time.sleep(0.5)
T0 = time.time()
def log(*a): print('%4.0fs' % (time.time() - T0), *a, flush=True)
