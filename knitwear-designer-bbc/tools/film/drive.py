#!/usr/bin/env python3
"""drive.py TAKE : run the whole sweater session in b-em, record the screen losslessly, log every key and mark.
Run inside the box. Writes rec/TAKE.mkv, rec/TAKE.json, rec/TAKE.ffmpeg.log."""
import json, os, re, shutil, signal, subprocess, sys, time
W = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TAKE = sys.argv[1]
os.environ['DISPLAY'] = ':319'
S = W + '/scripts'
CROP = '640x512+192+146'
ev = []

def sh(*a): subprocess.run(a, check=False, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=60)
def mark(name): ev.append({'t': time.time(), 'kind': 'mark', 'name': name}); print(name, flush=True)
def grab(): return subprocess.run(['import', '-window', 'root', '-crop', CROP, '-depth', '8', 'rgb:-'], capture_output=True, timeout=60).stdout
def differ(a, b):
    n = 0
    for i in range(0, len(a), 640 * 3):
        if a[i:i + 1920] != b[i:i + 1920]: n += 1
    return n
def still(hold=2.0, limit=200):
    """wait until no more than the flashing cursor changes for hold seconds"""
    t0 = time.time(); last = grab(); since = time.time()
    while time.time() - t0 < limit:
        time.sleep(.4); now = grab()
        if differ(last, now) > 4: since = time.time(); last = now
        elif time.time() - since >= hold: return now
    raise SystemExit('screen never settled')
def change(before, limit):
    t0 = time.time()
    while time.time() - t0 < limit:
        if differ(before, grab()) > 4: return True
        time.sleep(.15)
    return False
def press(sym, label, check=True, after=.25, xtype=False):
    """one key; if the screen does not answer within 8 s the emulator missed it, so press again"""
    for go in range(3):
        before = grab() if check else None
        t = time.time()
        if xtype: sh('xdotool', 'type', '--delay', '220', '--', sym)
        else:
            sh('xdotool', 'keydown', '--', sym); time.sleep(.22); sh('xdotool', 'keyup', '--', sym)
        if not check or change(before, 8):
            ev.append({'t': t, 'kind': 'key', 'label': label}); time.sleep(after); return
        print('missed', label, flush=True)
    raise SystemExit('key %s had no effect' % label)
def key(sym, label=None, after=.25, check=True): press(sym, label or sym, check, after)
def text(s, gap=.12):
    for c in s:
        press(c, 'space bar' if c == ' ' else c, check=c != ' ', after=gap if c != ' ' else .6, xtype=True)
def ret(after=.3): key('Return', 'RETURN', after=after)
def lit(row):
    """is menu row 0..4 the highlighted one"""
    f = grab(); y = 327 + 32 * row - 6
    line = f[(y * 640 + 300) * 3:(y * 640 + 520) * 3]
    return sum(1 for i in range(0, len(line), 3) if line[i] > 200 and line[i+1] > 200 and line[i+2] < 60) > 110
def arrow(sym, label, row):
    """the menu repeats a key held 0.2 s of its own time, and the emulator runs fast after a stall:
    tap very short, then look again a second later before believing where the bar is"""
    for go in range(16):
        t = time.time(); sh('xdotool', 'keydown', sym, 'sleep', '0.05', 'keyup', sym)
        t0 = time.time()
        while time.time() - t0 < 3 and not lit(row): time.sleep(.2)
        time.sleep(1.0)
        if lit(row):
            ev.append({'t': t, 'kind': 'key', 'label': label}); return
        print('bar not on row', row, 'after', label, flush=True)
    raise SystemExit('menu did not settle on row %d' % row)
TEMPLATE = None
def mask(f, y):
    return bytes(1 if f[i+1] > 200 and f[i+2] < 60 else 0 for i in range((y * 640 + 384) * 3, (y * 640 + 592) * 3, 3))
def press_space_shown(f):
    """is 'Press <SPACE>' anywhere in the right-hand column (compared with a kept picture of it)"""
    for y in range(512 - 14):
        if mask(f, y + 4) != TEMPLATE[4]: continue
        if all(mask(f, y + k) == TEMPLATE[k] for k in range(14)): return True
    return False
def pages(tag):
    """the instructions wait for SHIFT after each screenful; press it until 'Press <SPACE>' is up"""
    n = 0
    while n < 60:
        now = still(3)
        if press_space_shown(now): mark(tag + '_end'); return
        mark('%s_page%d' % (tag, n)); time.sleep(1.0)
        t = time.time(); sh('xdotool', 'keydown', 'Shift_L')
        moved = change(now, 6)
        time.sleep(.15); sh('xdotool', 'keyup', 'Shift_L')
        if moved: ev.append({'t': t, 'kind': 'key', 'label': 'SHIFT'}); n += 1
        else: print('shift: nothing moved', tag, n, flush=True); time.sleep(3)
    raise SystemExit('too many pages')

def load_template():
    global TEMPLATE
    raw = open(S + '/press_space.rgb', 'rb').read()
    TEMPLATE = [bytes(1 if raw[i+1] > 200 and raw[i+2] < 60 else 0 for i in range(k * 208 * 3, (k + 1) * 208 * 3, 3)) for k in range(14)]
load_template()
def ask_shown(limit=300):
    """wait for the finished 'Printouts?' panel: the title picture takes a while to come off the disc"""
    ref = open(S + '/printouts.rgb', 'rb').read()
    t0 = time.time()
    while time.time() - t0 < limit:
        f = grab()
        bad = sum(1 for y in range(312, 470) if f[(y*640+272)*3:(y*640+560)*3] != ref[(y*640+272)*3:(y*640+560)*3])
        if bad == 0: return
        time.sleep(.5)
    raise SystemExit('the Printouts question never appeared')
PICKUP = sys.argv[2] if len(sys.argv) > 2 else None
disc = W + '/k_%s.ssd' % TAKE
shutil.copy(PICKUP or W + '/unpack/knit.ssd', disc)
sh('bash', S + '/stop.sh')
subprocess.run(['bash', S + '/start.sh', 'basic2', '5', 'k_%s.ssd' % TAKE], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=90)
still(3)
log = open(W + '/rec/%s.ffmpeg.log' % TAKE, 'w')
ff = subprocess.Popen(['nice', '-n', '5', 'ffmpeg', '-hide_banner', '-y', '-f', 'x11grab', '-draw_mouse', '0', '-framerate', '30',
    '-video_size', '640x512', '-i', ':319+192,146', '-c:v', 'libx264rgb', '-qp', '0', '-preset', 'ultrafast', '-threads', '2',
    W + '/rec/%s.mkv' % TAKE], stdout=log, stderr=log, stdin=subprocess.DEVNULL)
try:
    time.sleep(3)
    mark('boot'); time.sleep(2)
    text('*EXEC !BOOT'); time.sleep(.6); mark('boot_ret'); ret()
    if not PICKUP:
        ask_shown(); still(2); mark('title'); time.sleep(3)
        mark('printouts'); text('N'); still(2); mark('menu'); time.sleep(2)
        for row in (1, 2, 3): arrow('Down', 'down arrow', row)
        for row in (2, 1, 0): arrow('Up', 'up arrow', row)
        time.sleep(1); mark('choose'); ret(); still(3); mark('units')
        time.sleep(1.5); text('I'); still(2); mark('sts'); text('5'); time.sleep(.5); ret(); still(2)
        mark('rows'); text('7'); time.sleep(.5); ret(); still(2)
        mark('save'); time.sleep(1); text('Y'); still(3)
        for name, val in (('chest', '42'), ('rib', '3'), ('arm', '16'), ('neck', '25')):
            mark(name); time.sleep(1); text(val); time.sleep(.6); ret()
            if name != 'neck': still(2)
        mark('back_draws'); pages('back'); time.sleep(2)
        mark('back_space'); key('space', 'SPACE'); still(3); mark('neckline'); time.sleep(3)
        for i in range(8): key('slash', '/', after=.35)
        mark('neck_up'); time.sleep(1)
        for i in range(3): key('colon', ':', after=.5)
        time.sleep(1); mark('neck_down')
        for i in range(13): key('slash', '/', after=.35)
        time.sleep(2); mark('neck_ret'); ret()
        mark('front_draws'); pages('front'); time.sleep(2)
        mark('front_space'); key('space', 'SPACE'); still(3); mark('wrist'); time.sleep(2); text('29'); time.sleep(.6); ret()
        mark('sleeve_draws'); pages('sleeve'); time.sleep(2)
        mark('sleeve_space'); key('space', 'SPACE'); still(4); pages('rib'); time.sleep(2)
        mark('rib_space'); key('space', 'SPACE')
    ask_shown(); mark('title2'); time.sleep(2)
    text('N'); still(2); mark('menu2'); time.sleep(1)
    for row in (1, 2, 3, 4): arrow('Down', 'down arrow', row)
    time.sleep(.8); ret(); still(3); mark('filename'); time.sleep(3); ret(); still(4); mark('reopened'); time.sleep(5)
    mark('edit_y'); text('Y'); still(3); mark('editkeys'); time.sleep(4)
    mark('next'); text('N', .9); text('N', .9); still(2); mark('move1'); time.sleep(1)
    key('Left', 'left arrow', after=.8); key('Left', 'left arrow', after=1.2)
    text('N', 1); mark('move2')
    key('Left', 'left arrow', after=.8); key('Left', 'left arrow', after=1.2)
    still(2); mark('edit_ret'); ret(); still(3); mark('edit_again'); time.sleep(1.5); text('N')
    still(3); mark('new_text'); time.sleep(2)
    t = time.time(); f0 = grab(); sh('xdotool', 'keydown', 'Shift_L'); change(f0, 6); time.sleep(.15); sh('xdotool', 'keyup', 'Shift_L'); ev.append({'t': t, 'kind': 'key', 'label': 'SHIFT'}); still(3); mark('new_text2'); time.sleep(6)
    mark('end')
finally:
    ff.send_signal(signal.SIGINT)
    try: ff.wait(timeout=60)
    except subprocess.TimeoutExpired: ff.kill()
    log.close()
    start = float(re.search(r'start: (\d+\.\d+)', open(W + '/rec/%s.ffmpeg.log' % TAKE).read()).group(1))
    for e in ev: e['t'] = round(e['t'] - start, 3)
    json.dump(ev, open(W + '/rec/%s.json' % TAKE, 'w'))
    sh('cp', W + '/k_%s.ssd' % TAKE, W + '/rec/%s.ssd' % TAKE)
