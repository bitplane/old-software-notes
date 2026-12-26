#!/usr/bin/env python3
"""Export and reopen the filmed drawing in XTrkCad's private session."""
import argparse
from pathlib import Path
import re
import shutil
import subprocess as sp

from shoot import click, field, filename, key, move, require_window, run, wait, x

BASE = r'C:\work\CREAMERY.'


def windows():
    return sp.check_output(['wmctrl', '-l'], text=True)


def focus(title):
    require_window(title)
    run('wmctrl', '-a', title)
    wait(.35)


def move_window(title, px, py):
    run('wmctrl', '-r', title, '-e', f'0,{px},{py},-1,-1')
    wait(.4)
    wid = next(line.split()[0] for line in windows().splitlines() if title in line)
    geometry = sp.check_output(['xwininfo', '-id', wid], text=True)
    return tuple(int(re.search(rf'Absolute upper-left {axis}:\s+(\d+)', geometry)[1])
                 for axis in ('X', 'Y'))


def picture(path):
    run('import', '-window', 'root', '-crop', '1200x844+23+4', '+repage', str(path))


def save_and_check(path):
    filename(BASE + path.suffix[1:])
    wait(.7)
    if not path.is_file() or not path.stat().st_size:
        raise RuntimeError(f'XTrkCad did not write {path.name}')


def finish(name, folder, pictures, app_work):
    focus('CREAMERY.XTC')
    picture(pictures / 'CREAMERY.png')
    if name in ('all', 'bitmap'):
        click(38, 37)
        click(78, 185)
        focus('XTrkCad BitMap')
        click(545, 435)
        click(545, 453)
        field(610, 479, '20')
        key('Tab')
        click(710, 432)
        focus('Save Bitmap')
        save_and_check(app_work / 'CREAMERY.BMP')
        shutil.copyfile(app_work / 'CREAMERY.BMP', folder / 'CREAMERY.BMP')
    if name in ('all', 'macro'):
        focus('CREAMERY.XTC')
        key('ctrl+alt+r')
        focus('XTrkCad Record')
        save_and_check(app_work / 'CREAMERY.XTR')
        mx, my = move_window('XTrkCad Record', 420, 102)
        focus('CREAMERY.XTC')
        key('ctrl+e')
        move(230, 521)
        x('click', '--repeat', 2, '--delay', 95, 1)
        wait(.8)
        key('Escape')
        click(465, 506)
        focus('XTrkCad Record')
        click(mx + 42, my + 12)
        if 'XTrkCad Record' in windows():
            raise RuntimeError('Macro recording did not stop')
        shutil.copyfile(app_work / 'CREAMERY.XTR', folder / 'CREAMERY.XTR')
    if name in ('all', 'selection'):
        focus('CREAMERY.XTC')
        key('ctrl+shift+a', 'ctrl+alt+x')
        save_and_check(app_work / 'CREAMERY.XTI')
        shutil.copyfile(app_work / 'CREAMERY.XTI', folder / 'CREAMERY.XTI')
        key('ctrl+n')
        require_window('Untitled')
        click(858, 57)
        key('Home', 'Return')
        key('ctrl+alt+i')
        filename(BASE + 'XTI')
        key('ctrl+e')
        key('Escape')
        picture(pictures / 'imported' / 'CREAMERY.png')
        key('ctrl+a')
        filename(r'C:\work\IMPORT-CHECK.XTC')
        require_window('IMPORT-CHECK.XTC')
    if name in ('all', 'macro'):
        key('ctrl+n')
        require_window('Untitled')
        key('ctrl+alt+b')
        filename(BASE + 'XTR')
        wait(1.2)
        require_window('XTrkCad Demo')
        dx, dy = move_window('XTrkCad Demo', 420, 102)
        picture(pictures / 'CREAMERY-macro.png')
        focus('XTrkCad Demo')
        click(dx + 208, dy + 12)
    shutil.copyfile(app_work / 'CREAMERY.XTC', folder / 'CREAMERY.XTC')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('runtime', type=Path)
    parser.add_argument('testdata', type=Path)
    parser.add_argument('--only', choices=('all', 'bitmap', 'macro', 'selection'), default='all')
    args = parser.parse_args()
    app_work = args.runtime / 'pfx' / 'drive_c' / 'work'
    pictures = args.testdata / 'pictures'
    (pictures / 'imported').mkdir(parents=True, exist_ok=True)
    if not (app_work / 'CREAMERY.XTC').is_file():
        raise RuntimeError('The filmed CREAMERY.XTC save is missing')
    finish(args.only, args.testdata, pictures, app_work)


if __name__ == '__main__':
    main()
