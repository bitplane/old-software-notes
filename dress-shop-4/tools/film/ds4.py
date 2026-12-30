#!/usr/bin/env python3
"""Run and drive the Dress Shop 4 Lite rehearsal guest.

Set DS4WORK to a private work folder, with vm/disk.qcow2 and optionally
vm/transfer.iso. See setup.md for the guest and display options.

    ds4.py start [DISK]    run QEMU in the foreground
    ds4.py do CMD...       send actions, one shell argument per action
    ds4.py capture FILE    record the 800 x 600 guest at 30 fps until Enter
    ds4.py down            close both IE windows and shut Windows down
    ds4.py stop            end only the QEMU instance for this work folder
    ds4.py get PATH...     extract guest files from the stopped guest

Actions: shot NAME, click X Y, dclick X Y, move X Y, rclick X Y,
drag X1 Y1 X2 Y2, type TEXT, keys K1 K2 ..., wait SECONDS,
anchor, run COMMANDLINE, mon COMMAND.
"""
import os, select, shutil, socket, subprocess, sys, tempfile, time

WORK = os.environ['DS4WORK']
VM = os.path.join(WORK, 'vm')
SOCK = os.path.join(VM, 'mon.sock')
CAPTURE_SOCK = os.path.join(VM, 'capture.sock')
PID = os.path.join(VM, 'qemu.pid')
SHOTS = os.path.join(WORK, 'shots')


def running():
    try:
        with socket.socket(socket.AF_UNIX) as sock:
            sock.settimeout(1)
            sock.connect(SOCK)
        return True
    except OSError:
        return False


def start(disk):
    if running():
        sys.exit('already running on ' + SOCK)
    cmd = ['qemu-system-i386', '-name', 'dress-shop-4', '-machine', 'pc-i440fx-5.2,accel=tcg,usb=off',
           '-cpu', 'pentium2', '-m', '256', '-nic', 'none',
           '-audiodev', 'none,id=snd', '-device', 'sb16,audiodev=snd', '-vga', 'cirrus', '-display', 'none',
           '-rtc', 'base=2002-03-01T12:00:00',
           '-drive', 'file=%s,format=qcow2,if=ide,index=0' % disk,
           '-sandbox', 'on,obsolete=deny,elevateprivileges=deny,spawn=deny,resourcecontrol=deny',
           '-monitor', 'unix:%s,server,nowait' % SOCK,
           '-monitor', 'unix:%s,server,nowait' % CAPTURE_SOCK, '-pidfile', PID]
    transfer = os.environ.get('DS4_CD')
    if not transfer and os.path.isfile(os.path.join(VM, 'transfer.iso')):
        transfer = os.path.join(VM, 'transfer.iso')
    if transfer:
        cmd.extend(['-drive', f'file={transfer},media=cdrom,if=ide,index=2,readonly=on'])
    checkpoint = os.environ.get('DS4_LOAD')
    if checkpoint:
        cmd.extend(['-loadvm', checkpoint])
    if os.environ.get('DS4_BOOT_CD'):
        cmd.extend(['-boot', 'once=d'])
    hidden_display = os.environ.get('DS4_X_DISPLAY')
    env = dict(os.environ, TMPDIR=VM)
    if hidden_display:
        cmd[cmd.index('none', cmd.index('-display'))] = 'sdl'
        env.update(DISPLAY=hidden_display, SDL_VIDEODRIVER='x11')
        env.pop('WAYLAND_DISPLAY', None)
    os.makedirs(VM, exist_ok=True)
    os.makedirs(os.path.join(WORK, 'xfer'), exist_ok=True)
    print('QEMU monitor at ' + SOCK, flush=True)
    subprocess.run(cmd, env=env, check=True)


class Monitor:
    def __init__(self, path=SOCK):
        self.s = socket.socket(socket.AF_UNIX)
        self.s.connect(path)
        self.s.settimeout(60)
        self.read()

    def read(self):
        data = b''
        while not data.endswith(b'(qemu) '):
            part = self.s.recv(65536)
            if not part:
                break
            data += part
        return data.decode('latin1')

    def send(self, text):
        self.s.sendall(text.encode() + b'\n')
        return self.read()


NAMES = {' ': 'spc', '.': 'dot', '\\': 'backslash', '-': 'minus', '/': 'slash', ',': 'comma',
         ';': 'semicolon', '=': 'equal', "'": 'apostrophe', '[': 'bracket_left',
         ']': 'bracket_right', '`': 'grave_accent', '\n': 'ret', '\t': 'tab'}
SHIFTED = {':': 'semicolon', '_': 'minus', '"': 'apostrophe', '*': '8', '?': 'slash', '+': 'equal',
           '%': '5', '(': '9', ')': '0', '&': '7', '>': 'dot', '<': 'comma', '!': '1', '@': '2',
           '#': '3', '$': '4', '^': '6', '|': 'backslash', '~': 'grave_accent',
           '{': 'bracket_left', '}': 'bracket_right'}
here = [None, None]     # where the pointer is, kept in vm/mouse


def mouse_to(m, x, y, fresh=True):
    """Push the pointer into the top left corner, then go out.  Windows' pointer acceleration
    must be off (tools/mouse.reg), and the steps slow enough for the guest to take them all."""
    if fresh:
        for _ in range(14):
            m.send('mouse_move -100 -100')
            time.sleep(.12)
        time.sleep(.5)
        cx = cy = 0
    else:
        cx, cy = here
    while (cx, cy) != (x, y):
        dx = max(-20, min(20, x - cx))
        dy = max(-20, min(20, y - cy))
        m.send('mouse_move %d %d' % (dx, dy))
        time.sleep(.08)
        cx += dx
        cy += dy
    here[0], here[1] = x, y
    time.sleep(1.0)


def button(m, b, hold=.25):
    m.send('mouse_button %d' % b)
    time.sleep(hold)
    m.send('mouse_button 0')


def key_of(c):
    if c in SHIFTED:
        return 'shift-' + SHIFTED[c]
    if c in NAMES:
        return NAMES[c]
    return 'shift-' + c.lower() if c.isupper() else c


def run(commands, m=None):
    # Each invocation recalibrates once. Subsequent actions can follow the pointer
    # directly while the guest stays at the same resolution and accepts input.
    here[:] = [None, None]
    m = m or Monitor()      # QEMU's monitor takes one client at a time
    for command in commands:
        word, _, rest = command.partition(' ')
        a = rest.split()
        if word == 'wait':
            time.sleep(float(rest))
        elif word == 'shot':
            os.makedirs(SHOTS, exist_ok=True)
            path = os.path.join(SHOTS, rest + '.png')
            m.send('screendump %s -f png' % path)
        elif word == 'type':
            for c in rest:
                m.send('sendkey %s 40' % key_of(c))
                time.sleep(.09)
        elif word == 'keys':
            for k in a:
                m.send('sendkey %s 60' % k)
                time.sleep(.3)
        elif word in ('move', 'click', 'rclick', 'dclick'):
            mouse_to(m, int(a[0]), int(a[1]), fresh=here[0] is None)
            if word == 'click':
                button(m, 1)
            elif word == 'rclick':
                button(m, 2)        # QEMU: 1 left, 2 right, 4 middle
            elif word == 'dclick':
                button(m, 1, .05)
                time.sleep(.08)
                button(m, 1, .05)
            time.sleep(.3)
        elif word == 'anchor':
            here[:] = [None, None]
        elif word == 'drag':
            x1, y1, x2, y2 = map(int, a)
            mouse_to(m, x1, y1, fresh=here[0] is None)
            m.send('mouse_button 1')
            time.sleep(.15)
            mouse_to(m, x2, y2, fresh=False)
            m.send('mouse_button 0')
            time.sleep(.3)
        elif word == 'run':
            run(['keys ctrl-esc', 'wait 3', 'keys r', 'wait 3', 'type ' + rest, 'keys ret'], m)
        elif word == 'mon':
            print(m.send(rest).partition('\r\n')[2].removesuffix('(qemu) ').strip())
        else:
            sys.exit('unknown command: ' + command)


def capture(output):
    rate = 30
    args = ['ffmpeg', '-nostdin', '-loglevel', 'warning', '-n',
            '-f', 'image2pipe', '-framerate', str(rate), '-vcodec', 'ppm', '-i', 'pipe:0',
            '-an', '-c:v', 'libx264', '-threads', '2', '-preset', 'ultrafast',
            '-crf', '18', '-pix_fmt', 'yuv420p', output]
    monitor = Monitor(CAPTURE_SOCK)
    print('Recording the guest. Press Enter to finish the take.', flush=True)
    with monitor.s, tempfile.TemporaryDirectory(dir=VM) as directory:
        path = os.path.join(directory, 'frame.ppm')
        process = subprocess.Popen(args, stdin=subprocess.PIPE)
        frames = 0
        started = time.monotonic()
        try:
            while not select.select([sys.stdin], [], [], 0)[0]:
                monitor.send(f'screendump {path}')
                with open(path, 'rb') as frame:
                    if frame.readline() != b'P6\n' or frame.readline().split() != [b'800', b'600']:
                        sys.exit('Wait until the guest is at 800 x 600 before recording.')
                    frame.seek(0)
                    data = frame.read()
                wanted = max(frames + 1, int((time.monotonic() - started) * rate))
                for _ in range(wanted - frames):
                    process.stdin.write(data)
                frames = wanted
                time.sleep(max(0, started + frames / rate - time.monotonic()))
        finally:
            process.stdin.close()
            if process.wait():
                sys.exit('FFmpeg could not complete the capture.')
    print(f'{frames} frames written to {output}')


def down():
    # The program is two Internet Explorer windows: the title page and the popup with the program.
    run(['keys alt-f4', 'wait 5', 'keys alt-f4', 'wait 8', 'keys ctrl-esc', 'wait 3', 'keys u',
         'wait 4', 'keys ret'])
    for _ in range(90):
        time.sleep(2)
        if not running():
            print('Windows shut down, QEMU ended')
            return
    sys.exit('QEMU still running: look at the screen (ds4.py do "shot x")')


def get(paths):
    if running():
        sys.exit('shut the machine down first')
    out = os.path.join(WORK, 'out')
    os.makedirs(out, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=VM) as tmp:
        raw = os.path.join(tmp, 'disk.raw')
        subprocess.run([shutil.which('qemu-img'), 'convert', '-O', 'raw',
                        os.path.join(VM, 'disk.qcow2'), raw], check=True)
        subprocess.run(['7z', 'e', '-y', '-o' + out, raw] + paths, check=True,
                       stdout=subprocess.DEVNULL)
    print('\n'.join(sorted(os.listdir(out))))


if __name__ == '__main__':
    what = sys.argv[1] if len(sys.argv) > 1 else ''
    if what == 'start':
        start(os.path.abspath(sys.argv[2]) if len(sys.argv) > 2 else os.path.join(VM, 'disk.qcow2'))
    elif what == 'stop':
        if running():
            Monitor().s.sendall(b'quit\n')
            for _ in range(50):
                time.sleep(.2)
                if not running():
                    break
        print('still running on ' + SOCK if running() else 'stopped')
    elif what == 'capture':
        if len(sys.argv) != 3:
            sys.exit('ds4.py capture FILE.mkv')
        capture(sys.argv[2])
    elif what == 'down':
        down()
    elif what == 'get':
        get(sys.argv[2:])
    elif what == 'do':
        run(sys.argv[2:])
    else:
        sys.exit(__doc__)
