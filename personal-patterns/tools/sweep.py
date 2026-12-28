#!/usr/bin/env python3
"""sweep.py OUT  label=x,y[;x,y] ...   click each in turn and picture the pattern window.
Each cell: title bar, preview, sketch (if SKETCH set), labelled. Env BOX="x,y,w,h" for the preview,
TITLE and SKETCH likewise, FULL=1 for whole dialog cells."""
import os, sys, time, subprocess
sys.path.insert(0, os.path.expanduser('~/work/personal-patterns/scripts'))
import pp
D = os.path.expanduser('~/work/personal-patterns/e2')
box = lambda n, d: [int(v) for v in os.environ.get(n, d).split(',')]
TITLE = box('TITLE', '285,166,430,21')
PREV = box('BOX', '569,190,185,224')
SK = box('SKETCH', '678,443,83,97')
FULL = box('FULLBOX', '254,166,516,441')

def grab(path):
    subprocess.run(['import', '-window', 'root', path], env=pp.ENV, check=True)

def main():
    out, items = sys.argv[1], sys.argv[2:]
    cells = []
    for i, it in enumerate(items):
        label, clicks = it.split('=', 1)
        for c in clicks.split(';'):
            if c:
                pp.click(*map(int, c.split(',')))
        time.sleep(0.5)
        full = f'{D}/{out}-{i:02d}.png'
        grab(full)
        cell = f'{D}/{out}-{i:02d}c.png'
        crop = lambda b: ['(', full, '-crop', f'{b[2]}x{b[3]}+{b[0]}+{b[1]}', '+repage', ')']
        if os.environ.get('FULL'):
            cmd = ['convert'] + crop(FULL)
        else:
            cmd = ['convert', '(', *crop(PREV), *crop(SK), '-background', '#c0c0c0', '-gravity', 'south', '+append', ')', '+gravity', *crop(TITLE), '+swap', '-gravity', 'northwest', '-background', '#88a', '-append']
        cmd += ['-background', 'white', '-gravity', 'north', '-splice', '0x18', '-pointsize', '14', '-annotate', '+0+1', label, cell]
        subprocess.run(cmd, check=True)
        cells.append(cell)
    subprocess.run(['montage', *cells, '-tile', os.environ.get('TILE', '4x'), '-geometry', '+3+3', '-background', '#404040', f'{D}/{out}.png'], check=True)
    print(f'{D}/{out}.png')
main()
