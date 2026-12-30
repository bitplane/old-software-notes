#!/usr/bin/env python3
"""Drive the C64 program with joystick taps and capture its native video through VICE.

Binary monitor transport and the joystick-port shim come from new/notes/tools/vm.py.
The shim redirects the joystick read to one byte that the driver sets.
BASIC commands and disk names go through VICE's keyboard buffer.
The program constructs the model and writes the output files.
"""
import json
from pathlib import Path
import socket
import struct
import subprocess
import sys
import time
from PIL import Image

work = Path.cwd()
mode = sys.argv[1]
actions = work / "replay/actions.txt"
shots = work / "shots"
shots.mkdir(exist_ok=True)
recording = mode == "record"
roms = work / "roms"
args = [
    "x64sc", "-config", str(work / "vicerc"), "+confirmonexit",
    "-pal", "-kernal", str(roms / "kernal-901227-03.bin"),
    "-basic", str(roms / "basic-901226-01.bin"),
    "-chargen", str(roms / "chargen-901225-01.bin"),
    "-dos1541", str(roms / "dos1541-325302-01+901229-05.bin"),
    "-drive8type", "1541", "-drive8truedrive", "+sound", "-warp",
    "-binarymonitor", "-binarymonitoraddress", "ip4://127.0.0.1:6502",
    "-8", str(work / "session.d64"),
]
if mode in {"output", "mps802"}:
    printer = "well-mps802.bin" if mode == "mps802" else "well-mps801.bin"
    args += [
        "-iecdevice4", "-device4", "1", "-pr4drv", "raw", "-pr4output", "text",
        "-pr4txtdev", "0", "-iecdevice6", "-device6", "1", "-pr6drv", "raw",
        "-pr6output", "text", "-pr6txtdev", "1",
        "-prtxtdev1", str(work / printer),
        "-prtxtdev2", str(work / "well-1520.bin"),
    ]
with (work / "vice.log").open("w") as log:
    emulator = subprocess.Popen(args, stdout=log, stderr=subprocess.STDOUT)
for attempt in range(150):
    try:
        so = socket.create_connection(("127.0.0.1", 6502))
        break
    except OSError:
        if emulator.poll() is not None:
            raise RuntimeError("VICE stopped. See vice.log.")
        time.sleep(0.1)
else:
    emulator.terminate()
    raise RuntimeError("VICE binary monitor did not open")
so.settimeout(120)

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
def advance(sec):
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
    raise RuntimeError(f'menu {tr},{tc} not reached; at {highlight()}')

frames_dir = work / "frames"
frames_dir.mkdir(exist_ok=True)
frame_ids = {}
scenes = {}
scene = None

def snapshot():
    rows = frame()
    contents = b"".join(rows)
    if len(contents) != 360 * 272:
        raise RuntimeError("Unexpected VICE raster dimensions")
    return contents


def image(contents):
    img = Image.frombytes("P", (360, 272), contents)
    img.putpalette(b"".join(pal))
    return img


def capture(duration):
    contents = snapshot()
    if contents not in frame_ids:
        frame_id = len(frame_ids)
        frame_ids[contents] = frame_id
        image(contents).save(frames_dir / f"{frame_id:05}.png")
    frame_id = frame_ids[contents]
    if scene and scene[-1][0] == frame_id:
        scene[-1][1] += duration
    else:
        scene.append([frame_id, duration])


def run(sec):
    if not recording or scene is None:
        advance(sec)
        return
    while sec > 0.00001:
        step = min(sec, 0.13)
        advance(step)
        capture(step)
        sec -= step


def cursor():
    x, y, z = struct.unpack("<3h", mem(0xbfc0, 6))
    return x, -y, z


def goto(target):
    for axis, (positive, negative) in enumerate((
        ("right", "left"), ("up", "down"), ("up+right", "down+right")
    )):
        stalled = 0
        for attempt in range(140):
            before = cursor()[axis]
            delta = target[axis] - before
            if not delta:
                break
            distance = abs(delta)
            hold = 0.84 if distance >= 45 else 0.48 if distance >= 15 else 0.075
            j(positive if delta > 0 else negative, hold, 0.16)
            stalled = stalled + 1 if cursor()[axis] == before else 0
            if stalled > 5:
                raise RuntimeError(f"Cursor stopped at {cursor()}; wanted {target}")
    actual = cursor()
    if actual != target:
        raise RuntimeError(f"Cursor at {actual}; wanted {target}")
    print("Cursor", actual)


def wait_border(color):
    colors = {"green": 13, "amber": 8}
    for _ in range(160):
        if frame()[0][0] == colors[color]:
            return
        run(0.25)
    raise RuntimeError(f"Timed out waiting for {color} border; got {frame()[0][0]}")


def tool(number):
    wait_border("green")
    j("up", 2.5)
    for _ in range(number - 1):
        j("down", 0.08, 0.2)
    j("fire", 0.15, 0.65)


def type_text(raw):
    for key in raw:
        cmd(0x72, bytes([1, key]))
        run(0.21)


def save_snapshot(path):
    name = str(work / path).encode()
    cmd(0x41, bytes([0, 0, len(name)]) + name)


def load_snapshot(path):
    name = str(work / path).encode()
    cmd(0x42, bytes([len(name)]) + name)
    advance(0.13)
    patch()
    advance(0.25)


def action(line):
    global scene
    words = line.split()
    command, args = words[0], words[1:]
    if command == "scene":
        print("Scene", args[0])
        if recording:
            scene = scenes[args[0]] = []
            capture(0.25)
    elif command == "end":
        scene = None
    elif command == "ready":
        wait_border(args[0] if args else "green")
    elif command == "w":
        run(float(args[0]))
    elif command == "idle":
        advance(float(args[0]))
    elif command == "still":
        if recording and scene is not None:
            capture(float(args[0]))
    elif command == "type":
        type_text(line.removeprefix("type ").encode())
    elif command == "ret":
        type_text(b"\r")
    elif command == "key":
        type_text(bytes.fromhex(args[0]))
    elif command == "shot":
        image(snapshot()).save(shots / f"{args[0]}.png")
    elif command == "patch":
        patch()
    elif command == "tap":
        for _ in range(int(args[1]) if len(args) > 1 else 1):
            j(args[0], 0.08, 0.27)
    elif command == "j":
        j(args[0], float(args[1]), 0.25)
    elif command == "fire":
        j("fire", 0.15, float(args[0]) if args else 0.6)
    elif command == "menu":
        menu(*map(int, args))
    elif command == "goto":
        goto(tuple(map(int, args)))
    elif command == "shift":
        goto(tuple(value + int(delta) for value, delta in zip(cursor(), args)))
    elif command == "tool":
        tool(int(args[0]))
    elif command == "dump":
        save_snapshot(args[0])
    elif command == "load":
        load_snapshot(args[0])
    else:
        raise ValueError(line)


try:
    advance(0.12)
    for line in actions.read_text().splitlines():
        line = line.split("#", 1)[0].strip()
        if line:
            action(line)
    if recording:
        (work / "frames.json").write_text(json.dumps(scenes, indent=2))
finally:
    if emulator.poll() is None:
        try:
            cmd(0xbb)
            emulator.wait(timeout=10)
        except (OSError, subprocess.TimeoutExpired):
            emulator.terminate()
            emulator.wait(timeout=10)
    so.close()
