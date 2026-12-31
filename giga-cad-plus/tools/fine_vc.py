# Runs INSIDE the sandbox: starts x64sc with the remote monitor; helpers for GIGA-CAD Plus. In the work folder this is lib/vc.py
# (fine_box.sh = lib/box.sh, fine_draw.py = s/draw.py, fine_recipes.py = s/recipes.py). VICE is stopped when the script ends.
import os, socket, subprocess, time, re, sys, atexit
import os, socket, subprocess, time, re, sys, atexit
W = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def x(*a): return subprocess.run(['xdotool', *a], capture_output=True, text=True).stdout.strip()
P = S = win = None
def start(disk=None, autostart=None):
    global P, S, win
    args = ['x64sc', '-config', W+'/lib/vicerc', '-remotemonitor', '-remotemonitoraddress', 'ip4://127.0.0.1:6510',
        '-kernal', W+'/roms/kernal-901227-03.bin', '-basic', W+'/roms/basic-901226-01.bin', '-chargen', W+'/roms/chargen-901225-01.bin',
        '-dos1541', W+'/roms/dos1541-325302-01+901229-05.bin', '-drive8type', '1541', '-drive8truedrive', '+sound', '-sounddev', 'dummy', '-joydev2', '2', '-keyset', '+confirmonexit', '-symkeymap', W+'/lib/my.vkm', '-keymap', '2']
    if disk: args += ['-8', disk]
    if autostart: args += ['-autostart', autostart]
    P = subprocess.Popen(args, stdout=open(W+'/log/vice.log','w'), stderr=subprocess.STDOUT)
    atexit.register(stop)
    for i in range(100):
        time.sleep(0.2)
        try: S = socket.create_connection(('127.0.0.1', 6510), timeout=5); break
        except OSError: pass
    for i in range(50):
        w = x('search', '--name', r'VICE \(C64SC\)').split()
        if w: win = w[-1]; break
        time.sleep(0.2)
    time.sleep(1.0)
    x('windowactivate', '--sync', win); x('windowfocus', win); time.sleep(0.5)
def stop():
    global P
    if P and P.poll() is None:
        P.terminate()
        try: P.wait(5)
        except Exception: P.kill()
    P = None
def mon(cmd, go=True):
    S.settimeout(15); S.sendall((cmd+'\n').encode()); out = b''
    while True:
        try: d = S.recv(65536)
        except socket.timeout: break
        if not d: break
        out += d
        S.settimeout(0.03 if re.search(rb'\(C:\$[0-9a-f]{4}\) $', out) else 15)
    if go:
        S.settimeout(0.05); S.sendall(b'x\n')
        try: S.recv(65536)
        except socket.timeout: pass
    return out.decode('latin1')
def shot(name): mon(f'screenshot "{W}/shots/{name}.png" 2')
def dump(name): mon(f'dump "{W}/snap/{name}.vsf"'); time.sleep(0.3)
def undump(name, disk="sys"):
    mon(f'undump "{W}/snap/{name}.vsf"'); time.sleep(0.8); shut()
    attach(f"{W}/disks/{disk}.d64")
def shut():
    for i in range(4):
        e = x('search','--onlyvisible','--name','VICE Error').split()
        if not e: break
        x('windowactivate','--sync',e[0]); x('key','Escape'); time.sleep(0.4)
        if x('search','--onlyvisible','--name','VICE Error'): x('mousemove','--window',e[0],'200','105','click','1'); time.sleep(0.4)
    x('windowactivate','--sync',win); x('windowfocus',win); time.sleep(0.2)
def attach(path): mon(f'attach "{path}" 8'); time.sleep(0.3)
def warp(on): mon('warp on' if on else 'warp off')
def mem(a, b):
    out = mon(f'm {a:04x} {b:04x}'); res = []
    for line in out.splitlines():
        m = re.match(r'.*?>C:[0-9a-f]{4}  (.*?)   ', line+'   ')
        if m: res += [int(t,16) for t in m.group(1).split()]
    return bytes(res[:b-a+1])
def ram(path):   # whole 64K RAM to a file
    mon('bank ram'); mon(f'bsave "{path}" 0 0 ffff'); mon('bank cpu'); time.sleep(0.2)
    return open(path,'rb').read()[-65536:]
def keys(k, hold=0.2, after=0.3):
    k = k.split('+') if len(k) > 1 else [k]
    for i in k: x('keydown', i)
    time.sleep(hold)
    for i in reversed(k): x('keyup', i)
    time.sleep(after)
def type_(s, after=1.0):   # text into the KERNAL keyboard buffer
    mon('keybuf ' + s); time.sleep(after)
J = dict(u='KP_Divide', d='KP_Multiply', l='KP_Subtract', r='KP_Add', f='KP_Enter')
def joy(k, sec, after=0.2):
    for c in k: x('keydown', J[c])
    time.sleep(sec)
    for c in k: x('keyup', J[c])
    time.sleep(after)
def at(sx, sy):   # put the cross (sprite 0) with its middle on C64 screen pixel sx,sy
    mon('bank io'); X = sx + 20; msb = int(mem(0xd010,0xd010)[0]) & 0xfe | (1 if X > 255 else 0)
    mon(f'> d000 {X & 255:02x} {sy+46:02x}'); mon(f'> d010 {msb:02x}'); mon('bank cpu'); time.sleep(0.15)
def fire(after=0.4): joy('f', 0.3, after)
def click(sx, sy, after=1.0): at(sx, sy); fire(after)
def key(k, after=1.0, hold=0.5):   # hold a host key (the program reads the keyboard matrix itself)
    keys(k, hold, after)
def text(t, after=1.0):
    for ch in t:
        k = {' ':'space','.':'period','-':'minus',',':'comma','+':'plus',':':'colon','=':'equal','*':'asterisk','/':'slash'}.get(ch, ch)
        if ch.isupper(): k = 'Shift_L+' + ch.lower()
        keys(k, 0.12, 0.2)
    time.sleep(after)
def cycles():
    for i in range(20):
        v = re.findall(r'(\d{5,})', mon('stopwatch'))
        if v: return int(v[-1])
        time.sleep(0.3)
    raise RuntimeError('no stopwatch answer')
def wait(sec):   # sec*20 emulated seconds in warp, so that a busy host cannot make it too short
    warp(True); end_ = cycles() + int(sec*20*985248); t = time.time()
    while cycles() < end_ and time.time() - t < 90: time.sleep(0.25)
    warp(False); time.sleep(0.15)
BAR = dict(flaechen=23, d3=80, korr=145, eform=199, makro=240, edisk=278, exit=308)
def P2(y, z, after=0.7):   # corner in the 2D editor: y right, z up, in drawing units
    at(160 + y, 100 - z); time.sleep(0.2); fire(after)
def end(after=1.0): key('End', after)
BAR.update(editor=18, form=59, disk=94, zoom=128, info=164, display=207, spezial=261, modi=306)
def menu(name, after=1.0): click(BAR[name], 4, after)
import math
def fl(v):   # CBM BASIC 5-byte float
    if v == 0: return bytes(5)
    m, e = math.frexp(abs(v)); b = bytearray([128+e] + list(int(m*2**32).to_bytes(4,'big')))
    if v > 0: b[1] &= 0x7f
    return bytes(b)
def poke(addr, data, go=True): mon(f'> {addr:04x} ' + ' '.join(f'{c:02x}' for c in data), go)
def P2(y, z, after=0.6):   # corner in the 2D editor: y right, z up, in drawing units
    poke(0x4fbf, fl(160+y)); poke(0x4f2c, fl(100-z)); at(160+y, 100-z); time.sleep(0.5)
    fire(after); wait(0.25)
def surface(pts, fix=True):
    for p in pts: P2(*p)
    end(0.5); wait(1.5)
    if fix: end(0.5); wait(1)
def tr(k, val, t=1):   # typed turn/move/stretch of the blinking surface; spaces wipe the proposal
    key(k, 0.5); wait(0.8); text(str(val).ljust(7), 0.5); key('Return', 0.5); wait(t)
def fix(t=1): end(0.5); wait(t)
def save(name, disk=None, leave=True):
    disk = disk or f'd_{name}'
    subprocess.run(['c1541','-format','giga data,01','d64',f'{W}/disks/{disk}.d64'], capture_output=True)
    if leave: menu('exit', 0.5); wait(5)
    shot(f'{name}-drawn')
    menu('disk', 0.5); wait(1); key('b'); wait(0.4); key('a'); wait(0.4)
    text(name, 0.5); attach(f'{W}/disks/{disk}.d64'); key('Return', 0.5); wait(5); shot(f'{name}-saved'); mon('detach 8'); time.sleep(0.5)
    r = subprocess.run(['c1541', f'{W}/disks/{disk}.d64', '-read', f'ob.{name},s', f'{W}/files/ob.{name}.seq'], capture_output=True, text=True)
    ok = os.path.exists(f'{W}/files/ob.{name}.seq') and os.path.getsize(f'{W}/files/ob.{name}.seq') > 0
    print(name, 'saved' if ok else 'NOT SAVED ' + r.stderr[-200:], os.path.getsize(f'{W}/files/ob.{name}.seq') if ok else 0, flush=True)
def fresh(d):
    subprocess.run(['c1541','-format','giga data,01','d64',f'{W}/disks/{d}.d64'], capture_output=True); return f'{W}/disks/{d}.d64'
def load(name, d64, sub='a'):   # from the start menu; name without prefix
    menu('disk', 0.5); wait(1.5); key('a'); wait(1); key(sub); wait(1); text(name, 0.5); shot(f'{name}-prompt'); attach(d64); key('Return', 0.5); wait(6); end(0.5); wait(3); attach(f'{W}/disks/sys.d64')
def take(d64, cbm, out):
    mon('detach 8'); time.sleep(0.5)
    r = subprocess.run(['c1541', d64, '-read', cbm, out], capture_output=True, text=True)
    print(cbm, os.path.getsize(out) if os.path.exists(out) else 'NOT SAVED '+r.stderr[-100:], flush=True)
    attach(f'{W}/disks/sys.d64')
def pixel(x, y):
    shot('_px'); from PIL import Image
    return Image.open(f'{W}/shots/_px.png').convert('RGB').getpixel((x, y))
def blue():   # is the border light blue (the normal screens of the menus)
    r, g, b = pixel(5, 5); return b > 200 and r < 160
def display(mode=None, t=20):   # from the start menu: switch a mode on, Display, wait for the picture, fire back to the menu
    if mode: menu('modi',0.5); wait(2); key(mode); wait(1); end(0.5); wait(3)
    menu('display',0.5); wait(3)
    if mode: fire()
    wait(t)
def back():
    for i in range(5):
        fire(); wait(8)
        if blue(): return i+1
    return 0
def savepic(n):
    d = fresh('d_pi'+n); menu('disk',0.5); wait(2); key('b'); wait(2); key('c'); wait(4); key('1'); wait(2); key('s'); wait(2); shot('pi-'+n+'-ask'); text(n,0.5); attach(d); key('Return',0.5); wait(12); shot('pi-'+n+'-saved'); take(d, f'pi.{n},p', f'{W}/files/pi.{n}.prg')
