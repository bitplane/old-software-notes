#!/usr/bin/env python3
"""Start and drive the Windows 98 machine that runs Dress Shop 4 Lite.  See ../how-to.md.

The work folder is $DS4WORK (default ~/work/dress-shop-4).  It holds vm/disk.qcow2
(the machine), xfer/ (files handed to Windows as drive D:), and gets vm/mon.sock,
vm/qemu.pid, shots/ and out/.  No display server is needed: the screen is read through the
QEMU monitor, and keys and mouse are sent through it.

    ds4.py up             boot, skip the logon box, wait for the desktop (about 3 minutes)
    ds4.py open           from the desktop: start Dress Shop, maximise, go to "It's Sew Exciting!"
    ds4.py down           close windows, shut Windows down, wait until QEMU has ended
    ds4.py get PATH...    copy files off the Windows disk into out/ (machine must be down)
    ds4.py start [DISK]   only boot QEMU          ds4.py stop   only end QEMU
    ds4.py do CMD...      run commands in order, each one argument:
        "shot NAME"             screen to shots/NAME.png
        "click X Y"  "rclick X Y"  "dclick X Y"  "move X Y"  "drag X1 Y1 X2 Y2"
        "type TEXT"             type the text
        "keys K1 K2 ..."        QEMU key names: ret esc tab spc alt-f4 ctrl-esc pgdn ...
        "wait SECONDS"
        "run COMMANDLINE"       Start > Run, type it, Return
        "mon COMMAND"           any monitor command, prints the answer
"""
import os, shutil, socket, subprocess, sys, tempfile, time

WORK = os.environ.get('DS4WORK') or os.path.expanduser('~/work/dress-shop-4')
VM = os.path.join(WORK, 'vm')
SOCK = os.path.join(VM, 'mon.sock')
PID = os.path.join(VM, 'qemu.pid')
SHOTS = os.path.join(WORK, 'shots')


def pid():
    try:
        n = int(open(PID).read())
        os.kill(n, 0)
        with open('/proc/%d/cmdline' % n, 'rb') as f:
            return n if b'dress-shop-4' in f.read() else None
    except (OSError, ValueError):
        return None


def start(disk):
    if pid():
        sys.exit('already running, pid %d' % pid())
    cmd = ['systemd-run', '--user', '--scope', '-q', '-p', 'MemoryMax=2G', '-p', 'MemorySwapMax=0',
           'qemu-system-i386', '-name', 'dress-shop-4', '-machine', 'pc,accel=tcg,usb=off',
           '-cpu', 'pentium2', '-m', '256', '-nic', 'none', '-vga', 'cirrus', '-display', 'none',
           '-rtc', 'base=2002-03-01T12:00:00',
           '-drive', 'file=%s,format=qcow2,if=ide,index=0' % disk,
           # the folder xfer/ is the second hard disk, D:, as a read-only copy made at boot
           '-drive', 'file=fat:ro:%s,format=raw,if=ide,index=1,snapshot=on' % os.path.join(WORK, 'xfer'),
           '-sandbox', 'on,obsolete=deny,elevateprivileges=deny,spawn=deny,resourcecontrol=deny',
           '-monitor', 'unix:%s,server,nowait' % SOCK, '-pidfile', PID]
    log = open(os.path.join(VM, 'qemu.log'), 'ab')
    subprocess.Popen(cmd, stdout=log, stderr=log, stdin=subprocess.DEVNULL, start_new_session=True)
    for _ in range(50):
        time.sleep(.2)
        if pid():
            print('started, pid %d' % pid())
            return
    sys.exit('did not start, see vm/qemu.log')


class Monitor:
    def __init__(self):
        self.s = socket.socket(socket.AF_UNIX)
        self.s.connect(SOCK)
        self.s.settimeout(20)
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
        for _ in range(12):
            m.send('mouse_move -200 -200')
            time.sleep(.03)
        time.sleep(.5)
        cx = cy = 0
    else:
        cx, cy = here
    while (cx, cy) != (x, y):
        dx = max(-40, min(40, x - cx))
        dy = max(-40, min(40, y - cy))
        m.send('mouse_move %d %d' % (dx, dy))
        time.sleep(.03)
        cx += dx
        cy += dy
    here[0], here[1] = x, y
    time.sleep(.4)


def button(m, b, hold=.08):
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
            mouse_to(m, int(a[0]), int(a[1]))
            if word == 'click':
                button(m, 1)
            elif word == 'rclick':
                button(m, 2)        # QEMU: 1 left, 2 right, 4 middle
            elif word == 'dclick':
                button(m, 1, .05)
                time.sleep(.08)
                button(m, 1, .05)
            time.sleep(.3)
        elif word == 'drag':
            x1, y1, x2, y2 = map(int, a)
            mouse_to(m, x1, y1)
            m.send('mouse_button 1')
            time.sleep(.15)
            mouse_to(m, x2, y2, fresh=False)
            m.send('mouse_button 0')
            time.sleep(.3)
        elif word == 'run':
            run(['keys ctrl-esc', 'wait 3', 'keys r', 'wait 3', 'type ' + rest, 'keys ret'], m)
        elif word == 'mon':
            print(m.send(rest)[-2000:])
        else:
            sys.exit('unknown command: ' + command)


def up():
    start(os.path.join(VM, 'disk.qcow2'))
    time.sleep(110)
    run(['keys esc', 'wait 70', 'shot up'])
    print('look at shots/up.png: the desktop, with no dialog')


def open_program():
    run(['dclick 37 470', 'wait 75', 'keys alt-spc', 'wait 2', 'keys x', 'wait 8', 'click 258 477', 'wait 25', 'shot open'])
    print('look at shots/open.png: "It\'s Sew Exciting!"')


def down():
    # The program is two Internet Explorer windows: the title page and the popup with the program.
    run(['keys alt-f4', 'wait 5', 'keys alt-f4', 'wait 8', 'keys ctrl-esc', 'wait 3', 'keys u',
         'wait 4', 'keys ret'])
    for _ in range(90):
        time.sleep(2)
        if not pid():
            print('Windows shut down, QEMU ended')
            return
    sys.exit('QEMU still running: look at the screen (ds4.py do "shot x")')


def get(paths):
    if pid():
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
        if pid():
            Monitor().s.sendall(b'quit\n')
            for _ in range(50):
                time.sleep(.2)
                if not pid():
                    break
        print('still running, pid %d' % pid() if pid() else 'stopped')
    elif what == 'up':
        up()
    elif what == 'open':
        open_program()
    elif what == 'down':
        down()
    elif what == 'get':
        get(sys.argv[2:])
    elif what == 'do':
        run(sys.argv[2:])
    else:
        sys.exit(__doc__)
