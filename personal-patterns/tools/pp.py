#!/usr/bin/env python3
"""Drive the Personal Patterns demos on the hidden display :2530.

  pp.py shot NAME           save shots/NAME.png (whole screen)
  pp.py click X Y [BUTTON]  move and click
  pp.py dclick X Y          double click
  pp.py move X Y            move the pointer
  pp.py wclick X Y [N]      click (N times) inside the DOSBox-X Windows 3.1 window
  pp.py type TEXT           type text
  pp.py key KEY...          press keys (xdotool names, e.g. Return Tab alt+f)
  pp.py wins                list visible windows with position and size
  pp.py run DIR EXE [ARGS]  start C:\\DIR\\EXE under wine in that folder, offline
"""
import os, subprocess, sys, time

W = os.environ.get('PPWORK') or os.path.expanduser('~/work/personal-patterns')
ENV = dict(os.environ, DISPLAY=':2530', WINEPREFIX=W + '/wine', WINEDEBUG='-all',
           WINEDLLOVERRIDES='winemenubuilder.exe=d;winebrowser.exe=d;mscoree=;mshtml=',
           SDL_VIDEODRIVER='x11', SDL_AUDIODRIVER='dummy',
           CUPS_SERVER='/nonexistent',
           DBUS_SESSION_BUS_ADDRESS='unix:path=/nonexistent')
ENV.pop('WAYLAND_DISPLAY', None)
ENV.pop('WAYLAND_SOCKET', None)


def xdo(*a):
    return subprocess.run(['xdotool', *map(str, a)], env=ENV, capture_output=True,
                          text=True).stdout


def shot(name):
    os.makedirs(W + '/shots', exist_ok=True)
    out = f'{W}/shots/{name}.png'
    subprocess.run(['import', '-window', 'root', out], env=ENV, check=True)
    print(out)


def click(x, y, button=1, times=1):
    xdo('mousemove', x, y)
    time.sleep(0.2)
    for _ in range(times):
        xdo('mousedown', button)
        time.sleep(0.08)
        xdo('mouseup', button)
        time.sleep(0.1)
    time.sleep(0.6)


def wclick(x, y, times=1):
    """Click at screen point X Y inside the DOSBox-X window (window at 0,0).
    The guest has the mouse captured, so push its pointer to the corner and move from there."""
    if not os.path.exists(W + '/win31/captured') or os.path.getmtime(W + '/win31/captured') < os.path.getmtime(W + '/win31/dosbox.pid'):
        xdo('mousemove', 700, 590)
        click(700, 590)
        open(W + '/win31/captured', 'w').close()
    for _ in range(22):
        xdo('mousemove_relative', '--', -50, -50)
        time.sleep(0.012)
    time.sleep(0.2)
    gx, gy = x - 1, y - 21
    while gx or gy:
        sx, sy = min(gx, 20), min(gy, 20)
        xdo('mousemove_relative', '--', sx, sy)
        time.sleep(0.02)
        gx, gy = gx - sx, gy - sy
    time.sleep(0.3)
    for _ in range(times):
        xdo('mousedown', 1)
        time.sleep(0.08)
        xdo('mouseup', 1)
        time.sleep(0.12)
    time.sleep(0.6)


def wins():
    for i in xdo('search', '--onlyvisible', '--name', '.').split():
        name = xdo('getwindowname', i).strip()
        geo = xdo('getwindowgeometry', i).split()
        print(i, repr(name), *geo[2:])


def run(folder, exe, *args):
    log = open(W + '/wine-run.log', 'a')
    p = subprocess.Popen(['unshare', '--user', '--map-current-user', '--net',
                          'wine', exe, *args],
                         cwd=f'{W}/wine/drive_c/{folder}', env=ENV,
                         stdout=log, stderr=log, start_new_session=True)
    print('pid', p.pid)


def main():
    cmd, a = sys.argv[1], sys.argv[2:]
    if cmd == 'shot':
        shot(a[0])
    elif cmd == 'click':
        click(*map(int, a))
    elif cmd == 'dclick':
        click(int(a[0]), int(a[1]), 1, 2)
    elif cmd == 'wclick':
        wclick(*map(int, a))
    elif cmd == 'move':
        xdo('mousemove', a[0], a[1])
    elif cmd == 'type':
        xdo('type', '--delay', 60, a[0])
        time.sleep(0.4)
    elif cmd == 'key':
        for k in a:
            xdo('key', k)
            time.sleep(0.25)
        time.sleep(0.4)
    elif cmd == 'wins':
        wins()
    elif cmd == 'run':
        run(*a)
    else:
        sys.exit(__doc__)


if __name__ == '__main__':
    main()
