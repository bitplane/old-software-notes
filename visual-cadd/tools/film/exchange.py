"""Save and reopen the filmed drawing through the CAD application's dialogs."""
import sys

from control import WORK, click, command, key, move, pause, run, screenshot, write

FRAME = WORK / 'fixtures'
GUEST = r'C:\DIAL\MILLDIAL'
KINDS = ('VCD', 'GCD', 'DWG', 'DXF', 'WMF')

def picker(ext):
    key('alt+n')
    write(f'{GUEST}.{ext}')
    key('Return')
    pause(.70)

def file_type(ext):
    key('alt+t', 'alt+Down', 'Home', *(['Down'] * KINDS.index(ext)), 'Return')

def close_drawing(*, discard_import=False):
    command('FC')
    pause(.35)
    if discard_import:
        windows = run('wmctrl', '-lG', capture_output=True, text=True).stdout
        if any('330  82' in window and window.endswith('Corel Visual CADD')
               for window in windows.splitlines()):
            click(643, 483)

def open_drawing(ext, *, fit=False):
    click(38, 59)
    pause(.6)
    if ext != 'VCD':
        file_type(ext)
    picker(ext)
    if fit:
        key('F6', 'F9')

def save_as(ext):
    command('FA')
    pause(.55)
    file_type(ext)
    picker(ext)

def screenshot_drawing(ext):
    FRAME.mkdir(exist_ok=True)
    move(1090, 815)
    screenshot(FRAME / f'picture-{ext.lower()}.png')

def visible_windows():
    run('wmctrl', '-lG')

if __name__ == '__main__':
    action, *formats = sys.argv[1:]
    for ext in formats:
        if action == 'export':
            save_as(ext)
        elif action == 'readback':
            open_drawing(ext, fit=ext != 'VCD')
            screenshot_drawing(ext)
            close_drawing(discard_import=ext != "VCD")
        elif action == 'open':
            open_drawing(ext)
        else:
            raise SystemExit('Use export, readback, or open, followed by file extensions.')
    visible_windows()
