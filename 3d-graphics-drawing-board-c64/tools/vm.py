#!/usr/bin/env python3
"""vm.py DISK SCRIPT - run VICE x64sc and drive it through its binary monitor, in emulated time.
Run inside the sandbox. SCRIPT is a text file, one command per line (# comment):
 boot | load SNAP | dump SNAP | j DIR[+DIR] [SEC] | tap DIR [N] | w SEC | type TEXT | ret | key PETSCII(hex)
 s NAME | peek ADDR LEN | find HEXBYTES | menu ROW COL | py EXPR
"""
import sys, os, socket, struct, subprocess, time, shlex
H = os.path.dirname(os.path.abspath(__file__)); W = os.path.dirname(H)
disk, script = sys.argv[1], sys.argv[2]
args = ['x64sc', '-config', W+'/vicerc', '-kernal', W+'/roms/kernal-901227-03.bin', '-basic', W+'/roms/basic-901226-01.bin',
        '-chargen', W+'/roms/chargen-901225-01.bin', '-dos1541', W+'/roms/dos1541-325302-01+901229-05.bin',
        '-drive8type', '1541', '-drive8truedrive', '+sound', '-binarymonitor', '-binarymonitoraddress', 'ip4://127.0.0.1:6502']
lines = [l.strip() for l in open(script) if l.strip() and not l.startswith('#')]
for l in lines:
    if l.startswith('args '): args += l.split()[1:]
lines = [l for l in lines if not l.startswith('args ')]
if lines[0] == 'boot': args += ['-warp', '-8', disk]
else: args += ['-8', disk]
p = subprocess.Popen(args, stdout=open(H+'/vice.log', 'w'), stderr=subprocess.STDOUT)
for _ in range(600):
    try: so = socket.create_connection(('127.0.0.1', 6502)); break
    except OSError: time.sleep(0.2)
so.settimeout(240)
rid = 0
def rd(n):
    b = b''
    while len(b) < n:
        c = so.recv(n-len(b))
        if not c: raise IOError('monitor closed')
        b += c
    return b
def msg():
    h = rd(12); n = struct.unpack('<I', h[2:6])[0]
    return h[6], h[7], struct.unpack('<I', h[8:12])[0], rd(n)
def cmd(t, body=b''):
    global rid; rid += 1
    so.sendall(struct.pack('<BBIIB', 2, 2, len(body), rid, t) + body)
    while True:
        rt, err, i, b = msg()
        if i == rid:
            if err: raise IOError('cmd %02x error %02x' % (t, err))
            return b
def run(sec):
    n = int(sec * 300000)
    while n > 0:
        k = min(n, 60000); cmd(0x71, struct.pack('<BH', 0, k)); n -= k
        while True:                      # wait for the "stopped" event that ends the advance
            rt, err, i, b = msg()
            if rt == 0x62 and i == 0xffffffff: break
BITS = dict(up=1, down=2, left=4, right=8, fire=16)
def poke(a, data): cmd(0x02, struct.pack('<BHHBH', 0, a, a+len(data)-1, 0, 0)+data)
# VICE's "joyport set" had no effect here, so the program's one port read ($BC29 lda $DBFF,X) is patched
# to read $02A7, which holds the port value (active low: up 1, down 2, left 4, right 8, fire 16)
def patch(): poke(0x02a7, b'\x7f'); poke(0xbc29, b'\xad\xa7\x02'); poke(0xbff7, b'\x01')
def joy(v): poke(0x02a7, bytes([0x7f & ~v]))
def j(d, sec=0.1, after=0.3):
    v = 0
    for x in d.split('+'): v |= BITS[x]
    joy(v); run(sec); joy(0); run(after)
def mem(a, n): return cmd(0x01, struct.pack('<BHHBH', 0, a, a+n-1, 0, 0))[2:]
pal = None
def frame():
    global pal
    if pal is None:
        b = cmd(0x91, b'\x01'); n = struct.unpack('<H', b[:2])[0]; o = 2; pal = []
        for _ in range(n): pal.append(b[o+1:o+4]); o += 1+b[o]
    b = cmd(0x84, b'\x01\x00')
    il = struct.unpack('<I', b[:4])[0]
    dw, dh, xo, yo, iw, ih = struct.unpack('<6H', b[4:16])
    buf = b[4+il+4:]
    # 360x272 window around the 320x200 screen
    x0, y0 = xo-20, yo-36
    rows = [buf[y*dw+x0: y*dw+x0+360] for y in range(y0, y0+272)]
    return rows
def shot(name):
    rows = frame()
    ppm = b'P6\n360 272\n255\n' + b''.join(pal[c] for r in rows for c in r)
    open(H+'/t.ppm', 'wb').write(ppm)
    subprocess.run(['convert', H+'/t.ppm', H+'/shots/%s.png' % name], check=True)
def highlight():
    r = frame()                           # white menu highlight, same points as drive.sh (half scale)
    for ri in range(5):                   # count white pixels inside each of the 25 buttons
        for ci in range(5):
            if sum(r[y][x] == 1 for y in range(42+32*ri, 62+32*ri) for x in range(30+60*ci, 74+60*ci)) > 300: return ri+1, ci+1
def menu(tr, tc):
    for _ in range(30):
        h = highlight()
        if h is None: run(0.5); continue
        r, c = h
        if r < tr: j('down')
        elif r > tr: j('up')
        elif c < tc: j('right')
        elif c > tc: j('left')
        else: return
    print('menu: not reached', tr, tc, highlight())
run(0.1)
for l in lines:
    a = l.split()
    c = a[0]
    if c == 'boot': run(float(a[1]) if len(a) > 1 else 60)
    elif c == 'load': n = a[1].encode(); cmd(0x42, bytes([len(n)])+n); run(0.1); patch(); run(0.2)
    elif c == 'dump': n = a[1].encode(); cmd(0x41, bytes([0, 0, len(n)])+n)
    elif c == 'j': j(a[1], float(a[2]) if len(a) > 2 else 0.1)
    elif c == 'fire': j('fire', 0.15, float(a[1]) if len(a) > 1 else 0.8)
    elif c == 'tap':
        for _ in range(int(a[2]) if len(a) > 2 else 1): j(a[1], 0.08, 0.3)
    elif c == 'w': run(float(a[1]))
    elif c in ('type', 'ret', 'key'):
        t = l[5:].encode() if c == 'type' else b'\r' if c == 'ret' else bytes.fromhex(a[1])
        for ch in t:
            cmd(0x72, bytes([1, ch])); run(0.25)
    elif c == 's': shot(a[1])
    elif c == 'peek': print('%04x:' % int(a[1], 16), mem(int(a[1], 16), int(a[2])).hex(' '))
    elif c == 'find':
        m = mem(0, 65535); pat = bytes.fromhex(a[1]); i = m.find(pat); r = []
        while i >= 0 and len(r) < 10: r.append('%04x' % i); i = m.find(pat, i+1)
        print('find', a[1], r)
    elif c == 'menu': menu(int(a[1]), int(a[2])); print('menu at', highlight())
    elif c == 'goto':                    # real joystick moves, steered by the cursor words at $BFC0 (x, -y, z)
        t = list(map(int, a[1:4]))
        for axis, up, down in ((0, 'right', 'left'), (1, 'up', 'down'), (2, 'up+right', 'down+right')):
            stuck = 0
            for _ in range(120):
                v = list(struct.unpack('<3h', mem(0xbfc0, 6))); v[1] = -v[1]; d = t[axis]-v[axis]
                if d == 0 or stuck > 3: break
                before = mem(0xbfc0, 6)
                dr = up if d > 0 else down
                if abs(d) > 45: j(dr, 0.9, 0.3)
                elif abs(d) > 14: j(dr, 0.5, 0.3)
                else: j(dr, 0.08, 0.3)
                stuck = stuck+1 if mem(0xbfc0, 6) == before else 0
        v = struct.unpack('<3h', mem(0xbfc0, 6)); print('cursor', v[0], -v[1], v[2])
    elif c == 'tool': j('up', 2.5); j('down', 0.08) if 0 else None; [j('down', 0.08, 0.3) for _ in range(int(a[1])-1)]; j('fire', 0.15, float(a[2]) if len(a) > 2 else 1.0)
    elif c == 'model':                   # tables in RAM: points $C400, lines $CA00, subpart ends $CF00
        st = struct.unpack('<40H', mem(0xcf00, 80)); sp = [(0, 0)]
        for k in range(1, 20):
            if st[2*k] <= sp[-1][0] or st[2*k] % 6 or st[2*k] > 1536 or st[2*k+1] % 2: break
            sp.append((st[2*k], st[2*k+1]))
        pts = [tuple(x/16 for x in q) for q in struct.iter_unpack('<3h', mem(0xc400, sp[-1][0]))] if sp[-1][0] else []
        ln = list(mem(0xca00, sp[-1][1])) if sp[-1][1] else []
        P = [(round(x, 1), round(-y, 1), round(z, 1)) for x, y, z in pts]
        L = list(zip(ln[::2], ln[1::2]))
        k = a[1]; print(k, '%dp %dl %dsub' % (len(P), len(L), len(sp)-1), 'ends', [(u//6, v//2) for u, v in sp[1:]])
        if 'base' not in globals(): base, baseL = P, L; print(' P', P); print(' L', L)
        else:
            d = [(i, q) for i, q in enumerate(P) if i >= len(base) or q != base[i]]
            print(' changed/new points', len(d), d[:14]); 
            if L != baseL: print(' L+', sorted(set(L)-set(baseL))[:12], 'L-', sorted(set(baseL)-set(L))[:12])
    elif c == 'py': exec(l[3:])
    sys.stdout.flush()
cmd(0xbb)
p.wait(60)
