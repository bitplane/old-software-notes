#!/usr/bin/env python3
# usage: pt.py X,Y,Z ... and keys: each arg is a point (set and add) or a drive.py command
import sys,re,runpy,os
g=runpy.run_path(os.path.dirname(os.path.abspath(__file__))+'/drive.py')
do=g['do']
for a in sys.argv[1:]:
    if re.fullmatch(r'\d+,\d+,\d+',a):
        x,y,z=map(int,a.split(','))
        do('home'); do(f'm:{x},120'); do('w:0.5'); do(f'c:{x},120'); do('w:0.3'); do(f'c:{x},120'); do('w:0.3'); do(f'm:100,{y+19}'); do('w:0.5'); do(f'c:100,{y+19},3'); do('w:0.3'); do(f'm:{320+z},120'); do('w:0.5'); do(f'c:{320+z},120'); do('w:0.3'); do('t:+'); do('w:0.5')
    else: do(a)
