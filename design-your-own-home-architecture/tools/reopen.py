#!/usr/bin/env python3
# open each saved drawing through File > Open (arrow keys), screenshot it, then New.  run inside the box
import os, subprocess, sys
W = os.path.expanduser('~/work/apple2')
order = ['arc1','Arch.Data','dim1','door1','door2','door3','Icons','line1','line2','line3','oval1','Patterns','poly1','Pyoh.Data','rect1','rect2','rrect1','Sample.Clipart','stair1','stud1','text1','text2','wall1']
def d(*s): subprocess.run(['python3','-I',W+'/scripts/drive.py',*s], check=True)
for i, n in enumerate(order):
    if '.' in n or n[0].isupper() or (sys.argv[1:] and n not in sys.argv[1:]): continue
    d('k Alt_L+o', 'w 2.5', *(['k Down']*i), 'k Return', 'w 9', 's re-'+n, 'k Alt_L+n', 'w 2')
names = [n for n in order if n[0].islower() and (not sys.argv[1:] or n in sys.argv[1:])]
subprocess.run(['montage','-label','%t','-tile','4x','-geometry','352x264+3+3',*[f'{W}/shots/re-{n}.png' for n in names], W+'/shots/re-sheet.png'], check=True)
